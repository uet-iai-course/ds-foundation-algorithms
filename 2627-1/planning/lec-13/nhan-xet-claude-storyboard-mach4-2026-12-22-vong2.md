# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Phần chung của storyboard (câu hỏi trung tâm, bảng mạch, danh sách trang) ở `storyboard-chung.md`. Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét storyboard mạch 4 sau chỉnh sửa: kết nối vòng lặp lồng theo khối (Bài 13)

Mã trang viết tắt: `s04-mm` là `lec13-s04-mm`.

---

## Kể lại như sinh viên

*Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của `s04-00` … `s04-11`, coi như đã học mạch 1.*

### 1. Ý đồ của phần này

Ở mạch 1 tôi đã gặp vòng lặp lồng. Cách này ghép hai bảng bằng cách quét lại toàn bộ bảng trong cho mỗi bản ghi của bảng ngoài, nên với M = 3 bảng đăng ký học bị quét 5 000 lần (`s04-03`). Mạch này vẫn ghép được với mọi điều kiện θ nhưng quét bảng trong ít lần hơn: nạp một nhóm khối của bảng ngoài vào bộ nhớ, rồi quét bảng trong một lần cho cả nhóm (`s04-00`, `s04-03`). Mạch đi qua các bước: tính chất của bài toán, công thức phân rã, ý tưởng, mã giả, chạy tay, cài đặt, tính đúng, chi phí (40 100 lần truyền, 4 810 ms với M = 3), chọn quan hệ ngoài, và cuối cùng là bài tập với bộ nhớ không giới hạn.

Chỗ chưa kể được:
- **Không rút ra được từ trang chiếu (`s04-01`):** bài toán đang giải là gì. Trang vào thẳng bảng tính chất. Đầu vào và đầu ra (r, s, θ, M; r ⋈θ s) phải đến `s04-04` mới xuất hiện.
- **Không rút ra được từ trang chiếu (`s04-03`, `s04-08`):** cách mới nhanh hơn bao nhiêu về thời gian. Bản này đã bỏ con số 220 410 ms khỏi `s04-03`; mục "Dữ kiện kế thừa" vẫn ghi con số đó nhưng mặt trang không còn. Tôi chỉ nói được "số lần quét s giảm từ 5 000 xuống 100". Số 4 810 ms ở `s04-08` không có con số nào của vòng lặp lồng đứng cạnh để so.

### 2. Các phương pháp và thuật toán

**a) Vòng lặp lồng (nhắc lại để so sánh, `s04-03`)**
- **Ý tưởng:** mỗi bản ghi của r quét toàn bộ s một lần.
- **Khác cách mới ở đâu:** đơn vị phục vụ là 1 bản ghi.
- **Không rút ra được từ trang chiếu (`s04-03`):** vì sao 5 000 lại thành 100. Muốn hiểu phải biết bảng sinh viên có 5 000 bản ghi, 50 bản ghi mỗi khối, 100 khối, nên với M = 3 mỗi nhóm là 1 khối gồm 50 bản ghi. Không số nào trong đó có trên trang (chỉ `s04-09` mới ghi "100 khối").
- Hàng dưới của hình vẫn vẽ "bộ nhớ M khối, nhóm M − 2" ở dạng tổng quát, trong khi chữ trên trang nói M = 3. Nhìn hình, tôi vẫn hiểu là cách mới nhanh hơn nhờ có nhiều bộ nhớ hơn.

**b) Kết nối vòng lặp lồng theo khối (thuật toán chính)**
- **Ý tưởng trong một câu:** chia bộ nhớ thành M − 2 khối cho một nhóm của r, 1 khối đệm cho s và 1 khối ra; mỗi nhóm quét s đúng một lần.
- **Các bước, kể theo listing `s04-04`:**
  1. Tính số nhóm ℓ.
  2. Với mỗi nhóm: định vị tới phần kế tiếp của r và đọc tối đa M − 2 khối liền nhau.
  3. Định vị về khối đầu của s, rồi đọc từng khối của s vào khối đệm.
  4. Với mỗi khối vừa đọc, so mọi bản ghi của nhóm với mọi bản ghi của khối. Cặp nào thỏa θ thì ghép, đưa vào khối ra; khối ra đầy thì chuyển đi.
- **Chạy tay (`s04-05`):** tôi theo được lưới 2 nhóm × 3 khối. Mỗi lượt bấm điền một ô và bộ đếm tăng dần: 3·2, 4·2, 5·2, 8·4, 9·4, 10·4. Đây là phần trực quan nhất của mạch.
- **Vì sao đúng:** mỗi cặp nằm trong đúng một tập (`s04-02`), và mỗi nhóm gặp mọi khối của s (`s04-07`). Phi ví dụ cho thấy nếu quét s chỉ một lần thì mất d8N, d13N.
- **Khác vòng lặp lồng ở đâu:** s bị quét ℓ lần thay cho 5 000 lần.
- **Chỗ chưa kể được:**
  - **Không rút ra được từ trang chiếu (`s04-02`):** "6 tập" lấy từ đâu. Kích thước khối 2 bản ghi, M = 4 và nhóm 2 khối chỉ có ở `s04-05`, tức ba trang sau. Danh sách bản ghi của r, s cũng không có trên trang.
  - **Không rút ra được từ trang chiếu (`s04-02`):** vì sao mỗi cặp nằm trong "đúng một" tập. Mệnh đề không nói các nhóm rời nhau. Câu "6 tập chứa 35 cặp" còn mâu thuẫn với công thức: tập B_j ⋈θ C_k chỉ chứa bản ghi ghép thỏa θ, nên cả 6 tập cộng lại chỉ có 5 bản ghi. 35 cặp nằm trong 6 ô B_j × C_k. Sản phẩm của chính trang này ghi "6 tập, hợp lại 5 bản ghi".
  - **Không rút ra được từ trang chiếu (`s04-07`):** vì sao không có bản ghi xuất hai lần. Bất biến không có vế "mỗi bản ghi một lần". Phi ví dụ ghi "chia cho các nhóm" nhưng không nói nhóm nào gặp khối nào, nên tôi không kiểm lại được vì sao mất đúng d8N, d13N.
  - **Không rút ra được từ trang chiếu (`s04-05`):** lúc nào cái gì nằm trong bộ nhớ. Lưới cho biết ô nào có kết quả, nhưng không cho thấy nhóm nằm yên trong bộ nhớ còn khối C_k đi qua khối đệm. Hàng "nhóm 1: a3, b1, d8, d13" không có vạch chia khối, nên số 4 trong "4 + 2·3" tôi phải tự tính (7 bản ghi, 2 bản ghi mỗi khối).
  - **Không rút ra được từ trang chiếu (`s04-01`):** g ở hàng 3 là gì, "nhóm" ở hàng 2 là gì (trang dùng hai chữ này trước khi định nghĩa), và vì sao θ tùy ý thì phải xét mọi cặp.

**c) Quy tắc chọn quan hệ ngoài (`s04-09`, `s04-10`)**
- **Ý tưởng:** quan hệ ít khối hơn làm quan hệ ngoài.
- **Từ bảng mới ở `s04-10` tôi đọc được:** số lần truyền gần bằng nhau (40 100 và 40 400; 2 500 và 2 700), còn số lần định vị gấp 4 (200 và 800). Câu trả lời "như nhau" là sai.
- **Không rút ra được từ trang chiếu (`s04-10`):**
  - vì sao hai cách chỉ khác ở phần cộng thêm;
  - giả thiết "M − 2 chia hết b_r" để làm gì. Hai hàng M = 20 không thỏa giả thiết này (18 không chia hết 100) mà quy tắc vẫn đúng, nên tôi không biết bỏ giả thiết thì hỏng ở đâu.
- **Không rút ra được từ trang chiếu (`s04-09`):** vòng lặp lồng ở mạch 1 lại ưu tiên bảng đăng ký học làm ngoài (141 640 so với 220 410 ms). Trang không nhắc điều này, nên hiểu nhầm số 2 trong mục đích không có chỗ để lộ ra.

### 3. Các công thức chính

| Công thức | Kể lại được | Không rút ra được |
|---|---|---|
| r ⋈θ s = ∪_j ∪_k (B_j ⋈θ C_k) (`s04-02`) | Kết quả bằng hợp các phần ghép của từng nhóm với từng khối của s; ℓ là số nhóm (chú giải mới). | Nhóm rời nhau; kích thước khối và nhóm để ra số 6; "35 cặp" đặt nhầm vào tập ⋈ thay cho ô ×; lý do "đúng một tập" (`s04-02`). |
| ℓ = ⌈b_r/(M − 2)⌉ (`s04-04`, `s04-08`) | Số nhóm M − 2 khối cần để phủ r, cũng là số lần quét s; phép làm tròn lên thấy ở hàng M = 20 (100/18 thành 6). | Ở `s04-03` chỉ có "ℓ = 100", không có công thức. |
| ℓ·b_s + b_r lần truyền (`s04-08`) | (1) *quét s*: ℓ lần b_s khối; (2) *nạp nhóm j*: mỗi khối của r đọc một lần. Khớp bộ đếm 10 của `s04-05`. | Không đặt cạnh n_r·b_s + b_r để thấy n_r được thay bằng ℓ. Thứ tự viết lệch nhau: `s04-05` ghi "4 + 2·3", `s04-08` ghi "2·3 + 4". |
| 2ℓ lần định vị (`s04-08`) | Suy được từ hai dòng "định vị" trong listing. | Chú giải không tách 2ℓ thành phần *nạp nhóm* và phần *quét s*. `s04-06` còn ghi "Định vị trước mỗi lần quét s: 2ℓ lần định vị", dễ hiểu sai: định vị trước mỗi lần quét s chỉ cho ℓ lần. |
| Cột ms (`s04-08`, `s04-10`) | Có số. | Cách đổi ra ms (t_T = 0,1 ms, t_S = 4 ms) không có trên trang. |
| Hệ quả chọn quan hệ ngoài (`s04-10`) | Phát biểu. | Lý do (cùng số hạng chính b_r·b_s/(M − 2)); vai trò của giả thiết; giả thiết thay thế b_r ≤ M − 2; phản ví dụ 91 so với 74. |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| So hai cách ở cùng M, định nghĩa ℓ trên trang | `s04-03` | **Làm một phần** | Chữ đã so ở cùng M = 3 và có ℓ = 100. Còn thiếu: công thức ℓ; lý do 100 (50 bản ghi mỗi khối); hình chưa sửa (hàng dưới vẫn vẽ M tổng quát, không có hàng M = 20). Bản này còn bỏ mất 220 410 ms khỏi mặt trang. |
| Hình H1 cho phân rã; ghi khối và nhóm; chú giải ℓ; dòng "Trực quan." nói "không sót, không trùng" | `s04-02` | **Làm ít, có lỗi mới** | Chỉ thêm chú giải ℓ. Không có hình, không có kích thước khối và nhóm, mệnh đề chưa có "rời nhau". Câu thay số mới "6 tập chứa 35 cặp" sai về đối tượng (xem mục 3). |
| Nhắc lại bài toán, lý do tính chất 1, tránh chữ "nhóm", hàng 3 ghi "(dùng ở mạch 5)", việc của sinh viên khó hơn | `s04-01` | **Chưa làm** | Hàng 3 đổi thành "g bất kỳ", thêm một ký hiệu chưa định nghĩa nên khó hơn trước. |
| Bảng đủ cột ℓ, truyền, định vị, ms | `s04-10` | **Làm tốt** | Bảng khớp "Đối tượng trung tâm", số đúng với ghi chú §4.4. |
| Lý do của quy tắc; Hệ quả đủ giả thiết; phản ví dụ 91/74 | `s04-10` | **Chưa làm** | Phản ví dụ vẫn chỉ ở ghi chú diễn giả, mà ghi chú diễn giả không gửi cho người rà (mục 2 phần chung). |
| Dữ kiện b, n; nhắc lại kết quả vòng lặp lồng | `s04-09` | **Làm một phần** | Có 100 và 400 khối. Thiếu dòng nhắc vòng lặp lồng, nên hiểu nhầm số 2 không lộ ra. |
| Cột ms; hàng vòng lặp lồng; tách 2ℓ; bộ nhớ; trường hợp biên; nhận xét không phụ thuộc dữ liệu | `s04-08` | **Làm một phần** | Có cột ms, có hàng "tốt nhất, ℓ = 1", có dòng "Mô hình" định nghĩa ℓ. Thiếu: hàng vòng lặp lồng, tách 2ℓ, dòng bộ nhớ, câu "chi phí không phụ thuộc dữ liệu", ô ms của hàng tốt nhất (58 ms). |
| Bất biến có "mỗi bản ghi một lần"; hàng duy trì trích `s04-02`; phi ví dụ lên mặt trang | `s04-07` | **Làm một phần** | Phi ví dụ đã lên mặt trang, đúng hướng, nhưng thiếu cách chia khối cho nhóm. Hai ý còn lại chưa làm. |
| Viết thành điểm cần lưu ý thật; dòng MySQL | `s04-06` | **Chưa làm** | Ba mục vẫn mô tả hàm. Mục 2 còn dễ hiểu sai (xem mục 3). |
| Bộ đếm tăng theo lượt; dải bộ nhớ; nhãn khối; tách lượt 1 | `s04-05` | **Làm tốt phần chính** | Bộ đếm cộng dồn đúng ở mọi lớp: lượt 1 có 2 khối nhóm + 1 khối C₁ = 3 lần truyền và 2 lần định vị; lượt 4 cộng 2 + 1 khối, 2 lần định vị nên ra 8·4. Chưa có trạng thái bộ nhớ và nhãn khối. |
| Sửa thụt lề dòng khối ra; dòng chuyển khối ra cuối; trường hợp biên b_r ≤ M − 2 | `s04-04` | **Làm một phần** | Thụt lề đã đúng. Hai ý còn lại chưa làm. |
| Câu nối sang mạch 5 | `s04-11` | **Chưa làm** | Trang còn khoảng 30 chỗ trống trên trần 60. |

**Tóm lại:** bản sửa làm tốt ở `s04-05` (bộ đếm theo lượt), `s04-10` (bảng đủ cột) và `s04-03` (so ở cùng M). Các trang lý thuyết (`s04-01`, `s04-02`, `s04-07`) và trang cài đặt `s04-06` gần như chưa đổi. Riêng `s04-02` có thêm một lỗi mới.

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Chỗ lệch |
|---|---|---|
| 1. Bài toán | mạch 1 | **Lệch nhẹ:** mạch 4 không có dòng "Nhắc lại:" đầu vào và đầu ra ở trang nội dung đầu (`s04-01`); đến `s04-04` mới có. |
| 2. Ví dụ | mạch 1 | Hai quan hệ nhỏ không được liệt kê trên `s04-02`, nơi đầu tiên dùng chúng. |
| 3. Ứng dụng thực tế | `s01-11` | **Lệch:** vai trò riêng của thuật toán trong hệ thống thật (MySQL trước 8.0.20, `join_buffer_size` đóng vai M − 2 khối, số lần quét bằng ℓ; Nhận xét 13.24) không có trên mặt trang nào của mạch 4. |
| 4. Tính chất, có chứng minh | `s04-01`, `s04-02` | **Lệch:** (a) tính chất 1 không nêu lý do; (b) mệnh đề thiếu giả thiết "rời nhau" và thiếu kết luận "đôi một rời nhau", trong khi dòng "Trực quan." lại khẳng định "đúng một tập"; (c) chứng minh chỉ ở ghi chú diễn giả, dù một dòng là đủ; (d) dòng thay số sai đối tượng. |
| 5. Ý tưởng | `s04-03` | Đúng chỗ. Hình chưa khớp với chữ (hình vẽ M tổng quát, chữ nói M = 3); thiếu ms để thấy cái giá phải trả. |
| 6. Mã giả + chạy tay | `s04-04`, `s04-05` ▶ | Đạt: ba thủ tục có tên, nhãn ▷ khớp fragment, số liệu hiện dần theo lượt bấm. Còn thiếu: dòng chuyển khối ra cuối; trạng thái bộ nhớ trong hình; lượt 1 gộp ba nhãn bước. |
| 7. Cài đặt | `s04-06` | **Lệch nội dung:** không có điểm cần lưu ý thật (định vị lại về đầu s cho mỗi nhóm, nhóm cuối ngắn hơn, θ là hàm hai đối số, j đếm từ 0 trong mã). Mã ghi vào danh sách `kq`, không mô phỏng khối ra; điều này khớp với "không tính lần ghi kết quả" nhưng đáng ghi ra. |
| 8a. Bất biến | `s04-07` | Thiếu vế "mỗi bản ghi một lần"; hàng duy trì không dựa vào `s04-02`; phi ví dụ thiếu cách chia. |
| 8b. Thời gian, bộ nhớ | `s04-08` | Có thời gian. **Thiếu** dòng bộ nhớ (M ≥ 3 = M − 2 + 1 + 1) và phép so với vòng lặp lồng. |
| 8c. Tốt nhất, xấu nhất, trung bình | `s04-08` | Có hàng tốt nhất (ℓ = 1) nhưng không ghi điều kiện b_r ≤ M − 2 và ô ms để "—". **Thiếu** câu "xấu nhất = trung bình = tốt nhất với cùng b_r, b_s, M; không phụ thuộc dữ liệu hay θ". |
| 8d. Đánh giá trên ví dụ | `s04-09`, `s04-10` | Bảng đạt. Thiếu lý do của quy tắc và phản ví dụ của giả thiết. |
| 9. Cải tiến | mạch 5 | **Lệch nhẹ:** mạch 4 không nêu giới hạn mở ra mạch 5 (quan hệ ngoài còn 2 bản ghi vẫn quét trọn 400 khối). |
| 10. Bài tập | `s04-11` | Đạt. |

---

## Đề xuất sửa theo trang

### Ưu tiên 1: những chỗ chặn việc kể lại

**`s04-02`: sửa câu sai, cho đủ giả thiết và một dòng chứng minh**
- Mệnh đề: "r chia thành các nhóm **rời nhau** B_j (mỗi nhóm vài khối liền nhau), s thành các khối C_k:".
- Thay "Hai quan hệ nhỏ, M=4: 6 tập chứa 35 cặp." bằng "Khối 2 bản ghi, nhóm 2 khối: 2 · 3 = 6 ô B_j × C_k chia 35 cặp; 5 cặp khớp."
- Dòng "Trực quan." mang luôn chứng minh: "Mỗi bản ghi của r ở đúng một nhóm, của s ở đúng một khối: mỗi cặp ở đúng một ô, không sót, không trùng."
- Nên thêm hình H1. Khi có hình, trần đếm còn 30, nên bỏ dòng ví dụ và để nhãn trong hình mang các số.

**`s04-03`: cho thấy cái lợi đến từ dùng trọn khối, không phải từ thêm bộ nhớ**
- Dòng 1: "Vòng lặp lồng, M = 3: mỗi bản ghi quét s một lần: 5 000 lần, 220 410 ms."
- Dòng 2: "Kết nối theo khối (block nested-loop join): mỗi nhóm M − 2 khối quét s một lần, ℓ = ⌈b_r/(M − 2)⌉; M = 3: nhóm 1 khối = 50 bản ghi, ℓ = 100."
- Sửa hình theo H2. Nếu vượt trần 30, đưa công thức ℓ vào nhãn hình.

**`s04-01`: nhắc lại bài toán và nói rõ từng tính chất**
- Thêm "Nhắc lại: r, s, điều kiện θ, bộ nhớ M khối; đầu ra r ⋈θ s."
- Ba hàng:
  - "θ tùy ý" | "không chỉ mục, không thứ tự: xét mọi cặp";
  - "θ chỉ phụ thuộc hai bản ghi" | "một khối s ghép với mọi bản ghi r đang trong bộ nhớ";
  - "kết nối bằng r.A = s.A" | "chỉ cặp cùng A khớp (mạch 5)".
- Để g cho `s05-10`, nơi HQ 13.30 dùng đến nó.
- Việc của sinh viên: "θ là r.A < s.A: hàng nào còn đúng?" Câu hỏi này buộc sinh viên thấy thuật toán của mạch chỉ cần hàng 2.

**`s04-10`: đưa phản ví dụ và lý do lên mặt trang mà không vượt trần**
- Thêm hai hàng vào bảng (ô chỉ có số không tính vào số đếm): "20 | r, 19 khối | 2 | 91 | 4 | —" và "20 | s, 36 khối | 2 | 74 | 4 | —".
- Hệ quả: "b_r ≤ b_s, và b_r ≤ M − 2 hoặc M − 2 chia hết b_r: đặt r ngoài."
- Đổi dòng "Lời giải" thành: "Lời giải: sinh viên. Truyền chỉ khác phần cộng (b_r hay b_s); định vị 2ℓ: 200 so với 800."

**`s04-09`: cho hiểu nhầm số 2 lộ ra**
- Thêm "Nhắc lại: vòng lặp lồng nhanh hơn khi đăng ký học ngoài (141 640 so với 220 410 ms)."
- Trang còn khoảng 12 chỗ trống, đủ cho dòng này.

### Ưu tiên 2: đánh giá đủ theo NT-DSFA-14

**`s04-08`**
- Rút nhãn hàng cho ngắn ("nhỏ", "mẫu, M = 3", "tốt nhất, b_r ≤ M − 2") để có chỗ thêm hàng "vòng lặp lồng | 5 000·400 + 100 = 2 000 100 | 5 100 | 220 410".
- Điền 58 ms cho hàng tốt nhất (hai bảng mẫu, M ≥ 102).
- Dòng "Mô hình": thêm "ms = 0,1 · truyền + 4 · định vị".
- Chú giải: "lần định vị: 2ℓ, mỗi nhóm một lần *nạp nhóm*, một lần *quét s*".
- Dòng "Trực quan.": "Mỗi nhóm quét s một lần, bất kể dữ liệu hay θ." Dòng này phủ luôn ý xấu nhất = trung bình = tốt nhất.
- Thêm dòng bộ nhớ một vế: "M ≥ 3: M − 2 cho nhóm, 1 đệm s, 1 ra."
- Viết số hạng theo cùng thứ tự với `s04-05`.

**`s04-07`** (giữ trần 40; tác giả đếm lại):
- "**Bất biến:** sau nhóm j, đầu ra là (B_1 ∪ ⋯ ∪ B_j) ⋈θ s."
- Bảng:
  - "khởi tạo" | "j = 0: rỗng";
  - "duy trì" | "*quét s* gặp mọi C_k; tập mới rời tập cũ (`s04-02`)";
  - "kết thúc" | "B_1 ∪ ⋯ ∪ B_ℓ = r".
- "Phi ví dụ: nhóm 1 chỉ gặp C₁, nhóm 2 gặp C₂, C₃: mất d8N, d13N ở ô (1, C₂)."

**`s04-06`: bốn điểm cần lưu ý**
- "Mỗi nhóm định vị lại về khối đầu của s; bỏ bước này thì nhóm sau không gặp C₁."
- "Nhóm cuối có thể ngắn hơn M − 2 khối: nhóm 2 là [f7, m5], [q6]."
- "`theta` là hàm hai đối số: một mã cho mọi θ; `bang` cho kết nối bằng."
- "MySQL trước 8.0.20: `join_buffer_size` đóng vai nhóm M − 2 khối." Dòng này lấp bước 3 của NT-DSFA-14.
- Sửa mục cũ "Định vị trước mỗi lần quét s: 2ℓ" thành "cộng một lần trong `nap_nhom`: 2ℓ lần định vị".

### Ưu tiên 3: chạy tay, listing và câu nối

- **`s04-05`:** bổ sung hình theo H3. Đổi "4 + 2·3" thành "2·3 + 4" cho khớp công thức ở `s04-08`.
- **`s04-04`:**
  - thêm dòng cuối cho KẾT-NỐI-THEO-KHỐI: "chuyển khối ra cuối nếu còn bản ghi";
  - đổi trường hợp biên thành "M = 3: nhóm 1 khối; b_r ≤ M − 2: một nhóm, quét s một lần" (`s04-11` cần trường hợp này).
- **`s04-11`:** thêm "Nhận xét. Quan hệ ngoài còn 2 bản ghi sau phép chọn: vẫn quét trọn 400 khối của bảng đăng ký học."

---

## Hình đề xuất

**H1: `phan-ra-nhom-khoi-slide.svg` cho `s04-02` (mới)**
- Lưới 7 hàng × 5 cột.
  - Hàng là bản ghi của r: a3, b1 | d8, d13 ‖ f7, m5 | q6. Vạch mảnh ngăn khối, vạch đậm ngăn nhóm, nhãn bên trái "B₁", "B₂".
  - Cột là bản ghi của s: aA, bG | cL, dN | mB, nhãn trên "C₁", "C₂", "C₃".
- Mỗi giao điểm là một chấm, tổng 35 chấm. Năm cặp khớp là chấm đặc có nhãn nhỏ: a3A, b1G, d8N, d13N, m5B.
- Vạch đậm cắt lưới thành 6 ô, mỗi ô ghi số cặp: 8, 8, 4 / 6, 6, 3.
- Chú thích: "35 cặp · 6 ô · mỗi cặp đúng một ô".
- Một hình thể hiện cả tính chất 1 (xét mọi chấm), tính chất 2 (cắt được thành ô) và MĐ 13.18, và có thể dùng lại làm lớp 0 của `s04-05`.

**H2: sửa `bo-nho-theo-khoi-slide.svg` cho `s04-03`**
- Hai hàng, cùng M = 3, cùng tỉ lệ.
  - Trên: khối r gồm 50 ô nhỏ, chỉ 1 ô viền đậm, nhãn "1 bản ghi"; mũi tên "quét s: 5 000 lần".
  - Dưới: cùng khối r, cả 50 ô viền đậm, nhãn "nhóm: 1 khối"; hộp "đệm s", "ra"; mũi tên "quét s: 100 lần".
- Tùy chọn thêm hàng ba, M = 20: "nhóm: 18 khối", "quét s: 6 lần".
- Hình tách cái lợi do dùng trọn khối khỏi cái lợi do thêm bộ nhớ.

**H3: bổ sung `luoi-theo-khoi-run-0..6.svg` (`s04-05`)**
- Theo quy tắc fragment chỉ thêm, không thay (mục 2 phần chung), nên không dùng dải bộ nhớ đổi nội dung theo lượt bấm.
- Lớp 0: hàng ghi theo khối, [a3, b1] [d8, d13] cho nhóm 1 và [f7, m5] [q6] cho nhóm 2.
- Lớp 1 và lớp 4: bên trái hàng tương ứng hiện hộp "bộ nhớ: 2 khối" viền đậm.
- Mỗi ô khi được điền hiện thêm nhãn nhỏ "đệm: C_k".
- Khi hiện hết, trang cho thấy nhóm nằm yên còn khối s đi qua khối đệm, và đếm được 4 khối của r trong "2·3 + 4".

**H4 (tùy chọn): lưới nhỏ cho phi ví dụ ở `s04-07`**
- Lưới 2 × 3 thu nhỏ.
  - Ô (1, C₁), (2, C₂), (2, C₃) nền nhạt, nhãn "quét một lần".
  - Ô (1, C₂) gạch chéo, nhãn "mất d8N, d13N".
- Khi dùng, trần đếm xuống 30, nên câu phi ví dụ chuyển vào nhãn hình.

---

## Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

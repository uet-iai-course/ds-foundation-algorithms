# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo rà soát storyboard mạch 4: Kết nối hai quan hệ, kết nối vòng lặp lồng theo khối (Bài 13)

---

## Kể lại như sinh viên

*Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của `s04-00` … `s04-11`, coi như đã học mạch 1.*

### 1. Ý đồ của phần này

Ở mạch 1, vòng lặp lồng ghép hai bảng bằng cách quét lại bảng trong một lần cho mỗi bản ghi của bảng ngoài, tốn 5 000 lần quét và 220 410 ms (`s04-03`). Mạch này tìm cách ghép hai bảng với điều kiện θ bất kỳ mà quét bảng trong ít lần hơn: nạp cả một nhóm khối của bảng ngoài vào bộ nhớ, rồi quét bảng trong một lần cho cả nhóm. Mạch đi theo thứ tự: tính chất của bài toán, công thức phân rã, ý tưởng, mã giả, chạy tay, cài đặt, chứng minh đúng, chi phí, chọn bảng ngoài, bài tập.

Chỗ chưa rõ:
- Ở `s04-01`, tôi không biết hai bảng đang nói tới là gì, đầu vào và đầu ra là gì, M là bao nhiêu. Đến `s04-03` mới có con số của vòng lặp lồng; đến `s04-09` mới nhắc lại bảng sinh viên và bảng đăng ký học. **Không rút ra được từ trang chiếu (`s04-01`)**: bài toán đang giải là gì.
- Tôi không nói được mạch này nhanh hơn vòng lặp lồng bao nhiêu lần. Con số 4 810 ms (`s04-10`) và 220 410 ms (`s04-03`) nằm cách nhau bảy trang, không trang nào đặt chúng cạnh nhau. **Không rút ra được từ trang chiếu (`s04-03`, `s04-08`, `s04-10`)**: kết quả cuối so với điểm xuất phát.

### 2. Các phương pháp và thuật toán

**a) Vòng lặp lồng (được nhắc lại để so sánh)**
- **Ý tưởng:** với mỗi bản ghi của r, quét toàn bộ s.
- **Khác với cách mới:** đơn vị phục vụ là "1 bản ghi", nên s bị quét 5 000 lần (hình `s04-03`).
- **Chỗ chưa rõ:** hàng trên của hình ghi bộ nhớ 3 khối, hàng dưới ghi M khối. Tôi hiểu rằng kết nối theo khối nhanh hơn vì có nhiều bộ nhớ hơn. **Không rút ra được từ trang chiếu (`s04-03`)**: với cùng 3 khối bộ nhớ, kết nối theo khối đã quét s 100 lần thay cho 5 000 lần.

**b) Kết nối vòng lặp lồng theo khối (thuật toán chính)**
- **Ý tưởng trong một câu:** chia bộ nhớ thành M − 2 khối cho một nhóm của r, 1 khối đệm cho s và 1 khối ra, rồi mỗi nhóm quét s một lần.
- **Các bước, kể theo listing `s04-04`:**
  1. Tính số nhóm ℓ.
  2. Với mỗi nhóm: định vị tới đầu phần còn lại của r và đọc tối đa M − 2 khối liền nhau.
  3. Định vị tới khối đầu của s, rồi đọc từng khối của s vào khối đệm.
  4. Với mỗi khối vừa đọc, so mọi bản ghi của nhóm với mọi bản ghi của khối; cặp nào thỏa θ thì đưa bản ghi ghép vào khối ra.
- **Chạy tay (`s04-05`):** tôi theo được lưới 2 nhóm × 3 khối và các ô được điền lần lượt: a3A, b1G, rồi d8N, d13N, rồi m5B.
- **Vì sao đúng:** mỗi cặp bản ghi nằm trong đúng một ô (nhóm j, khối k) (`s04-02`). Thuật toán đi qua mọi ô (`s04-07`). Do đó không cặp nào bị sót và không cặp nào bị xét hai lần.
- **Khác vòng lặp lồng ở đâu:** s bị quét ℓ lần thay cho n_r lần.
- **Chỗ chưa rõ:**
  - Ở `s04-03`, ℓ chưa được định nghĩa: hình ghi "quét s: ℓ lần", nhưng công thức ℓ = ⌈b_r/(M − 2)⌉ chỉ xuất hiện ở `s04-04` và `s04-08`. **Không rút ra được từ trang chiếu (`s04-03`)**: ℓ là gì và bằng bao nhiêu với hai bảng mẫu.
  - Ở `s04-01`, hàng 2 ghi "khối của s ghép với cả nhóm của r", nhưng lúc đó tôi chưa biết "nhóm" là gì. **Không rút ra được từ trang chiếu (`s04-01`)**.
  - Ở `s04-01`, hàng 1 ghi "θ tùy ý → phải xét mọi cặp", nhưng trang không nói vì sao (không có chỉ mục hay thứ tự để loại một cặp mà không xét nó). Hàng 3 (kết nối bằng) không được dùng ở trang nào trong mạch. **Không rút ra được từ trang chiếu (`s04-01`)**: lý do của tính chất 1 và vai trò của tính chất 3.
  - Ở `s04-07`, bất biến không nói "mỗi bản ghi một lần", và hàng "duy trì" không nhắc `s04-02`. Tôi không biết vì sao không có bản ghi trùng, cũng không biết điều gì sẽ hỏng nếu một nhóm không gặp hết các khối của s.

**c) Quy tắc chọn quan hệ ngoài (`s04-09`, `s04-10`)**
- **Ý tưởng:** đặt quan hệ ít khối hơn làm quan hệ ngoài.
- **Vì sao:** với M = 3, số lần định vị 2ℓ là 200 so với 800.
- **Chỗ chưa rõ:**
  - Bảng ở `s04-10` chỉ có cột ms. Tôi không thấy hai cách có số lần truyền gần bằng nhau (40 100 và 40 400), trong khi đó chính là hiểu nhầm số 1 mà trang muốn lộ ra.
  - Tôi không giải thích được vì sao với vòng lặp lồng ở mạch 1, đặt bảng đăng ký học ngoài lại tốt hơn (141 640 ms), còn ở đây thì ngược lại.
  - Tôi không biết vì sao Hệ quả cần điều kiện "M − 2 chia hết b_r", và cũng không thấy trường hợp b_r ≤ M − 2.
  - **Không rút ra được từ trang chiếu (`s04-09`, `s04-10`)**: lý do của quy tắc và vai trò của giả thiết.

### 3. Các công thức chính

| Công thức | Kể lại được | Không rút ra được |
|---|---|---|
| r ⋈θ s = ∪_j ∪_k (B_j ⋈θ C_k) (`s04-02`) | Kết quả ghép cả hai bảng bằng gộp kết quả ghép từng nhóm của r với từng khối của s. Mỗi mảnh đo phần kết quả do một cặp (nhóm, khối) sinh ra. | ℓ ở cận trên chưa được định nghĩa. Con số "2 · 3 = 6 tập" chưa có căn cứ, vì kích thước khối 2 bản ghi và M = 4 chỉ được cho ở `s04-05`. Trang không nói "đúng một tập" dùng để làm gì (để không có bản ghi trùng). (`s04-02`) |
| ℓ = ⌈b_r/(M − 2)⌉ (`s04-04`, `s04-08`) | Số nhóm M − 2 khối cần để phủ r. Đó cũng là số lần quét s. | — |
| ℓ·b_s + b_r lần truyền (`s04-08`) | (1) mỗi nhóm đọc trọn s: ℓ lần b_s khối. (2) Mỗi khối của r được nạp đúng một lần. | Không có dòng đặt cạnh công thức n_r·b_s + b_r của vòng lặp lồng để thấy n_r được thay bằng ℓ. |
| 2ℓ lần định vị (`s04-08`) | Mỗi nhóm cần hai lần định vị; tôi suy được từ hai dòng "định vị" trong listing. | Chú giải không tách 2ℓ thành hai phần (*nạp nhóm*, *quét s*). Trang không có thời gian ms. Trang không có trường hợp b_r ≤ M − 2 (b_r + b_s lần truyền, 2 lần định vị). (`s04-08`) |
| Hệ quả chọn quan hệ ngoài (`s04-10`) | Phát biểu của quy tắc. | Lý do: hai cách có chung số hạng chính b_r·b_s/(M − 2) và chỉ khác số hạng cộng thêm (b_r hay b_s). Phản ví dụ khi bỏ giả thiết (91 so với 74). (`s04-10`) |

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá | Chỗ lệch |
|---|---|---|---|
| 1. Bài toán | mạch 1 (`s01-09`) | Bài toán được đặt chung ở mạch 1 | **Lệch nhẹ:** mạch 4 không có dòng "Nhắc lại:" đầu vào và đầu ra (r, s, θ, M). `s04-01` vào thẳng phần tính chất. |
| 2. Ví dụ | mạch 1 (`s01-09`, `s01-10`) | Có | Hai quan hệ nhỏ và hai bảng mẫu không được nhắc trên mặt trang trước `s04-05` và `s04-09`. |
| 3. Ứng dụng thực tế | mạch 1 (`s01-11`) | Bảng ứng dụng chung | **Lệch:** vai trò riêng của kết nối theo khối trong hệ thống thật (MySQL trước 8.0.20, `join_buffer_size` = M − 2 khối, số lần quét = ℓ; Nhận xét 13.24 của ghi chú) không xuất hiện trên mặt trang nào của mạch 4. |
| 4. Tính chất (có chứng minh) | `s04-01`, `s04-02` | Có bảng tính chất và mệnh đề kèm dòng "Trực quan." | **Lệch:** tính chất 1 không nêu lý do. Tính chất 2 dùng khái niệm "nhóm" trước khi nó được định nghĩa. Tính chất 3 không được dùng trong mạch. MĐ 13.18 có phát biểu đủ chặt (nhóm rời nhau) nhưng không có hình, trong khi đây là chỗ hình nói thay chứng minh tốt nhất. |
| 5. Ý tưởng | `s04-03` | Đúng chỗ, so với vòng lặp lồng bằng con số | ℓ chưa được định nghĩa; hai hàng của hình so ở hai mức bộ nhớ khác nhau (xem H2). |
| 6. Mã giả + chạy tay | `s04-04`, `s04-05` ▶ | Có ba thủ tục có tên, nhãn ▷ khớp với fragment; chạy tay đặt ngay sau mã giả | (a) Số đếm 10 và 4 chỉ hiện ở lượt bấm cuối, không tăng dần theo từng lượt bấm. (b) Không có dải bộ nhớ cho biết nhóm nào và khối C_k nào đang nằm trong bộ nhớ. (c) Lượt bấm 1 gộp ba bước. (d) Trong GHÉP-KHỐI, dòng "khối ra đầy: chuyển cho phép toán kế" thụt lề ngang với "với mỗi", nên đọc như chạy một lần sau vòng lặp. Listing cũng thiếu dòng chuyển khối ra cuối cùng. |
| 7. Cài đặt | `s04-06` | Đúng chỗ | **Nội dung yếu:** ba mục chỉ mô tả hàm, không nêu điểm cần lưu ý (định vị lại về đầu s cho mỗi nhóm, nhóm cuối ngắn hơn, j đếm từ 0 trong mã so với từ 1 trong listing). |
| 8a. Bất biến | `s04-07` | Có bảng khởi tạo, duy trì, kết thúc | Thiếu vế "mỗi bản ghi một lần"; hàng duy trì không trích `s04-02`. Phi ví dụ bị đưa xuống ghi chú diễn giả với lý do "trang chạm trần", nhưng số đếm ước chỉ khoảng 26/40, nên lý do này không đúng. |
| 8b. Thời gian, bộ nhớ | `s04-08` | Có lần truyền và lần định vị | **Thiếu:** thời gian ms; so sánh với vòng lặp lồng; dòng bộ nhớ (M = (M − 2) + 1 + 1, M ≥ 3). |
| 8c. Tốt nhất, xấu nhất, trung bình | — | **Thiếu hoàn toàn** | Cần nêu: chi phí I/O không phụ thuộc dữ liệu hay θ (tốt nhất = xấu nhất = trung bình với cùng b_r, b_s, M). Trường hợp tốt nhất theo bộ nhớ: b_r ≤ M − 2 cho b_r + b_s lần truyền và 2 lần định vị. |
| 8d. Đánh giá trên ví dụ | `s04-09`, `s04-10` | Có câu hỏi, rồi trang lời giải riêng | Bảng ở `s04-10` lệch với "Đối tượng trung tâm" của chính trang đó (thiếu các cột ℓ, lần truyền, lần định vị). Thiếu phản ví dụ 91/74, dù mục 4 của phần chung ghi nó ở `s04-10`. |
| 9. Cải tiến | mạch 5 | Đúng với quyết định của tác giả | **Lệch nhẹ:** không trang nào của mạch 4 nêu giới hạn mở ra mạch 5 (quan hệ ngoài còn 2 bản ghi vẫn quét 400 khối). |
| 10. Bài tập cuối mạch | `s04-11` | Đúng chỗ | — |

---

## Đề xuất sửa theo trang (ưu tiên từ trên xuống)

### Ưu tiên 1: những chỗ chặn việc kể lại

**`s04-03`: so ở cùng bộ nhớ và định nghĩa ℓ trên trang**
- Thay hai dòng chữ bằng:
  - "Cùng M = 3: vòng lặp lồng quét s 5 000 lần (mỗi bản ghi); theo khối quét 100 lần (mỗi khối 50 bản ghi)."
  - "M = 20: nhóm 18 khối, quét s ℓ = ⌈b_r/(M − 2)⌉ = 6 lần."
- Sửa hình theo H2 bên dưới.
- Mục đích: sinh viên tự nói được rằng phần lợi lớn nhất đến từ việc dùng trọn khối, chưa cần thêm bộ nhớ.

**`s04-02`: hình hóa mệnh đề phân rã**
- Thêm hình H1 (lưới các cặp bản ghi được cắt thành 6 ô).
- Ghi kích thước khối và nhóm ngay trên trang: "khối 2 bản ghi, nhóm 2 khối".
- Thêm "ℓ: số nhóm" vào chú giải.
- Đổi dòng "Trực quan." thành: "Mỗi cặp nằm trong đúng một ô: không sót, không trùng."
- Vì trang có hình nên trần đếm giảm còn 30: bỏ câu "Hai quan hệ nhỏ: 2·3 = 6 tập, 5 bản ghi.", để nhãn trong hình mang các số này.

**`s04-01`: nhắc lại bài toán, làm rõ và nối các tính chất**
- Thêm "Nhắc lại: r, s, θ, M; đầu ra r ⋈θ s."
- Hàng 1, cột hệ quả: "không chỉ mục, không thứ tự: phải xét mọi cặp".
- Hàng 2: đổi "nhóm của r" thành "nhiều khối của r trong bộ nhớ" (chưa dùng chữ "nhóm").
- Hàng 3: thêm "(dùng ở mạch 5)".
- Việc của sinh viên nên khó hơn đọc bảng, ví dụ: "θ là r.A < s.A: những tính chất nào còn dùng được?"

**`s04-10`: đủ số liệu để tự kiểm, và lý do của quy tắc**
- Dùng đúng bảng ghi ở "Đối tượng trung tâm": `M | Quan hệ ngoài | ℓ | Lần truyền | Lần định vị | ms`, bốn hàng:

  | M | Quan hệ ngoài | ℓ | Lần truyền | Lần định vị | ms |
  |---|---|---|---|---|---|
  | 3 | bảng sinh viên | 100 | 40 100 | 200 | 4 810 |
  | 3 | bảng đăng ký học | 400 | 40 400 | 800 | 7 240 |
  | 20 | bảng sinh viên | 6 | 2 500 | 12 | 298 |
  | 20 | bảng đăng ký học | 23 | 2 700 | 46 | 454 |

  Ô chỉ chứa số không tính vào số đếm, nên thêm cột gần như không tốn chữ.
- Thêm một dòng lý do: "Hai cách chung số hạng b_r·b_s/(M − 2); chỉ khác phần cộng thêm, b_r hay b_s."
- Sửa Hệ quả cho đủ giả thiết: "khi b_r ≤ M − 2 hoặc M − 2 chia hết b_r".
- Đưa phản ví dụ b_r = 19, b_s = 36, M = 20 (91 so với 74 lần truyền) lên mặt trang. Nếu vượt trần 40 thì chuyển dòng "Lời giải" sang ghi chú diễn giả, vì bảng đã nói thay nó.

**`s04-09`: làm câu hỏi sắc hơn**
- Thêm dữ kiện: "b = 100 và 400; n = 5 000 và 10 000".
- Thêm dòng "Nhắc lại: vòng lặp lồng, đăng ký học ngoài 141 640 ms < sinh viên ngoài 220 410 ms."
- Lý do: hiểu nhầm số 2 chỉ lộ ra khi sinh viên thấy kết quả của vòng lặp lồng ngay trên trang. Ở `s04-10` cần câu chốt: "vòng lặp lồng đếm theo bản ghi (n_r), theo khối đếm theo khối (b_r)."

### Ưu tiên 2: đánh giá đủ theo NT-DSFA-14

**`s04-08`: thêm ms, so sánh, bộ nhớ và trường hợp tốt nhất**
- Thêm cột ms và một hàng "vòng lặp lồng, sinh viên ngoài | 2 000 100 | 5 100 | 220 410", cạnh hàng 40 100 | 200 | 4 810. Kèm "khoảng 46 lần".
- Tách chú giải: "(3) *nạp nhóm* · (4) *quét s*: mỗi nhóm 2 lần định vị".
- Thêm "Bộ nhớ: M ≥ 3, gồm (M − 2) + 1 + 1 khối."
- Thêm dòng "Trường hợp biên: b_r ≤ M − 2: b_r + b_s lần truyền, 2 lần định vị, ít nhất có thể."
- Thêm "Nhận xét. Chi phí I/O không phụ thuộc dữ liệu hay θ."
- Nếu được, đặt n_r·b_s + b_r cạnh ℓ·b_s + b_r, tô n_r và ℓ cùng vị trí để thấy n_r được thay bằng ℓ.

**`s04-07`: chứng minh đủ và có phi ví dụ**
- Bất biến: "… đầu ra là (B_1 ∪ ⋯ ∪ B_j) ⋈θ s, mỗi bản ghi một lần".
- Hàng duy trì: thêm "hợp theo k là B_j ⋈θ s, rời các nhóm trước (`s04-02`)".
- Trang mới khoảng 26/40 nên đủ chỗ cho phi ví dụ một dòng: "Quét s một lần, chia khối cho nhóm: mất d8N, d13N ở ô (1, C₂)." Đây là bằng chứng rõ nhất cho vế duy trì.

**`s04-06`: viết thành điểm cần lưu ý thật**
- "Mỗi nhóm định vị lại tới khối đầu của s; quên bước này là sai như phi ví dụ ở `s04-07`."
- "Nhóm cuối có thể ít hơn M − 2 khối (nhóm 2: [f7, m5], [q6])."
- "`theta` là hàm hai đối số, `bang` cho kết nối bằng: một mã dùng cho mọi θ."
- "j đếm từ 0 trong mã, từ 1 trong listing."
- Thêm một dòng hệ thống thật: "MySQL trước 8.0.20: `join_buffer_size` đóng vai M − 2 khối; số lần quét bảng trong = ℓ."

### Ưu tiên 3: chạy tay và chuyển mạch

**`s04-05`: số liệu tăng theo từng lượt bấm**
- Thêm dải bộ nhớ và bộ đếm (H3).
- Có thể tách lượt bấm 1 thành *nạp nhóm 1* và *ghép khối C₁*, để mỗi lượt bấm là một nhãn bước như phần chung quy định.

**`s04-04`: sửa vị trí dòng khối ra**
- Đưa dòng "nếu khối ra đầy: chuyển cho phép toán kế" vào trong nhánh `nếu θ`.
- Thêm dòng cuối cho KẾT-NỐI-THEO-KHỐI: "chuyển khối ra cuối nếu còn bản ghi".
- Thêm trường hợp biên b_r ≤ M − 2 (một nhóm), vì `s04-11` cần nó.

**`s04-11`: thêm cầu nối sang mạch 5**
- Trang còn dư chỗ (37/60). Thêm "Nhận xét. Quan hệ ngoài còn 2 bản ghi sau phép chọn: vẫn quét trọn 400 khối của bảng đăng ký học (≥ 44 ms)."
- Đây là câu mở mạch 5 mà phần chung (liên kết 4 → 5) yêu cầu, nhưng hiện chưa có trên mặt trang nào.

---

## Hình đề xuất

**H1: `phan-ra-nhom-khoi-slide.svg` cho `s04-02` (mới)**
- **Thành phần:** lưới 7 hàng × 5 cột.
  - Hàng là bản ghi của r: a3, b1, d8, d13, f7, m5, q6. Vạch mảnh ngăn các khối; vạch đậm ngăn hai nhóm, nhãn bên trái "B₁", "B₂".
  - Cột là bản ghi của s: aA, bG | cL, dN | mB, nhãn trên "C₁", "C₂", "C₃".
  - Mỗi ô giao là một chấm (35 cặp). Năm cặp khớp là chấm đặc kèm nhãn nhỏ: a3A, b1G, d8N, d13N, m5B. Các chấm còn lại rỗng.
  - Vạch đậm cắt lưới thành 6 ô chữ nhật, mỗi ô ghi số cặp: 8, 8, 4 / 6, 6, 3.
- **Chú thích:** "35 cặp · 6 ô · mỗi cặp đúng một ô · 5 cặp khớp".
- **Tác dụng:** cùng một hình cho thấy tính chất 1 (xét mọi chấm), tính chất 2 (cắt được thành ô) và MĐ 13.18. Hình này cũng là lớp 0 của lưới ở `s04-05`.

**H2: sửa `bo-nho-theo-khoi-slide.svg` cho `s04-03`**
- **Thành phần:** ba hàng cùng tỉ lệ.
  1. Vòng lặp lồng, M = 3: khối r 50 ô nhỏ, chỉ 1 ô viền đậm "đang dùng"; mũi tên "quét s: 5 000 lần".
  2. Theo khối, M = 3: cùng khối r, cả 50 ô viền đậm, nhãn "nhóm = 1 khối"; mũi tên "quét s: 100 lần".
  3. Theo khối, M = 20: 18 khối "nhóm của r", "đệm s", "ra"; mũi tên "quét s: 6 lần".
- **Thay thế có thể dùng:** đặt hai bản thu nhỏ của H1. Trái: vòng lặp lồng cắt lưới thành 7 dải ngang (7 lần quét). Phải: theo khối cắt thành 2 dải (2 lần quét).
- **Tác dụng:** tách phần lợi do dùng trọn khối khỏi phần lợi do thêm bộ nhớ.

**H3: bổ sung cho `luoi-theo-khoi-run-0..6.svg` (`s04-05`)**
- **Dải bộ nhớ** bên phải lưới: 4 hộp "nhóm (2 khối)", "đệm s", "ra"; mỗi lượt bấm ghi nội dung hiện tại, phần thay đổi viền đậm.
- **Bộ đếm** "truyền / định vị" tăng theo lượt bấm: 3/2 → 4/2 → 5/2 → 8/4 → 9/4 → 10/4.
- **Nhãn khối** trong hàng: [a3, b1] [d8, d13] | [f7, m5] [q6], để số "4" trong 4 + 2·3 nhìn thấy được.
- **Tác dụng:** công thức ℓ·b_s + b_r hiện ra từ chính các lượt bấm.

**H4 (tùy chọn, không thêm hình): bảng so sánh ở `s04-08`**
- Dùng bảng có cột ms (xem `s04-08` ở trên), không vẽ biểu đồ, để giữ trần 40.
- Các hàng: vòng lặp lồng 220 410; theo khối M = 3: 4 810; theo khối M = 20: 298; tốt nhất (b_r ≤ M − 2): 58 ms.

---

## Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

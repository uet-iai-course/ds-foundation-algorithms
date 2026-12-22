# Nhận xét của Claude CLI (thay Codex): mạch 5 "Kết nối dùng chỉ mục, trộn, băm và băm lai", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `b114f16` cộng thay đổi chưa commit; 18 trang (lec13-s05-00, lec13-s05-01, lec13-s05-02, lec13-s05-03, lec13-s05-04, lec13-s05-05, lec13-s05-06, lec13-s05-07, lec13-s05-08, lec13-s05-09, lec13-s05-10, lec13-s05-11, lec13-s05-12, lec13-s05-13, lec13-s05-14, lec13-s05-15, lec13-s05-16, lec13-s05-17).
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Kết nối dùng chỉ mục, trộn, băm và băm lai" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/5

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 18 trang của phần này, đúng thứ tự trình chiếu (lec13-s05-00, lec13-s05-01, lec13-s05-02, lec13-s05-03, lec13-s05-04, lec13-s05-05, lec13-s05-06, lec13-s05-07, lec13-s05-08, lec13-s05-09, lec13-s05-10, lec13-s05-11, lec13-s05-12, lec13-s05-13, lec13-s05-14, lec13-s05-15, lec13-s05-16, lec13-s05-17), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo phân tích mạch 5: Kết nối dùng chỉ mục, trộn, băm và băm lai (lec13-s05-00 → lec13-s05-17)

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 18 trang của mạch này, cộng với những gì các mạch 1–4 đã dạy.)*

### 1. Ý đồ của phần này

Mạch 4 đã cho một cách ghép dùng được với mọi điều kiện θ: kết nối theo khối, quét `s` một lần cho mỗi nhóm M−2 khối của `r`. Mạch 5 đưa ra bốn cách ghép khác. Mỗi cách tận dụng một đặc điểm của dữ liệu: có chỉ mục trên `s`, hai bảng đã sắp, hoặc điều kiện là so bằng nên chia được hai bảng bằng hàm băm. Cách cuối dùng phần bộ nhớ còn trống để bớt đọc ghi. Phần này đi theo thứ tự: tra chỉ mục cho `r` rất nhỏ, rồi trộn khi đã sắp, rồi băm khi hai bảng lớn và chưa sắp, cuối cùng là băm lai giữ một phân hoạch trong bộ nhớ.

Trang lec13-s05-00 hứa rằng "mỗi cách thắng kết nối theo khối trong một trường hợp". Số liệu trên các trang không cho tôi kể được trọn lời hứa đó:
- Chỉ mục chỉ thắng khi n_r ≤ 3 (lec13-s05-04).
- Trộn thắng khi hai bảng đã sắp: 2 050 ms. Nhưng con số 4 810 ms của kết nối theo khối không có trên trang lec13-s05-09, phải nhớ lại từ mạch 4.
- Băm chỉ thắng khi bảng lớn gấp 100 (lec13-s05-14).
- Băm lai thua trong mọi dòng của lec13-s05-17: 3 762 ms so với 250 ms của kết nối theo khối và 1 015,6 ms của băm với lô 5.

→ Quy tắc chọn thuật toán và trường hợp băm lai thực sự có lợi: **không rút ra được từ trang chiếu** (lec13-s05-00, lec13-s05-17).

### 2. Từng phương pháp

**a) Kết nối dùng chỉ mục (lec13-s05-01 → s05-04)**
- *Ý tưởng:* với mỗi bản ghi của `r`, tra chỉ mục trên `s` để lấy đúng các bản ghi khớp, thay vì quét lại cả `s`.
- *Từng bước:* đọc `r` theo khối. Với mỗi bản ghi `t_r`, đi từ gốc B+-Tree xuống lá, theo con trỏ ở lá tới các khối của bảng đăng ký học có bản ghi khớp, rồi ghép `t_r` với từng bản ghi đó.
- *Vì sao giải được vấn đề:* khi `r` chỉ có 2 sinh viên, mỗi lần tra đọc 3 khối, tổng 24,6 ms, thay vì quét 400 khối mất 44 ms.
- *Khác kết nối theo khối ở đâu:* không quét `s`. Chi phí tăng theo số bản ghi n_r chứ không theo số khối của `s`.
- *Chỗ hổng:*
  - Vì sao mỗi lần tra đọc **2** khối của bảng đăng ký học (số "+2" trong h_i + 2): **không rút ra được từ trang chiếu** (lec13-s05-01, s05-04). Sinh viên phải tự đoán rằng mỗi sinh viên trung bình có 10 000 / 5 000 = 2 lượt đăng ký, nằm ở 2 khối khác nhau.
  - "Còn 2 sinh viên" lấy từ đâu (sau một phép chọn?): **không rút ra được từ trang chiếu** (lec13-s05-01).

**b) Kết nối trộn (lec13-s05-05 → s05-09)**
- *Ý tưởng:* hai bảng đã sắp theo A thì các bản ghi cùng giá trị nằm liền nhau, nên đi một lượt song song như TRỘN là ghép đủ.
- *Từng bước:* lấy nhóm bản ghi liên tiếp cùng giá trị v ở `s`. Dời con trỏ của `r` qua các bản ghi nhỏ hơn v. Ghép mỗi bản ghi của `r` có giá trị bằng v với cả nhóm. Lặp lại tới khi `s` hết.
- *Vì sao giải được vấn đề:* mỗi khối của `r` và `s` chỉ đọc một lần, thay vì quét `s` 100 lần.
- *Khác chỉ mục ở đâu:* không cần chỉ mục, cần thứ tự. Ghép theo nhóm chứ không theo từng bản ghi.
- *Chỗ hổng:*
  - v_k trong bất biến chưa được định nghĩa trên trang (giá trị của nhóm thứ k của `s`): **không rút ra được từ trang chiếu** (lec13-s05-08).
  - Vì sao nhóm G_s phải vừa bộ nhớ: **không rút ra được từ trang chiếu** (lec13-s05-06).
  - Vì sao chi phí sắp `r` là 7 200 lần truyền, trong khi mạch 2 cho 6 800 (thêm một lần ghi kết quả sắp): **không rút ra được từ trang chiếu** (lec13-s05-09).

**c) Kết nối băm (lec13-s05-10 → s05-14)**
- *Ý tưởng:* chia cả hai bảng bằng cùng hàm băm h. Bản ghi khớp nhau thì cùng số phân hoạch, nên chỉ cần ghép từng cặp `r_i`, `s_i`.
- *Từng bước:* đọc `s` rồi `r`, mỗi bản ghi bỏ vào lô ra theo h(A), lô đầy thì ghi ra đĩa. Sau đó, với mỗi i: nạp `s_i` vào bảng băm W_i theo hàm h′, đọc `r_i` từng khối, tra thùng h′ rồi so A để xuất cặp khớp.
- *Vì sao giải được vấn đề:* mỗi khối chỉ được đọc, ghi rồi đọc lại, tức là ba lần, không cần sắp.
- *Khác trộn ở đâu:* thay "sắp" bằng "chia theo h". Mỗi khối 3 lần thay vì 2p+1 lần như khi sắp.
- *Chỗ hổng:*
  - Vì sao h′ ≠ h: **không rút ra được từ trang chiếu** (lec13-s05-11).
  - Chọn n_h thế nào, vì sao n_h = 5 khi M = 20: **không rút ra được từ trang chiếu** (lec13-s05-13, s05-14).
  - "Đệ quy" (recursive partitioning) là gì, và các số 6 500 / 6 000 tính ra sao: **không rút ra được từ trang chiếu** (lec13-s05-14).
  - Khi tràn bảng băm thì làm gì: **không rút ra được từ trang chiếu** (lec13-s05-14).
  - "h: chữ cái mod 3" chỉ đúng nếu đánh số a = 1. Nếu a = 0 thì cách chia khác hẳn. Trang không nói (lec13-s05-10).

**d) Kết nối băm lai (lec13-s05-15 → s05-17)**
- *Ý tưởng:* trong lúc phân hoạch, giữ luôn `s_0` trong bộ nhớ còn trống. Khi phân hoạch `r`, các bản ghi rơi vào phân hoạch 0 được dò ngay.
- *Từng bước:*
  - Phân hoạch `s`: bản ghi có h = 0 chèn vào W_0, còn lại ghi ra đĩa như cũ.
  - Phân hoạch `r`: bản ghi có h = 0 tra W_0 và xuất ngay.
  - Sau đó dựng và dò các phân hoạch 1 … n_h−1 như kết nối băm.
- *Vì sao giải được vấn đề:* `r_0` và `s_0` không bị ghi ra rồi đọc lại, bớt 2(b_r0 + b_s0) lần truyền.
- *Khác băm thường ở đâu:* dùng 20 khối "trống" để chứa dữ liệu thay vì bỏ phí.
- *Chỗ hổng:*
  - Dải giữa "lô 5" trong hình lec13-s05-15 dùng để làm gì (một cách khác để dùng bộ nhớ trống?): **không rút ra được từ trang chiếu**.
  - Số lần định vị 908 không có công thức: **không rút ra được từ trang chiếu** (lec13-s05-16, s05-17).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ không kể được |
|---|---|---|
| b_r(t_S+t_T) + n_r·c_s, c_s = (h_i+2)(t_S+t_T) (s05-04) | Phần (1): đọc từng khối của `r`, mỗi khối tốn một lần định vị và một lần truyền. Phần (2): mỗi bản ghi `r` tra một lần; mỗi lần tra đọc h_i nút của cây cộng các khối dữ liệu. So tổng với 44 ms của phép quét để biết khi nào chỉ mục thắng. | Vì sao "+2". Vì sao mỗi khối `r` cần một lần định vị. Vì sao dòng "2 sinh viên" bỏ hẳn phần (1). |
| b_r+b_s; ⌈b_r/b_b⌉+⌈b_s/b_b⌉ (s05-09) | Đọc mỗi khối một lần. Mỗi lô cần một lần định vị vì phải đọc xen kẽ `r` và `s`. | Lý do "xen kẽ" không ghi trên trang, phải tự suy. |
| r⋈s = ∪ r_i⋈s_i (s05-10) | Ghép cả hai bảng bằng gộp các phép ghép từng cặp cùng chỉ số. | Lý do một dòng (A bằng nhau ⇒ h bằng nhau) không ghi; chỉ có "(1) chỉ cặp cùng i". |
| (n_h+1)b_b ≤ M (s05-11) | Một lô vào cộng n_h lô ra phải vừa bộ nhớ; suy được từ mã giả PHÂN-HOẠCH. | Thiếu điều kiện thứ hai: s_i ≈ b_s/n_h phải vừa bộ nhớ. |
| Bảng chi phí băm, tổng ≤ 3(b_r+b_s)+4n_h (s05-13) | Mỗi khối đọc, ghi, đọc lại. | Số 2n_h (khối ghi dở của mỗi phân hoạch) và vì sao dựng/dò chỉ cần 2n_h lần định vị (mỗi phân hoạch coi như liền khối): **không rút ra được từ trang chiếu**. |
| 3(b_r+b_s) − 2(b_r0+b_s0) (s05-16) | Bớt lần ghi ra và lần đọc lại của phân hoạch 0. | Không có công thức số lần định vị tương ứng. |
| s_0 vừa M − n_h·b_b (s05-16) | Phần còn lại sau một lô vào và n_h−1 lô ra; đối chiếu được với dải 20 + 1 + 4 ở s05-15. | — |

**Tóm lại:** kể lại được ý tưởng và cách chạy của cả bốn thuật toán, nhờ ví dụ nhỏ dùng lại từ lec13-s01-09. Không kể được cách chọn tham số (n_h, chuyện đệ quy, tràn), lý do của h′, và quy tắc "khi nào dùng cách nào".

---

## Đối chiếu trình tự NT-DSFA-14

Thuật toán chính của mạch nên là **kết nối băm**: có tính chất phân rã và là cách duy nhất thắng khi hai bảng lớn. Chỉ mục và trộn là thuật toán phụ. Băm lai là bước cải tiến của băm.

| Bước chuẩn | Chỉ mục | Trộn | Băm (chính) | Băm lai (cải tiến) |
|---|---|---|---|---|
| Bài toán | dùng lại s01-09 | dùng lại | dùng lại | — |
| Ví dụ mở đầu | s05-01 (hình) | s05-05 (hình) | s05-10 (hình) | s05-15 (hình) |
| Ứng dụng thực tế | **thiếu** | **thiếu** | **thiếu** | **thiếu** |
| Tính chất (+ chứng minh) | **thiếu** (chỉ "Bảo đảm") | **thiếu** trang riêng | s05-10 có, **thiếu chứng minh một dòng** | — |
| Ý tưởng | s05-01 | s05-05 | s05-10 | s05-15 |
| Mã giả có hàm con | s05-02 (hàm con lấy từ bài trước) | s05-06 ✓ | s05-11 ✓ | s05-16, **chưa đầy đủ** |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s05-03 ✓ | s05-07 ✓ | s05-12 ✓ (theo lớp) | **thiếu** (s05-17 chỉ là bảng chi phí) |
| Cài đặt (điểm cần lưu ý) | **thiếu** | **thiếu** | **thiếu** | **thiếu** |
| Bất biến | — | s05-08 ✓ | **thiếu** | **thiếu** |
| Thời gian, bộ nhớ | s05-04 ✓ | s05-09 ✓ | s05-13 ✓, **thiếu điều kiện bộ nhớ trên n_h** | s05-16 chỉ có số lần truyền |
| Tốt / xấu / trung bình | s05-04 (đệm rỗng / đệm nút trong) | s05-09 (đã sắp / chưa sắp) | **thiếu** trường hợp xấu (khóa lệch) | **thiếu** |
| Cải tiến | — | **thiếu** (bỏ lần ghi sau khi sắp) | băm lai ✓ | — |
| Bài tập cuối mạch | **thiếu** | **thiếu** | **thiếu** | ghép vào s05-17, không có trang riêng |

### Các chỗ lệch trình tự

1. **Ứng dụng thực tế vắng ở cả bốn thuật toán.** lec13-s01-11 chỉ nhắc MySQL 8.0 dùng băm. Cần cho biết thuật toán nào đóng vai trò gì trong hệ thống thật: nút Nested Loop + Index Scan, Merge Join, Hash Join trong kế hoạch truy vấn của PostgreSQL; hash join có từ MySQL 8.0.18; sort-merge join là mặc định của Spark SQL; SQL Server dùng băm lai. Các hệ này đều có trong tài liệu tham khảo ở lec13-s06-07.
2. **Thuật toán chính (băm) chưa đi đủ vòng.** Thiếu bất biến và tính đúng (trong khi thuật toán phụ là trộn lại có, lec13-s05-08). Thiếu trang cài đặt: chọn n_h, lý do h′ ≠ h, lấy bảng nhỏ làm quan hệ dựng, xử lý tràn. Thiếu phân tích trường hợp xấu: khóa lệch, phải phân hoạch đệ quy. Đệ quy và tràn chỉ xuất hiện như một dòng bảng và một dòng chữ ở lec13-s05-14.
3. **Thứ tự "tính chất → ý tưởng" bị gộp.** Ở lec13-s05-01, s05-05, s05-15, động cơ, ý tưởng và hình nằm chung một trang, không có trang tính chất riêng. Ví dụ với trộn, tính chất cần nêu là "đã sắp ⇒ mọi bản ghi cùng giá trị nằm liền nhau ở cả hai bảng".
4. **Băm lai thiếu ví dụ chạy tay ngay sau mã giả** (lec13-s05-16 → s05-17). Mã giả cũng chưa đầy đủ: hai thủ tục cùng tên PHÂN-HOẠCH-LAI nhưng khác tham số; "KẾT-NỐI-BĂM với PHÂN-HOẠCH-LAI" không phải một thủ tục hoàn chỉnh.
5. **Không có trang "Cài đặt"** cho thuật toán nào. Mạch 2 và mạch 4 đều có (lec13-s02-08, lec13-s04-06).
6. **Bài tập cuối mạch** chỉ là một dòng "Câu hỏi (Bài tập 13.5)" nằm dưới bảng ở lec13-s05-17, không có trang riêng như lec13-s02-12, lec13-s04-11. Cũng không có bài tập nào cho chỉ mục hoặc trộn.
7. **Số liệu hiện dần theo lượt bấm** chỉ có ở s05-03, s05-07, s05-12. Hình s05-01, s05-05, s05-15 và các bảng chi phí s05-04, s05-09, s05-13, s05-14, s05-17 hiện một lần.

---

## Góp ý trình bày (xếp theo mức ưu tiên)

### A. Lấp các chỗ "không rút ra được" (ưu tiên cao nhất)

1. **lec13-s05-13 / s05-14: điều kiện chọn n_h.** Thêm một trang "Chọn n_h" ngay trước bảng chi phí.
   - Hai điều kiện: (i) s_i ≈ b_s/n_h phải vừa phần bộ nhớ dành cho dựng (theo chính lời giải ở s05-12); (ii) (n_h+1)·b_b ≤ M. Ghép lại được M cỡ √(b_s·b_b), đúng con số mà lec13-s06-02 dùng nhưng mạch 5 chưa hề rút ra.
   - Hình đề xuất: dải M = 20 ô. Hàng trên là lúc phân hoạch: 1 lô vào và 5 lô ra, mỗi lô 3 ô. Hàng dưới là lúc dựng/dò: s_i chiếm b_s/n_h ô, cộng 1 ô đệm dò và 1 ô ra. Tô đỏ phần vượt khung nếu có.
2. **Số liệu chưa khớp với chính giả thiết "không tràn".**
   - M = 20, n_h = 5: s_i = 20 khối = M, không còn chỗ cho đệm dò mà lời giải s05-12 đòi.
   - "gấp 100": s_i = 400 = M.
   - "băm, n_h = 4, b_b = 5" ở s05-17: s_i = 25 = M.

   Nên nói rõ mô hình bỏ qua khối đệm dò và khối ra, hoặc chọn lại n_h (ví dụ M = 20, n_h = 6, b_b = 2) rồi tính lại.
3. **lec13-s05-11: lý do h′ ≠ h.** Thêm chú thích: "trong `s_1` mọi bản ghi đều có h = 1; băm lại bằng h thì dồn hết vào một thùng". Trong hình s05-12, chia W_1 thành vài thùng theo h′ để thấy a3 chỉ phải so với aA.
4. **lec13-s05-14: phân hoạch đệ quy và tràn.**
   - Hình đề xuất: cây phân hoạch với M = 3. Mỗi tầng tách đôi (M−1 = 2 nhánh), qua q = ⌈log₂(100/3)⌉ = 6 tầng thì mỗi lá ≤ 1 khối. Bên cạnh có bộ đếm "mỗi tầng: đọc 500 + ghi 500" để ra 6·1 000 + 500 = 6 500 lần truyền.
   - Thêm một dòng về tràn: khóa lệch làm một s_i quá lớn → chia lại riêng phân hoạch đó, hoặc dự trù n_h lớn hơn khoảng 20%. Đây chính là phần "trường hợp xấu nhất".
5. **lec13-s05-01 / s05-04:**
   - Ghi "mỗi sinh viên ≈ 10 000/5 000 = 2 lượt đăng ký, ở 2 khối khác nhau (chỉ mục không phân cụm) → +2".
   - Nói rõ "2 sinh viên" là kết quả của một phép chọn, ví dụ `WHERE ID IN (…)`.
   - Dòng "2 sinh viên" nên giữ phần (1) bằng 4,1 ms, hoặc ghi "r đã ở bộ nhớ".
6. **lec13-s05-10:** đổi nhãn thành "h = (thứ tự chữ cái, a = 1) mod 3" và ghi ví dụ "d = 4 → 1".
7. **lec13-s05-08:** định nghĩa v_k = giá trị A của nhóm thứ k của `s`. Đặt bất biến cạnh hình s05-05: vạch ngang ở mức v_k, phía trên là "đã xuất đủ".
8. **lec13-s05-09:** ghi rõ "6 800 (sắp, mạch 2) + 400 (ghi kết quả đã sắp để trộn đọc lại) = 7 200". Thêm một dòng "cải tiến": cho lượt trộn cuối của phép sắp đẩy thẳng vào kết nối trộn, bỏ được lần ghi và đọc lại này.

### B. Làm rõ "khi nào dùng cách nào" (ý đồ của mạch)

9. **Đặt một vạch mốc cố định trên mọi trang chi phí.** Ở s05-04, s05-09, s05-14, s05-17, vẽ thanh ngang mảnh "kết nối theo khối: 4 810 ms (M = 3) / 298 ms (M = 20) / 250 ms (M = 25)" cùng tỉ lệ với thanh của thuật toán đang xét. Khi đó sinh viên thấy ngay: chỉ mục với 5 000 sinh viên mất 123 410 ms (và vẫn khoảng 61 910 ms nếu nút trong đã ở bộ đệm); trộn chưa sắp mất 34 654 ms; cả hai đều thua xa 4 810 ms.
10. **Câu chuyển tiếp giữa các thuật toán.** Từ chỉ mục sang trộn (đầu s05-05), thêm: "r lớn (5 000 bản ghi): tra chỉ mục 123 410 ms, thua theo khối 25 lần → cần cách không tra từng bản ghi". Câu "Theo khối, M = 3: quét 100 lần" ở s05-05 nên thêm "nếu hai bảng đã sắp sẵn".
11. **lec13-s05-15 → s05-17: băm lai.**
    - Đổi tiêu đề hình thành "Hai cách dùng 19 khối trống". Dải giữa: lô lớn, bớt lần định vị. Dải dưới: giữ s_0, bớt lần truyền.
    - Ở s05-17, thêm kết luận: trên đĩa từ với b_b = 1, định vị chiếm 97% thời gian nên băm lai chỉ bớt được khoảng 10%. Băm lai có lợi khi truyền là phần đắt (bộ nhớ flash, hoặc bảng lớn so với M). Có thể thêm một dòng tính băm lai trên flash.
    - Nếu không, s05-00 nên sửa lời hứa "mỗi cách thắng một trường hợp".
12. **lec13-s05-14:** tách cột M đang lẫn tên phương pháp ("theo khối, 20", "gấp 100, 400") thành các cột *Phương pháp | Bảng | M | n_h | b_b*. Thay bảng bằng ba cặp thanh chồng (truyền / định vị) giống hình lec13-s06-03 và đưa hình đó lên đây.

### C. Gắn ví dụ nhỏ với công thức (hiện dần theo lượt bấm)

13. **lec13-s05-03:** thêm cột "lần đọc (đệm nút trong)". Mỗi lượt bấm cộng 1 lá + số khối khớp. Kết thúc bằng "7 lần tra × c_s" để nối thẳng sang n_r·c_s ở s05-04. Thêm hình B+-Tree nhỏ trên `s` (khóa a, b, c, d, m); mỗi lượt bấm tô đường đi từ gốc xuống lá.
14. **lec13-s05-07:** biến hình s05-05 thành chuỗi lượt bấm. Hai con trỏ u_r, u_s dời dần, nhóm G_s đóng khung, f7 và cL tô xám khi bị bỏ qua. Bộ đếm "khối đã đọc của r, của s" kết thúc ở b_r + b_s.
15. **lec13-s05-12:** thêm bộ đếm "đọc / ghi / đọc lại" cho mỗi bản ghi khi đi qua phân hoạch rồi dựng/dò, kết thúc ở 3 × 12 = 36. Đây là phiên bản thu nhỏ của 3(b_r+b_s). Ghi kết quả là "a3A, d8N…" như các trang khác, không dùng "(a, 3, A)".
16. **Thêm ví dụ chạy tay cho băm lai ngay sau s05-16**, cùng dữ liệu nhỏ:
    - Khi phân hoạch `s`, cL (h = 0) vào thẳng W_0 trong bộ nhớ; aA, dN, mB, bG ghi ra đĩa.
    - Khi phân hoạch `r`, f7 (h = 0) dò W_0 ngay và không khớp; các bản ghi khác ghi ra đĩa.
    - Bộ đếm: 12 → 10 bản ghi bị ghi ra; bớt 2·(1+1) lần truyền so với s05-12.
    - Đổi tên hai thủ tục thành PHÂN-HOẠCH-GIỮ(s) và PHÂN-HOẠCH-DÒ(r, W_0), và viết KẾT-NỐI-BĂM-LAI(r, s) thành một thủ tục đầy đủ.

### D. Hoàn thiện vòng thuật toán chính

17. **Thêm trang "Tính đúng: kết nối băm"**, cùng dạng s05-08.
    - Bất biến: sau cặp i đã xuất (r_0⋈s_0) ∪ … ∪ (r_i⋈s_i).
    - Khởi tạo rỗng.
    - Duy trì: DÒ so A sau khi tra thùng h′.
    - Kết thúc: theo phân rã ở s05-10, với chứng minh một dòng "t_r.A = t_s.A ⇒ h(t_r.A) = h(t_s.A)"; các phân hoạch rời nhau nên không có cặp nào bị xuất hai lần.
18. **Thêm trang "Cài đặt"** cho cả mạch:
    - Chỉ mục: nút trong nằm trong bộ đệm.
    - Trộn: G_s vượt bộ nhớ thì phải đọc lại; khóa trùng ở cả hai bảng.
    - Băm: chọn quan hệ nhỏ làm quan hệ dựng; h′ ≠ h; dự trù n_h; ghi phân hoạch theo lô nên đọc lại cần ⌈b/b_b⌉ lần định vị (lý do của 2n_h).
    - Băm lai: chọn phân hoạch 0 đủ nhỏ.
19. **Thêm trang "Ứng dụng"**: một bảng *Hệ thống | Thuật toán | Khi nào được chọn*, chẳng hạn kế hoạch truy vấn của PostgreSQL hiện Hash Join hay Merge Join, MySQL từ 8.0.18, Spark SQL, SQL Server.
20. **Tách bài tập ra trang riêng** ở cuối mạch. Giữ 13.5 và thêm một câu cho chỉ mục hoặc trộn. Ví dụ lấy từ lec13-s06-05: "3 sinh viên, h_i = 4, bộ đệm rỗng: chỉ mục hay theo khối?"

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 7 |

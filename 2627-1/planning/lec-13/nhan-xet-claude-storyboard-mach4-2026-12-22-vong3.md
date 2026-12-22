# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét storyboard mạch 4 sau chỉnh sửa (vòng 3): kết nối vòng lặp lồng theo khối, Bài 13

Trong báo cáo, `s04-mm` là viết tắt của `lec13-s04-mm`.

---

## Kể lại như sinh viên

*Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của `s04-00` … `s04-11`, coi như đã học mạch 1.*

### 1. Ý đồ của phần này

Ở mạch 1, vòng lặp lồng ghép hai bảng bằng cách quét lại cả bảng trong cho mỗi bản ghi của bảng ngoài. Với M = 3, bảng đăng ký học bị quét 5 000 lần, mất 220 410 ms; tôi đọc số này ở `s04-09`. Mạch này vẫn ghép được với mọi điều kiện θ, nhưng mỗi lần quét bảng trong phục vụ cả một nhóm khối của bảng ngoài. Nhờ vậy bảng trong chỉ bị quét 100 lần và chỉ tốn 4 810 ms (`s04-03`, `s04-08`). Mạch đi theo thứ tự: tính chất, phân rã theo nhóm khối, ý tưởng, mã giả, chạy tay, cài đặt, tính đúng, chi phí, chọn quan hệ ngoài, rồi bài tập với bộ nhớ không giới hạn.

**Chỗ chưa kể được:**
- **Không rút ra được từ trang chiếu (`s04-03`):** vì sao 5 000 lần quét lại thành 100 lần. Hình ghi "1 bản ghi" và "nhóm: 1 khối", nhưng không trang nào của mạch nói một khối chứa 50 bản ghi sinh viên. "100 khối" chỉ xuất hiện từ `s04-09`. Trang ý tưởng cũng không ghi thời gian, nên tôi không thấy cái lợi tính bằng ms ở đúng trang nêu ý tưởng.

### 2. Các phương pháp và thuật toán

**a) Vòng lặp lồng (nhắc lại để so sánh: `s04-03`, `s04-08`, `s04-09`)**
- **Ý tưởng:** mỗi bản ghi của r quét cả s một lần.
- **Khác cách mới ở đâu:** trong bộ nhớ cũng có một khối của r, nhưng mỗi lần quét s chỉ phục vụ 1 bản ghi.
- **Không rút ra được từ trang chiếu (`s04-08`):** hàng "vòng lặp lồng" ghi 1 000 400 lần truyền và 141 640 ms, tức đăng ký học làm quan hệ ngoài. Trong khi đó `s04-03` nói vòng lặp lồng "quét s 5 000 lần", tức sinh viên làm quan hệ ngoài. Hàng "bảng mẫu, M = 3" ngay dưới cũng là sinh viên ngoài. Tôi đang so hai cách xếp khác nhau mà không biết, và không giải thích được con số 1 000 400.

**b) Kết nối vòng lặp lồng theo khối (thuật toán chính)**
- **Ý tưởng trong một câu:** nạp một nhóm M − 2 khối của r vào bộ nhớ, rồi quét s một lần cho cả nhóm. Mỗi khối của s đi qua một khối đệm, kết quả ra một khối ra.
- **Các bước, kể theo listing `s04-04`:**
  1. Tính số nhóm ℓ.
  2. Với mỗi nhóm: định vị tới phần kế tiếp của r và đọc tối đa M − 2 khối liền nhau (*nạp nhóm*).
  3. Định vị về đầu s và đọc lần lượt từng khối vào khối đệm (*quét s*).
  4. Với mỗi khối của s, so mọi bản ghi của nhóm với mọi bản ghi của khối, cặp nào khớp thì đưa vào khối ra (*ghép khối*). Khối ra đầy thì chuyển cho phép toán kế; xong hết thì chuyển nốt khối ra cuối.
- **Vì sao giải được vấn đề:** hình `s04-02` cho thấy 35 cặp nằm trong lưới, lưới bị cắt thành 6 ô và mỗi chấm thuộc đúng một ô. Thuật toán đi qua đủ 6 ô (`s04-05`), nên không sót và không trùng (`s04-07`).
- **Khác vòng lặp lồng ở đâu:** số lần quét s là ℓ (số nhóm) thay cho số bản ghi của r.
- **Chạy tay (`s04-05`):** tôi theo được lưới 2 nhóm × 3 khối. Bộ đếm tăng dần qua các lượt: 3·2, 4·2, 5·2, 8·4, 9·4, 10·4.
- **Chỗ chưa kể được:**
  - **Không rút ra được từ trang chiếu (`s04-02`):** vì sao "M = 4" lại cho nhóm B₁ gồm 4 bản ghi. Quan hệ "nhóm = M − 2 khối" chỉ xuất hiện ở trang sau (`s04-03`); "mỗi khối 2 bản ghi" ở `s04-05`. Hình không có vạch ngăn khối bên trong nhóm. Mệnh đề không nói nhóm là gì và không nói các nhóm rời nhau. Tôi chỉ thấy điều đó nhờ nhìn hình.
  - **Không rút ra được từ trang chiếu (`s04-05`):** lúc nào cái gì nằm trong bộ nhớ (nhóm đứng yên, khối C_k đi qua khối đệm). Lượt 1 gộp *nạp nhóm*, *quét s* và *ghép khối*, nên tôi không tách được 2 lần định vị thành một lần cho nạp nhóm và một lần cho quét s.
  - **Không rút ra được từ trang chiếu (`s04-07`):** phi ví dụ "hai nhóm chung một lần quét s: mất d8N, d13N". Đọc chữ, tôi hình dung cả hai nhóm cùng nằm trong bộ nhớ trong một lần quét, mà như thế thì không mất gì. Trang không nói nhóm 1 chỉ gặp C₁, còn nhóm 2 gặp C₂ và C₃. Hàng "duy trì" cũng không cho lý do của vế "mỗi cặp một lần".
  - **Không rút ra được từ trang chiếu (`s04-06`):** "Định vị trước mỗi lần quét s: 2ℓ lần định vị". Định vị trước mỗi lần quét s chỉ cho ℓ lần. Câu này mâu thuẫn với listing.

**c) Quy tắc chọn quan hệ ngoài (`s04-09`, `s04-10`)**
- **Ý tưởng:** quan hệ ít khối hơn làm quan hệ ngoài.
- **Đọc được từ bảng:** lần truyền gần bằng nhau (40 100 so với 40 400), lần định vị gấp 4 (200 so với 800). Dòng nhắc vòng lặp lồng mới thêm ở `s04-09` cho thấy trực giác của mạch 1 ("đăng ký học ngoài nhanh hơn") không còn đúng. Bản này làm tốt chỗ đó.
- **Không rút ra được từ trang chiếu (`s04-10`):**
  - vì sao lần truyền gần bằng nhau, tức vì sao chỉ có phần cộng thêm là khác;
  - giả thiết "M − 2 chia hết b_r" dùng để làm gì. Cả hai hàng M = 20 đều không thỏa giả thiết (18 không chia hết 100) mà quy tắc vẫn đúng. Không có phản ví dụ nên tôi không biết bỏ giả thiết thì hỏng ở đâu.

### 3. Các công thức chính

| Công thức | Kể lại được | Không rút ra được |
|---|---|---|
| r ⋈θ s = ∪_j ∪_k (B_j ⋈θ C_k) (`s04-02`) | Kết quả là hợp các phần ghép của từng nhóm với từng khối của s. Mỗi cặp nằm trong đúng một ô của lưới (hình, dòng "Trực quan."). | Mệnh đề không có giả thiết "nhóm rời nhau" và kết luận "các tập rời nhau". Nhóm và khối lấy kích thước từ đâu (M = 4 đứng trước khi M − 2 được định nghĩa). |
| ℓ = ⌈b_r/(M − 2)⌉ (`s04-04`, `s04-08`) | Số nhóm cần để phủ r, cũng là số lần quét s. | Trang ý tưởng `s04-03` chỉ có "ℓ = 100", không có công thức. |
| ℓ·b_s + b_r (`s04-08`) | (1) *quét s*: ℓ lần, mỗi lần b_s khối; (2) *nạp nhóm*: mỗi khối của r đọc một lần. Khớp số 10 ở `s04-05`. | Không đặt cạnh n_r·b_s + b_r để thấy ℓ thay cho n_r. `s04-05` viết "4 + 2·3", `s04-08` viết "2·3 + 4". |
| 2ℓ lần định vị (`s04-08`) | Suy được nếu đọc kỹ hai dòng "định vị" của listing. | Chú giải không tách 2ℓ thành hai phần; `s04-06` còn nói sai (xem trên); hình chạy tay gộp hai lần định vị vào một lượt. |
| Cột ms (`s04-08`, `s04-10`) | Có số. | Phép đổi 0,1 · truyền + 4 · định vị không có ở trang nào của mạch 4. |
| Hệ quả chọn quan hệ ngoài (`s04-10`) | Phát biểu. | Lý do (số hạng chính b_r·b_s/(M − 2) như nhau ở hai cách); giả thiết thay thế b_r ≤ M − 2; phản ví dụ 91 so với 74. |

**Kết luận phần kể lại:** ý đồ và cách thuật toán chạy kể được gần đủ, rõ hơn hẳn vòng trước nhờ hình `s04-02`. Vẫn còn lỗ ở `s04-02` (kích thước nhóm), `s04-03` (50 bản ghi/khối), `s04-07` (phi ví dụ), `s04-08` (hàng vòng lặp lồng lệch cách xếp, 2ℓ) và `s04-10` (giả thiết của hệ quả). Ý 3 chưa làm được đầy đủ.

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Hình H1 cho phân rã; sửa câu sai "6 tập chứa 35 cặp"; dòng "Trực quan." nói "đúng một ô"; thêm "rời nhau" | `s04-02` | **Làm phần lớn** | Hình H1 vào gần đúng đặc tả: lưới 7 × 5, 6 ô, số cặp 8, 8, 4 / 6, 6, 3, năm chấm khớp. Câu thay số đã đổi "tập" thành "ô", hết sai. "Trực quan. Mỗi cặp ở đúng một ô." đúng ý. **Còn thiếu:** "rời nhau" trong mệnh đề; vạch ngăn khối trong nhóm; "M = 4" đứng trước khi M − 2 được định nghĩa. |
| So hai cách ở cùng M, có công thức ℓ, lý do số 100, 220 410 ms | `s04-03` | **Làm một phần** | Hình đã sửa: hàng dưới cùng M = 3, "nhóm: 1 khối", "quét s: 100 lần". Đây là thay đổi tốt nhất của trang. Chữ chưa đổi: vẫn chưa có công thức ℓ, "50 bản ghi" và 220 410 ms. Mục "Sản phẩm" đòi sinh viên nói được ⌈b_r/(M − 2)⌉ mà công thức này không có trên trang. |
| Nhắc lại bài toán; lý do tính chất 1; bỏ "nhóm"; bỏ g; việc của sinh viên khó hơn | `s04-01` | **Làm ít** | Đã thêm "Nhắc lại: r ⋈θ s: mọi cặp thỏa θ", nhưng chưa có M và chưa nói đầu vào, đầu ra. Ba hàng gần như giữ nguyên: "nhóm" vẫn được dùng trước khi định nghĩa; g vẫn chưa định nghĩa. Câu hỏi cho sinh viên vẫn có đáp án in sẵn trong bảng. |
| Bảng đủ cột ℓ, truyền, định vị, ms | `s04-10` | **Giữ tốt** | — |
| Lý do của quy tắc; hệ quả đủ giả thiết; phản ví dụ 91/74 | `s04-10` | **Chưa làm** | Mục 0 điểm 4 của phần chung vẫn ghi phản ví dụ "ở ghi chú diễn giả", mà ghi chú diễn giả không gửi người rà. |
| Nhắc lại kết quả vòng lặp lồng | `s04-09` | **Làm tốt** | Dòng "sinh viên ngoài 220 410 ms, đăng ký học ngoài 141 640 ms" làm lộ được hiểu nhầm số 2. Trang chạm trần 40. |
| Hàng vòng lặp lồng; tách 2ℓ; công thức ms; bộ nhớ; điều kiện của hàng tốt nhất, 58 ms; câu "không phụ thuộc dữ liệu" | `s04-08` | **Làm một phần, có lệch mới** | Đã thêm hàng vòng lặp lồng, nhưng dùng cách xếp đăng ký học ngoài (1 000 400; 141 640), lệch với `s04-03` và với hàng "bảng mẫu, M = 3" (sinh viên ngoài). Các ý còn lại chưa làm. |
| Bất biến có "mỗi cặp một lần"; hàng duy trì dựa vào phân rã; phi ví dụ ghi cách chia | `s04-07` | **Làm một phần** | Vế "mỗi cặp một lần" đã vào bất biến. Hàng duy trì chưa nêu lý do của vế đó. Phi ví dụ vẫn chưa ghi cách chia nên dễ đọc sai (xem phần kể lại). |
| Điểm cần lưu ý thật; dòng MySQL; sửa mục "2ℓ" | `s04-06` | **Làm một phần** | Đã thêm dòng MySQL, lấp được bước 3 của NT-DSFA-14 trong mạch. Mục "2ℓ" vẫn sai. Mục "Việc của sinh viên" (chạy với `vet`) không có gì trên trang để làm theo. |
| Bộ nhớ trong hình chạy tay; nhãn khối; tách lượt 1; thứ tự "2·3 + 4" | `s04-05` | **Chưa làm** | Bộ đếm theo lượt vẫn đúng. Có thêm một mâu thuẫn mới về lớp 0 (xem mục "Nhất quán"). |
| Dòng chuyển khối ra cuối; trường hợp biên b_r ≤ M − 2 | `s04-04` | **Làm đủ** | Còn hai lỗi nhỏ: chữ "ghi khối ra cuối" lệch với "chuyển cho phép toán kế" và với quy ước không tính lần ghi kết quả; cột trái giờ 9 dòng, mục mật độ vẫn ghi 8. |
| Câu nối sang mạch 5 | `s04-11` | **Chưa làm** | Trang còn khoảng 30 chỗ trống trên trần 60. |

**Hai đề xuất của vòng trước cần sửa lại:**
- **Ví dụ nhóm cuối ngắn (`s04-06`):** vòng trước lấy "nhóm 2 là [f7, m5], [q6]" làm ví dụ, nhưng ví dụ này sai: b_r = 4, M − 2 = 2, nên nhóm 2 vẫn đủ 2 khối; chỉ *khối* [q6] là ngắn. Ví dụ đúng: M = 20, b_r = 100 cho năm nhóm 18 khối và nhóm cuối 10 khối.
- **Mã trang trên mặt trang (`s04-07`):** vòng trước đề xuất ghi "(`s04-02`)" trên mặt trang. Như vậy là vi phạm VP8 (không mã nội bộ); nên viết "theo phân rã".

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá, chỗ lệch |
|---|---|---|
| 1. Bài toán | mạch 1; `s04-01` | **Lệch nhẹ:** dòng "Nhắc lại" chỉ nhắc định nghĩa, chưa có đầu vào M; "Đầu vào, Đầu ra" đầy đủ phải đến `s04-04`. |
| 2. Ví dụ | mạch 1; hình `s04-02` | Đạt: hai quan hệ nhỏ hiện lại dưới dạng nhãn hàng và cột của lưới. |
| 3. Ứng dụng thực tế | `s01-11`; `s04-06` | Đã có dòng MySQL. **Lệch nhẹ về vị trí:** nằm ở bước cài đặt. Dòng này cũng chưa nói vai trò cụ thể "mỗi lần đầy bộ đệm, quét bảng trong một lần: ℓ lần quét". |
| 4. Tính chất, có chứng minh | `s04-01`, `s04-02` | Hình làm thay chứng minh trực quan, như vậy là tốt. **Lệch:** tính chất 1 không có lý do; mệnh đề thiếu giả thiết "rời nhau" và kết luận "đôi một rời nhau"; "nhóm" và "M = 4" dùng trước bước ý tưởng, nơi chúng được định nghĩa. |
| 5. Ý tưởng | `s04-03` | Đúng chỗ, hình đã khớp chữ. **Thiếu:** công thức ℓ, 50 bản ghi/khối, ms. |
| 6. Mã giả + chạy tay | `s04-04`, `s04-05` ▶ | Đạt: ba thủ tục có tên, nhãn ▷ khớp fragment, bộ đếm hiện dần theo lượt bấm. Còn thiếu trạng thái bộ nhớ; lượt 1 và lượt 4 gộp ba bước. |
| 7. Cài đặt | `s04-06` | **Lệch nội dung:** hai trong ba mục mô tả lại thuật toán chứ không phải điểm dễ sai; mục 2 sai. |
| 8a. Bất biến và cách giữ | `s04-07` | Bất biến đủ hai vế. Hàng "duy trì" chỉ giữ được vế "đúng", chưa giữ vế "mỗi cặp một lần". Phi ví dụ chưa ghi cách chia. |
| 8b. Thời gian, bộ nhớ | `s04-08` | Có thời gian. **Thiếu** dòng bộ nhớ (M − 2 + 1 + 1), phép đổi ra ms và giả thiết "khối liền nhau" mà 2ℓ cần. |
| 8c. Tốt nhất, xấu nhất, trung bình | `s04-08` | Có hàng tốt nhất nhưng thiếu điều kiện b_r ≤ M − 2 và ô ms (58). **Thiếu** câu "chi phí không phụ thuộc dữ liệu hay θ, nên xấu nhất = trung bình". |
| 8d. Đánh giá trên ví dụ | `s04-09`, `s04-10` | Câu hỏi đạt. Lời giải thiếu lý do; hệ quả thiếu giả thiết và phản ví dụ. |
| 9. Cải tiến | mạch 5 | **Lệch nhẹ:** mạch 4 không nêu giới hạn mở ra mạch 5 (còn 2 bản ghi ngoài vẫn quét trọn 400 khối). |
| 10. Bài tập | `s04-11` | Đạt. Lưu ý: hàng "tốt nhất, ℓ = 1" ở `s04-08` gần như đã cho đáp án câu (a). |

---

## Nhất quán giữa các tệp (cần sửa trước khi dựng)

1. **Lớp 0 của `luoi-theo-khoi-run`:** `s04-02` ghi hình phân rã (lưới chấm 7 × 5) "dùng lại làm lớp 0 của `luoi-theo-khoi-run`". Nhưng mục 5 của phần chung tả lớp 0 là lưới ô 2 × 3. Người dựng không biết theo bên nào. Đề xuất chọn lưới chấm (xem H3 bên dưới).
2. **`bo-nho-theo-khoi-slide.svg`:** mục 5 của phần chung vẫn tả hàng dưới ở dạng M tổng quát ("quét s: ℓ lần") rồi nối thêm "v4: …". Nên viết lại một mô tả duy nhất theo v4.
3. **`s04-08` và `s04-03`:** hàng vòng lặp lồng phải dùng cùng cách xếp (sinh viên ngoài, 220 410 ms) với `s04-03` và với hàng "bảng mẫu, M = 3".
4. **Thứ tự số hạng:** `s04-05` viết "4 + 2·3", trong khi công thức và bảng `s04-08` viết "2·3 + 4".
5. **`s04-04`:** cột trái giờ là 9 dòng; sửa mục mật độ và bảng listing ở mục 4 của phần chung.

---

## Đề xuất sửa theo trang

Số đếm sau sửa là ước lượng; tác giả cần đo lại bằng `deck_lint.py`.

### Ưu tiên 1: những chỗ chặn việc kể lại

**`s04-07`: phi ví dụ phải nói ai gặp ai**
- Lý do: câu hiện tại dễ đọc thành "hai nhóm cùng trong bộ nhớ", mà khi đó không mất gì.
- Thay bằng: "Phi ví dụ: quét s một lần, chia khối cho nhóm: nhóm 1 gặp C₁, nhóm 2 gặp C₂, C₃; ô (1, C₂) bị bỏ: mất d8N, d13N."
- Hàng duy trì: "*quét s* gặp mọi C_k; ô mới rời ô cũ (theo phân rã)".
- Nếu vượt trần 40: thêm hình H4 (trần 30) và đưa "mất d8N, d13N" vào nhãn hình.

**`s04-08`: so đúng cặp, tách 2ℓ, đủ trường hợp**
- Hàng vòng lặp lồng: "vòng lặp lồng | 2 000 100 | 5 100 | 220 410" (sinh viên ngoài, cùng cách xếp với hàng M = 3).
- Chú giải: "lần định vị: 2ℓ = ℓ *nạp nhóm* + ℓ *quét s*".
- Dòng "Mô hình": "r, s trên khối liền nhau; ℓ = ⌈b_r/(M − 2)⌉; ms = 0,1·truyền + 4·định vị".
- Hàng tốt nhất: "tốt nhất, b_r ≤ M − 2 | b_r + b_s | 2 | 58" (bảng mẫu với M ≥ 102).
- Dòng "Trực quan.": "Mỗi nhóm quét s một lần, bất kể dữ liệu hay θ." Dòng này phủ luôn ý xấu nhất = trung bình.
- Để không vượt trần: bỏ hàng "quan hệ nhỏ", vì số 10 và 4 đã ở `s04-05`.

**`s04-10`: cho thấy giả thiết để làm gì**
- Lời giải: "sinh viên; truyền chỉ khác phần cộng (100 so với 400 khối), định vị 2ℓ: 200 so với 800."
- Hệ quả: "b_r ≤ b_s, và b_r ≤ M − 2 hoặc M − 2 chia hết b_r: r làm ngoài."
- Thêm: "Bỏ giả thiết: b_r = 19, b_s = 36, M = 20: r ngoài 91, s ngoài 74 lần truyền." Dòng này đồng thời giải đáp thắc mắc "hai hàng M = 20 không thỏa giả thiết mà vẫn đúng": giả thiết là điều kiện đủ.
- Nếu vượt trần 40: rút nhãn cột bảng, hoặc đưa phản ví dụ thành hai hàng bảng: "20 | 19 khối | 2 | 91 | 4" và "20 | 36 khối | 2 | 74 | 4".

**`s04-02`: cho đủ định nghĩa trước khi dùng**
- Dưới "Mệnh đề.": "r chia thành các nhóm rời nhau B_j (khối liền nhau), s thành các khối C_k:".
- Dòng thay số: "Khối 2 bản ghi, nhóm 2 khối." Bỏ "M = 4" (M − 2 chưa xuất hiện); các số 35, 6, 5 để nhãn hình mang.
- Dòng "Trực quan.": "Mỗi cặp ở đúng một ô: không sót, không trùng."
- Hình (sửa H1): vạch mảnh ngăn khối trong nhóm (a3, b1 | d8, d13 ‖ f7, m5 | q6) và giữa các cột; chú thích "35 cặp · 6 ô".

**`s04-03`: cho thấy cái lợi đến từ dùng trọn khối**
- Dòng 1: "Vòng lặp lồng, M = 3: mỗi bản ghi sinh viên quét s: 5 000 lần, 220 410 ms."
- Dòng 2: "Kết nối theo khối (block nested-loop join): mỗi nhóm M − 2 khối quét s một lần, ℓ = ⌈b_r/(M − 2)⌉; M = 3: 100 lần."
- Hình: khối r trong bộ nhớ vẽ 50 ô nhỏ.
  - Hàng trên chỉ 1 ô viền đậm, nhãn "1 bản ghi".
  - Hàng dưới cả 50 ô viền đậm, nhãn "cả khối: 50".
  - Cạnh r trên đĩa có nhãn "100 khối".
  - Tùy chọn hàng ba M = 20: "nhóm: 18 khối", "quét s: 6 lần", để thấy M − 2 ở dạng tổng quát.

### Ưu tiên 2: cài đặt và tính chất

**`s04-06`: bốn điểm dễ sai thật**
1. "Mỗi nhóm định vị lại về khối đầu của s; bỏ bước này thì nhóm sau không gặp C₁."
2. "Nhóm cuối có thể ngắn: M = 20, b_r = 100: năm nhóm 18 khối, nhóm cuối 10 khối."
3. "`ket_noi.py`: `theta` là hàm hai đối số; `vet` ghi từng ô của lưới." Dòng này cho sinh viên cái để làm đúng việc ghi trong mục "Việc của sinh viên".
4. "MySQL trước 8.0.20: `join_buffer_size` đóng vai nhóm; mỗi lần đầy, quét bảng trong một lần."

Bỏ mục "2ℓ" sai; ý này chuyển sang chú giải của `s04-08`.

**`s04-01`**
- "Nhắc lại: đầu vào r, s, θ, bộ nhớ M khối; đầu ra r ⋈θ s."
- Ba hàng:
  - "θ tùy ý, không chỉ mục" | "chỉ loại cặp sau khi xét: xét mọi cặp";
  - "θ chỉ phụ thuộc hai bản ghi" | "khối s đang đọc ghép được mọi bản ghi r trong bộ nhớ";
  - "kết nối bằng r.A = s.A" | "cặp khớp có cùng A (mạch 5)".
- Việc của sinh viên: "θ là r.A < s.A: hàng nào còn dùng được?"

### Ưu tiên 3: chạy tay, listing, câu nối

- **`s04-05`:**
  - Dòng số đếm viết "2·3 + 4 = 10 lần truyền; 2 nhóm × (1 nạp + 1 quét) = 4 lần định vị".
  - Thêm "Vòng lặp lồng: quét s 7 lần, 25 lần truyền" để thấy ℓ = 2 thay cho n_r = 7. Trang còn chỗ: 17/30.
  - Tách lượt 1 và lượt 4 (xem H3).
- **`s04-04`:** đổi "ghi khối ra cuối" thành "chuyển khối ra cuối"; sửa số dòng.
- **`s04-11`:** thêm "Nhận xét. Còn 2 sinh viên sau phép chọn: vẫn quét trọn 400 khối, ít nhất 44 ms." Dòng này mở mạch 5 và lấp bước 9.

---

## Hình đề xuất

**H3: `luoi-theo-khoi-run-0..8.svg` cho `s04-05`, lớp 0 là hình phân rã của `s04-02`**
- **Lớp 0:** lưới chấm 7 × 5 của `s04-02` với vạch khối và vạch nhóm, chưa tô ô nào. Hình này nối thẳng mệnh đề phân rã với lần chạy.
- **Chia lượt:** 9 lượt.
  - (1) *nạp nhóm 1*: hộp "bộ nhớ: B₁" viền đậm bên trái hai hàng khối đầu; bộ đếm "2 · 1".
  - (2) *quét s*, *ghép khối* C₁: ô (B₁, C₁) viền đậm, nhãn trên cột "đệm: C₁", hai chấm a3A, b1G có nhãn; "3 · 2".
  - (3) C₂: d8N, d13N; "4 · 2".
  - (4) C₃: ô trống; "5 · 2".
  - (5) *nạp nhóm 2*: hộp "bộ nhớ: B₂"; "7 · 3".
  - (6)–(8) C₁, C₂, C₃ của nhóm 2, với m5B ở C₃; "8 · 4", "9 · 4", "10 · 4".
  - (9) dòng số đếm.
- **Chú giải bộ đếm:** "truyền · định vị".
- **Nguyên tắc:** chỉ thêm, không thay phần đã hiện (đúng quy tắc fragment). Hộp "bộ nhớ" của nhóm 1 vẫn còn khi hộp nhóm 2 hiện, nên ghi rõ "B₁ (lần 1)", "B₂ (lần 2)".
- **Kết quả khi hiện hết:** đọc được b_r = 4 qua hai bước *nạp nhóm*, 2ℓ = 2 + 2 qua bốn mức tăng định vị, và 6 ô đúng là 6 ô của mệnh đề.

**H4: lưới nhỏ cho phi ví dụ ở `s04-07`**
- Lưới ô 2 × 3 thu nhỏ.
- Ô (1, C₁), (2, C₂), (2, C₃) nền nhạt, nhãn "quét một lần".
- Ô (1, C₂) gạch chéo, nhãn "mất d8N, d13N"; ô (1, C₃) và (2, C₁) để trống, nhãn "bỏ, trống".
- Câu chú thích trên trang: "Bộ nhớ chỉ giữ một nhóm."

**H2 (sửa tiếp) cho `s04-03`:** theo mô tả ở Ưu tiên 1: 50 ô nhỏ trong khối r, nhãn "1 bản ghi" và "cả khối: 50", tùy chọn hàng M = 20.

---

## Điểm

So với vòng trước, `s04-02` có hình và hết câu sai, `s04-03` có hình cùng M, `s04-04` và `s04-09` làm đủ. Các lỗ ở `s04-07`, `s04-08`, `s04-10`, `s04-06` vẫn còn, và hàng vòng lặp lồng mới ở `s04-08` tạo thêm một chỗ lệch. Phần kể lại chưa làm được đầy đủ chỉ từ mặt trang và hình, và ý 3 cũng chưa đủ, nên ba tiêu chí có điều kiện đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |

# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 05 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html` tại `d2561ad`; 9 trang (lec05-s06-00, lec05-s06-01, lec05-s06-02, lec05-s06-03, lec05-s06-04, lec05-s06-05, lec05-s06-06, lec05-s06-07, lec05-s06-08).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 9 trang của phần này, đúng thứ tự trình chiếu (lec05-s06-00, lec05-s06-01, lec05-s06-02, lec05-s06-03, lec05-s06-04, lec05-s06-05, lec05-s06-06, lec05-s06-07, lec05-s06-08), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec05-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa lần 3, mạch 6 "Tổng kết" (lec05-s06-00 → lec05-s06-08)

## Kể lại như sinh viên

Mục này chỉ dựa vào ảnh và chữ trên 9 trang. Kiến thức từ mạch 1–5 chỉ được dùng để đọc ký hiệu, không dùng để lấp chỗ trang còn thiếu.

### 1. Ý đồ của phần này

Kho có 10⁶ tài liệu. Ta cần một biểu diễn vừa giữ được Jaccard vừa so nhanh. Trang lec05-s06-01 trả lời theo ba bước:
- Tập shingle giữ Jaccard cao sau một lần thay ký tự (≥ 0,9996), nhưng chiếm 449 928 byte.
- Tập mã giữ được Jaccard khi g đơn ánh, nhưng so mỗi cặp tốn tới 10⁵ phép, cả kho tới 579 ngày.
- Chữ ký chỉ 1 024 byte, so mỗi cặp 256 phép, cả kho 1,48 ngày, độ lệch chuẩn ≤ 1/32.

Sau đó phần này đi qua các trang sau:
- lec05-s06-02: bản đồ cho thấy mỗi bước bỏ một chi phí (mũi tên đỏ) và đổi lại một giả thiết.
- lec05-s06-03: bảo đảm của từng thuật toán.
- lec05-s06-04: bất biến và chi phí.
- lec05-s06-05: các trường hợp tập rỗng.
- Cuối cùng là câu hỏi tự kiểm tra và bài tập.

Những chỗ chưa kể lại được:
- Chữ "**vẫn** 1,48 ngày" cho thấy tác giả coi con số này còn chậm. Nhưng vì sao còn chậm và bước tiếp theo là gì thì **không rút ra được từ trang chiếu** (lec05-s06-01). Dòng "Bài 06: chỉ so các cặp ứng viên" vẫn chỉ có ở lec05-s06-08, không có gì nối với con số 1,48 ngày.
- 0,9996 ứng với k bằng bao nhiêu thì **không rút ra được từ trang chiếu** (lec05-s06-01). Trang chỉ ghi |A| = 49 992, không ghi k = 9.

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Làm gì, từng bước | Vì sao giải được | Khác cách trước |
|---|---|---|---|---|
| TẠO-TẬP-SHINGLE | Trượt cửa sổ k ký tự và gom các đoạn thành tập. | Trượt qua w cửa sổ, cắt một đoạn, chỉ chèn khi đoạn chưa có (lec05-s06-02, bất biến ở lec05-s06-04). **Kể được.** | Thay một ký tự chỉ đổi ≤ k cửa sổ, nên Jaccard còn cao. | Là điểm xuất phát. Mũi tên đỏ nêu giới hạn: gấp chín bộ nhớ, và hai bản chỉ khác ngắt dòng vẫn bị tách xa. |
| TẠO-TẬP-MÃ | Chuẩn hóa, cắt, rồi băm mỗi đoạn thành mã 4 byte. | Gọi CHUẨN-HÓA-KHOẢNG-TRẮNG, cắt cửa sổ, băm, chèn mã. Ví dụ "ab␣ab, ab␣␣↵ab: 1/3 thành 1" cho đoán được rằng chuẩn hóa gộp các ký tự trắng. Vì sao phải "chuẩn hóa **trước**" khi cắt: **không rút ra được từ trang chiếu** (lec05-s06-02). | Giữ Jaccard nếu g đơn ánh. | Bộ nhớ ≤ 4w byte thay cho w chuỗi. Đổi lại cần giả thiết g đơn ánh. |
| Cầu nối (lưới nhỏ) | Hàng là một mã, cột là một tài liệu, ô 1 nghĩa là mã thuộc tài liệu. | **Kể được.** | | |
| CHỮ-KÝ-HOÁN-VỊ (gọi MINHASH) | Theo mỗi thứ tự ngẫu nhiên, mỗi tập ghi phần tử đứng đầu của nó. | Duyệt theo thứ tự đến phần tử đầu tiên thuộc tập ("đã duyệt ∉ S"). Làm với n thứ tự thì được n số. **Kể được.** | "Đầu hợp thuộc giao; π_i đều" (lec05-s06-03) và ví dụ 80/120. Bước nối "mỗi phần tử của hợp đứng đầu như nhau, nên xác suất trùng bằng giao/hợp" **không rút ra được từ trang chiếu** (lec05-s06-03). | So 256 phép thay cho 10⁵ phép. Nhưng mỗi hoán vị chiếm 1,7·10¹⁰ byte = 2³² × 4 (nay đã ghi phép tính). |
| TÍNH-CHỮ-KÝ (gọi CẬP-NHẬT-HÀNG) | Thay hoán vị bằng hàm băm, đọc mỗi hàng một lần và giữ số nhỏ nhất. | "Quét hàng", "min hàng đã đọc". Hai bước then chốt **không rút ra được từ trang chiếu** (lec05-s06-02, lec05-s06-04): khởi tạo mọi ô bằng +∞, và chỉ cập nhật các cột có ô 1 ở hàng đang đọc. Sinh viên chỉ đoán ngược được từ cột +∞ ở lec05-s06-05 và hạng tử nL. | "f_i song ánh, cảm sinh hoán vị đều". **Kể được.** | Không phải lưu hoán vị. Đổi lại tốn 1,1·10¹² phép băm = 256 × 2³². |
| TÍNH-CHỮ-KÝ-THEO-NHÓM | Một hàm băm chia hàng thành n nhóm, mỗi nhóm cho một tọa độ. | "Một hàm băm, n nhóm hàng, min mỗi nhóm". "Theo mã" và "theo f(r)" là hai cách xếp hàng vào nhóm (theo số hiệu hàng hay theo giá trị băm), nhưng điều này chỉ đoán được. | "Theo mã: có thể lệch; theo f(r): không chệch; trung bình đều". Vì sao trung bình đều lại lệch (vì SIM là trung bình có trọng số theo cỡ hợp), và vì sao chia theo f(r) thì hết lệch: **không rút ra được từ trang chiếu** (lec05-s06-02, lec05-s06-03). Việc cách này **mất cận 1/(2√n)** nay không còn ở trang nào của mạch 6. | Số phép băm giảm n lần. |
| ƯỚC-LƯỢNG-JACCARD | Đếm số tọa độ trùng rồi chia cho n. | "ŝ: tỷ lệ ô trùng" (lec05-s06-02). Ở lec05-s06-05, hai tập rỗng cho 1 và (∞,0),(∞,6) cho 1/2, nên suy ra được quy tắc "+∞ = +∞ cũng tính là trùng". **Kể được.** | | Không có dòng nào ở lec05-s06-03 và lec05-s06-04. |
| ƯỚC-LƯỢNG-BỎ-VÔ-CỰC | Bỏ các tọa độ mà cả hai bên đều +∞ rồi mới đếm. | Nay **suy được từ bảng** lec05-s06-05: hai tập rỗng cho "không xác định", nhóm rỗng cho 0. Quy tắc này chưa được viết thành câu. | Sửa được hai cặp mà cách đếm thường làm sai. | Ở sơ đồ, hàm này được "dùng kèm" TÍNH-CHỮ-KÝ-THEO-NHÓM. |

### 3. Từng công thức chính

- **SIM ≥ (|A|−k)/(|A|+k)** (lec05-s06-03): tử số là cỡ giao, mất tối đa k; mẫu số là cỡ hợp, thêm tối đa k. Câu "hai hiệu ≤ k" cùng nhãn "≤ k cửa sổ đổi" ở lec05-s06-02 đủ để **kể được**. Còn thiếu điều kiện ℓ ≥ k.
- **𝔼ŝ = s** (lec05-s06-03): trung bình qua các lần chọn ngẫu nhiên, tỷ lệ ô trùng bằng Jaccard. Trên trang không định nghĩa s. Phải nhờ cột "SIM: s" ở lec05-s06-05 mới đoán ra.
- **Độ lệch chuẩn ≤ 1/(2√n)**: với n = 256 thì bằng 1/32, khớp với lec05-s06-01. Chữ "độc lập" giải thích vì sao sai số giảm theo √n. Thừa số 1/2 (phương sai một tọa độ ≤ 1/4): **không rút ra được từ trang chiếu** (lec05-s06-03).
- **Các chi phí O(1+wk), O(w²k), O(ℓ+wk), nC→nRC, nC+nR′+nL, nC+R′+L** (lec05-s06-04):
  - w, k, ℓ, n có trên sơ đồ lec05-s06-02. C và R không có ở trang nào của mạch 6.
  - Mỗi hạng tử đo việc gì (khởi tạo nC, băm nR′, so nL), và vì sao trường hợp xấu nhất là w²k: **không rút ra được từ trang chiếu**.
- **1/195; 579 ngày; 1,48 ngày; 2³² × 4 byte; 256 × 2³² phép băm** (lec05-s06-01, lec05-s06-02): đều kể được, vì phép tính nay đã ghi trên trang.
- **"S₁,S₃: 1/6 so với 1/5"** (lec05-s06-02): hai số này là gì (kỳ vọng ŝ khi chia theo mã, so với SIM) và S₁,S₃ là tập nào (tám hàng, khác S₁,S₄ ở hộp ngay trên): **không rút ra được từ trang chiếu**.
- **Bảng tập rỗng** (lec05-s06-05): kể được. Riêng ô "𝔼 = s" thiếu ŝ.

---

## Đối chiếu với nhận xét trước

| Trang | Đề xuất trước | Trạng thái | Thực hiện tốt đến đâu |
|---|---|---|---|
| lec05-s06-00 | Đồng bộ tên trang với phụ đề | Một phần | lec05-s06-03 đã đổi thành "bảo đảm và giả thiết". lec05-s06-04 vẫn là "tính đúng và chi phí", trong khi phụ đề ghi "bất biến và chi phí". |
| lec05-s06-01 | Lời giải ba vế, có vế "so nhanh" | **Đã làm** | Tốt: câu hỏi đã được trả lời đủ hai vế. Nhưng mỗi vế chưa có chữ "nhưng …" (gấp chín bộ nhớ; 10⁵ phép so), nên lý do phải sang bước sau còn nằm hết trong hình. |
| lec05-s06-01 | Các hàng của hình hiện cùng nhịp với lời giải | Chưa làm | Hình hiện ngay từ đầu. Số 579 / 1,48 lộ ra trước khi bấm Lời giải. |
| lec05-s06-01 | Mũi tên "1,48 ngày → Bài 06" | Chưa làm | Đây là chỗ hổng lớn nhất của ý đồ. |
| lec05-s06-01 | "1 024 = 256 × 4 byte" | **Đã làm** | Tốt. |
| lec05-s06-01 | Sửa "theo nhóm: không cận" | Đã gỡ | Gỡ thì hết mơ hồ, nhưng ý "theo nhóm mất cận 1/(2√n)" nay biến mất khỏi cả mạch (xem lec05-s06-03). |
| lec05-s06-02 | Đảo lớp: giới hạn đỏ hiện trước, bảo đảm sau | **Đã làm** | Đúng trình tự: giới hạn → bảo đảm → số ví dụ → Lời giải (bấm 4). Câu hỏi giờ là câu hỏi thật. |
| lec05-s06-02 | Chú giải | **Đã làm**, thiếu một mục | Có ba mục (dữ liệu, giới hạn, bảo đảm). Thiếu mục "khung nét đứt = bước bị thay", mà khung nét đứt dùng cả ở lec05-s06-01. |
| lec05-s06-02 | Mũi tên đỏ "gấp chín" nối hai hộp dữ liệu | Chưa làm | Nhờ chú giải đã đọc được. Nhưng đoạn đỏ "10⁵ phép so/cặp" vẫn **chính là đường dữ liệu** từ tập mã sang bài toán 2, nên đỏ vừa là giới hạn vừa là luồng. |
| lec05-s06-02 | Gỡ năm số ví dụ sang lec05-s06-03 | Chưa làm | Sơ đồ vẫn có khoảng 45 nhãn. S₁ vẫn mang hai nghĩa trên cùng một trang. |
| lec05-s06-02 | Ghi phép tính dưới hai số đỏ | **Đã làm** | Tốt. |
| lec05-s06-02 | Tên đầy đủ THEO-NHÓM; hộp ƯỚC-LƯỢNG-JACCARD | Một phần | Tên đã đầy đủ. Chưa có hộp ước lượng; nhãn "ŝ" vẫn đứng lơ lửng, không có mũi tên nào nối tới. |
| lec05-s06-02 | "theo f(r): không chệch" | **Đã làm** | Khớp với lec05-s06-03. |
| lec05-s06-03 | Cột "Vì sao" hiện sau | **Đã làm** | Tốt: sinh viên có một lượt bấm để tự nghĩ. |
| lec05-s06-03 | Cột ví dụ | Chưa làm | |
| lec05-s06-03 | Viết lại ô "Vì sao" của THEO-NHÓM và HOÁN-VỊ | Rất ít | Chỉ thêm chữ "trung bình đều". Chưa có vế "SIM lấy trọng số theo cỡ hợp", cũng chưa có "phương sai ≤ 1/4". |
| lec05-s06-03 | "khi và chỉ khi"; định nghĩa s | Chưa làm | "đúng khi" có thể đọc là "chính khi", nhưng vẫn nước đôi. |
| lec05-s06-03 | Hai dòng cho các thuật toán ước lượng | Chưa làm | |
| lec05-s06-04 | Cách giữ bất biến cho ba hàng dưới | Chưa làm | |
| lec05-s06-04 | Trường hợp xấu nhất của TẠO-TẬP-MÃ; ký hiệu; hàng ước lượng | Chưa làm | Nửa dưới trang vẫn trống. |
| lec05-s06-05 | Tách cột ŝ thành hai thuật toán | **Đã làm, tốt** | Ba cột ƯỚC-LƯỢNG-JACCARD, BỎ-VÔ-CỰC, SIM, khung xanh ở đúng hai ô sai, hiện qua 9 lượt bấm. "BỎ-VÔ-CỰC sửa cả hai" nay thấy ngay trên bảng. |
| lec05-s06-05 | Hàng 4 trùng tên S₄ | **Đã làm** | Viết thẳng {4,5,6}, {7}. Gọn. |
| lec05-s06-05 | Dải hình "Giá sốc" → tập rỗng → +∞ | Chưa làm | Dòng "Giá sốc" vẫn tách khỏi bảng. |
| lec05-s06-05 | Hàng "khác rỗng: mỗi tọa độ một hoán vị" | Chưa làm | |
| lec05-s06-06 | Ghi kết quả đã dùng; câu 4 khớp lec05-s06-03 | Chưa làm | Bốn đáp án vẫn đúng (đã kiểm lại: 9 983/10 001 ≈ 0,99820; n = 2 500; f = 1,3,0,2,4 cho (1,0,2,0)). |
| lec05-s06-07 | Tên ngắn cho mục tiêu | Chưa làm | |
| lec05-s06-08 | Chuyển dòng "Bài 06" | Chưa làm | |

**Tóm lại:** khoảng 12/27 đề xuất đã làm (tính cả ba chỗ gỡ). Phần làm được trúng các chỗ then chốt về dẫn dắt:
- thứ tự lớp ở lec05-s06-02;
- lời giải đủ hai vế ở lec05-s06-01;
- bảng hai ước lượng ở lec05-s06-05;
- cột "Vì sao" hiện sau ở lec05-s06-03.

Phần chưa làm gần như trùng với những chỗ "không rút ra được từ trang chiếu":
- mối nối sang Bài 06;
- vì sao chia nhóm theo f(r) thì không chệch;
- các hạng tử chi phí;
- bước khởi tạo +∞ và "chỉ cột có ô 1".

---

## Vấn đề còn lại và đề xuất theo trang

### lec05-s06-01 "Vấn đề trung tâm"

1. **Khép ý đồ sang Bài 06 (ưu tiên 1).** Thêm bấm 4:
   - một mũi tên từ ô đỏ "vẫn 1,48 ngày" sang một khung ở góc dưới phải;
   - trong khung ghi "vẫn so **mọi** 5·10¹¹ cặp → Bài 06: chỉ so các cặp ứng viên";
   - gỡ dòng này khỏi lec05-s06-08.

   Không thêm trang.
2. **Thêm "nhưng" vào từng vế của Lời giải**, và cho hàng tương ứng trong hình hiện cùng lượt:
   - bấm 1: "tập shingle: một lần thay ≥ 0,9996 (k = 9), **nhưng** 449 928 byte, gấp chín";
   - bấm 2: "tập mã: giữ Jaccard khi g đơn ánh, **nhưng** tới 10⁵ phép so mỗi cặp";
   - bấm 3: "chữ ký: 256 phép so, nhanh ≈ 390 lần, lệch chuẩn ≤ 1/32".

   Mỗi lượt cho hiện đúng một hàng của hình, để không lộ đáp án trước.
3. Cột "mỗi cặp" ở hàng tập shingle đang là "—". Nên ghi "tới 10⁵" như tập mã, hoặc chú thích "như tập mã". Nếu không, sinh viên dễ hiểu là tập shingle không so được.
4. Khung nét đứt của tập shingle cần một chú thích nhỏ "bị thay ở bước sau", hoặc dùng chung chú giải với lec05-s06-02.

### lec05-s06-02 "Từ tài liệu tới chữ ký"

1. **Tách màu "giả thiết đổi lại" khỏi "bảo đảm".** Lời giải nói "đổi lại một giả thiết", nhưng trên sơ đồ mọi nhãn đều xanh, nên sinh viên không chỉ ra được giả thiết nào. Ở lớp bấm 2, mỗi hộp nên có một nhãn màu tím bắt đầu bằng "đổi lại:":
   - TẠO-TẬP-MÃ: "g đơn ánh";
   - CHỮ-KÝ-HOÁN-VỊ: "π_i đều, độc lập";
   - TÍNH-CHỮ-KÝ: "f_i cảm sinh hoán vị đều";
   - THEO-NHÓM: "chia theo f(r); mất cận 1/(2√n)".

   Thêm mục thứ tư vào chú giải: "chữ tím: giả thiết đổi lại". Thêm mục thứ năm: "khung nét đứt: bước bị thay".
2. **Gỡ năm số ví dụ** (3/7; 1/3 thành 1; 80/120; f₁,f₂ cho đúng π₁,π₂; 1/6 so với 1/5) sang cột "Ví dụ trong bài" ở lec05-s06-03. Lớp bấm 3 bị bỏ, Lời giải lên bấm 3. Sơ đồ bớt khoảng 6 dòng chữ cỡ nhỏ (hiện chừng 13–15 px trên khổ 1600 px, khó đọc khi chiếu). S₁ cũng không còn mang hai nghĩa trên một trang.
3. **Mỗi hộp ghi bước chạy trong một dòng**, thay cho các nhãn ngắn hiện tại, để sinh viên kể lại được thuật toán:
   - TÍNH-CHỮ-KÝ: "khởi tạo +∞; mỗi hàng băm n lần; giữ min ở cột có ô 1";
   - THEO-NHÓM: "mỗi hàng băm 1 lần; vào nhóm ⌊f(r)/m⌋; giữ min của nhóm".

   Chỗ trống có sẵn nhờ gỡ số ví dụ ở điểm 2.
4. **Tách luồng và giới hạn ở đoạn "10⁵ phép so/cặp":**
   - đường từ tập mã sang cột dọc của bài toán 2 vẽ màu xanh đậm (dữ liệu);
   - nhãn đỏ "10⁵ phép so/cặp" đặt trên một mũi tên đỏ riêng, ngắn, chĩa vào hộp CHỮ-KÝ-HOÁN-VỊ.

   Đồng thời dời nhãn "10⁵…" khỏi mép hộp tập mã (hiện đè lên viền), và dời "gấp chín; ngắt dòng" khỏi đường dọc.
5. Thêm hộp nhỏ "ƯỚC-LƯỢNG-JACCARD: đếm tọa độ trùng / n", có mũi tên từ hộp chữ ký, thay cho nhãn lơ lửng "ŝ: tỷ lệ ô trùng".

### lec05-s06-03 "Bảo đảm và giả thiết"

1. **Ô "Vì sao" của TÍNH-CHỮ-KÝ-THEO-NHÓM** (chỗ kể lại hổng nặng nhất) viết lại thành hai vế:
   - "theo mã: ŝ lấy trung bình **đều** Jaccard các nhóm, còn SIM lấy trung bình **có trọng số theo cỡ hợp** (1/6 so với 1/5)";
   - "theo f(r): phần tử nhỏ nhất của mỗi khoảng được bốc đều từ hợp".

   Ở cột Bảo đảm thêm "không có cận 1/(2√n): một f cho mọi tọa độ, các tọa độ phụ thuộc nhau".
2. **CHỮ-KÝ-HOÁN-VỊ** thêm hai ý: "mỗi phần tử hợp đứng đầu như nhau → giao/hợp", và "phương sai một tọa độ ≤ 1/4 → 1/(2√n)".
3. **Cột "Ví dụ trong bài"** nhận các số gỡ từ lec05-s06-02:
   - abcdabd/abcxabd, k = 2: 3/7 = cận;
   - ab␣ab / ab␣␣↵ab: 1/3 → 1;
   - S₁,S₄: 80/120;
   - f₁,f₂ → π₁,π₂;
   - {4,5,6},{2,3,4}: 1/6 so với 1/5.

   Bảng đang bắt đầu ở khoảng y ≈ 260/900, phía trên còn trống khoảng 150 px. Kéo tiêu đề lên là đủ chỗ cho cột thứ tư.
4. Dòng ký hiệu dưới bảng: "s = SIM(S,T); ℓ ≥ k". Sửa "đúng khi" thành "khi và chỉ khi". Tránh để "S ∪ T ≠ ∅" bị ngắt dòng giữa công thức.
5. Thêm hai dòng rút gọn:
   - ƯỚC-LƯỢNG-JACCARD: "𝔼ŝ = s khi mọi tọa độ hữu hạn";
   - ƯỚC-LƯỢNG-BỎ-VÔ-CỰC: "chỉ đếm tọa độ có ít nhất một bên hữu hạn".

### lec05-s06-04 "Tính đúng và chi phí"

1. Đổi tiêu đề thành "Tổng kết: bất biến và chi phí" cho khớp phụ đề.
2. **Chú thích hạng tử** ngay trong ô, ví dụ "nC (khởi tạo +∞) + nR′ (băm) + nL (so)". Hai ô còn lại ghi tương tự: "R′ (băm 1 lần)", "L (so 1 lần)". Nhờ vậy, đọc ô chi phí là kể lại được cách thuật toán chạy.
3. **Cách giữ bất biến** cho các hàng:
   - HOÁN-VỊ: "giữ: chỉ đi tiếp khi u ∉ S";
   - TÍNH-CHỮ-KÝ: "giữ: so ở cột c ∈ K(r)";
   - THEO-NHÓM: "như trên, trong nhóm của hàng";
   - TẠO-TẬP-MÃ: "như trên, mỗi **mã** một bản".
4. TẠO-TẬP-MÃ thêm "O(ℓ + w²k) xấu nhất (một thùng)". Thống nhất đơn vị cột Bộ nhớ: "≤ wk = 449 928 byte" và "≤ 4w = 199 968 byte".
5. **Dùng nửa dưới trang đang trống:**
   - Thêm hàng ƯỚC-LƯỢNG-JACCARD: "đếm trùng; n phép so mỗi cặp; O(1) bộ nhớ".
   - Thêm một biểu đồ thanh nằm ngang, thang logarit, so chi phí trên kho (n = 256). Ba thanh: HOÁN-VỊ 4,4·10¹² byte; TÍNH-CHỮ-KÝ 1,1·10¹² phép băm + 1,3·10¹³ phép so; THEO-NHÓM 4,3·10⁹ phép băm + 5·10¹⁰ phép so. Số đã có ở lec05-s05-14.
   - Dòng ký hiệu đủ: "w cửa sổ, k độ dài, ℓ ký tự, n độ dài chữ ký, C tài liệu, R = 2³² hàng, R′ hàng có ô 1, L ô 1".

### lec05-s06-05 "Xử lý tập rỗng"

1. **Dải hình thay cho dòng "Giá sốc"**, đặt ngay dưới câu hỏi, gồm bốn ô nối bằng mũi tên:
   - "Giá sốc" (7 ký tự) và "Mua ngay" (8 ký tự);
   - "0 cửa sổ dài 9" → "∅, ∅";
   - "cột (+∞, …, +∞)";
   - kết luận màu đỏ "hai quảng cáo khác hẳn mà ŝ = 1".

   Ghi nhãn hàng "hai tập rỗng" là "Giá sốc, Mua ngay", và hàng "một tập rỗng" là "Giá sốc, một bài báo". Trên và dưới trang còn trống khoảng 150 px, đủ chỗ.
2. Hàng 1 đổi thành "khác rỗng, mỗi tọa độ một hoán vị". Hàng 4 cũng là hai tập khác rỗng, nên nhãn hiện tại tự mâu thuẫn. Hàng 4 thêm "(f = (3r+1) mod 8, hàng 0–3 | 4–7)".
3. Sửa ô "𝔼 = s" thành "𝔼ŝ = s". Tiêu đề cột ghi đủ "ƯỚC-LƯỢNG-BỎ-VÔ-CỰC", hoặc chú thích "viết tắt".
4. Lời giải nên viết thành câu quy tắc của hàm: "BỎ-VÔ-CỰC bỏ tọa độ cả hai bên +∞; không còn tọa độ thì trả 'không xác định'".
5. Trang này là bài tập (05.16), nên tiêu đề nên theo mẫu "Bài tập: tập rỗng" như các mạch trước.

### lec05-s06-06 "Câu hỏi tự kiểm tra"

Câu hỏi yêu cầu "nêu kết quả đã dùng", nên mỗi đáp án cần thêm một cụm nhỏ:
1. "(Mệnh đề cận, lec05-s02-03)".
2. "(độ lệch chuẩn, lec05-s04-11)".
3. Nhắc lại "S₁={a,d}, S₂={c}, S₃={b,d,e}, S₄={a,c,d}; f: 1,3,0,2,4; gcd(2,5)=1".
4. "f_i cảm sinh hoán vị đều", cho khớp với lec05-s06-03.

### lec05-s06-07 "Bài tập về nhà"

Cột Mục tiêu ghi tên ngắn: lập tập shingle; chọn k và băm; tính chữ ký, chọn n; chứng minh Pr = SIM; vết quét hàng; so chi phí.

### lec05-s06-08 "Tài liệu tham khảo"

Gỡ dòng "Bài 06" (đã chuyển về lec05-s06-01). Danh sách thư viện ở đây là tham khảo, không nêu lại vai trò ứng dụng, nên không trái quy tắc "ứng dụng nêu một lần ở mạch 1".

---

## Đối chiếu trình tự NT-DSFA-14

1. **Bài toán (lec05-s06-01):** đã có Câu hỏi → Lời giải đủ hai vế. Bước "bài toán" chưa khép, vì giới hạn còn lại (vẫn so mọi cặp) không dẫn tới Bài 06. Số liệu của hình hiện một lần, chưa hiện dần.
2. **Ý tưởng và cải tiến (lec05-s06-02) đứng trước tính chất (lec05-s06-03):** ngược thứ tự "tính chất → ý tưởng". Với mạch tổng kết thì chấp nhận được, nếu hai trang chia việc rõ: sơ đồ giữ giới hạn và giả thiết, bảng giữ bảo đảm và ví dụ. Hiện bảo đảm xanh vẫn lặp ở cả hai trang, còn giả thiết chưa được tách riêng.
3. **Cải tiến lặp lại từ ý tưởng:** vòng "giới hạn đỏ → bước sau → đổi lại giả thiết" nay đã đúng nhịp nhờ đảo lớp. Còn thiếu ký hiệu riêng cho "giả thiết".
4. **Mã giả và chạy tay:** mạch tổng kết không cần mã giả mới. Tên hàm con (MINHASH, CẬP-NHẬT-HÀNG, CHUẨN-HÓA-KHOẢNG-TRẮNG) đã có trên sơ đồ, tốt. Nhưng các bước then chốt (khởi tạo +∞, chỉ cột có ô 1, chọn nhóm theo f(r)) không xuất hiện ở trang nào, nên sinh viên không kể lại được cách chạy từ mạch 6.
5. **Đánh giá (lec05-s06-04):**
   - chỉ hàng 1 có "cách giữ" bất biến;
   - TẠO-TẬP-MÃ thiếu trường hợp xấu nhất;
   - thiếu chi phí so một cặp, dù đó chính là con số 1,48 ngày của lec05-s06-01;
   - không có mốc tốt nhất / xấu nhất cho TÍNH-CHỮ-KÝ (có thể ghi "đúng bằng, mọi thứ tự").
6. **Cài đặt (tập rỗng, lec05-s06-05) đứng sau đánh giá:** lệch trình tự. Chấp nhận được vì trang được đóng khung là bài tập cuối mạch, nhưng tiêu đề nên ghi "Bài tập".
7. **Thuật toán phụ** (ƯỚC-LƯỢNG-JACCARD, ƯỚC-LƯỢNG-BỎ-VÔ-CỰC): đã có mặt ở lec05-s06-05, nhưng chưa có dòng ở hai bảng lec05-s06-03 và lec05-s06-04, nên chưa đi đủ vòng rút gọn (ý tưởng, bảo đảm, độ phức tạp). CHUẨN-HÓA-KHOẢNG-TRẮNG chỉ có tên.
8. **Cải tiến "chia theo f(r)"** chỉ có kết luận "không chệch". Thiếu ý tưởng một dòng và cái giá phải trả (mất cận sai số).
9. **Ứng dụng và mã:** không lệch. Không nêu lại ứng dụng, không có đoạn mã trên trang.

## Trần trang NT-DSFA-16

Mạch 1–5 có 11 + 11 + 11 + 14 + 16 = 63 trang. Cộng 9 trang của mạch 6 là **72 trang, đúng trần**. Mọi đề xuất ở trên **không thêm trang**:
- dùng lượt bấm có sẵn;
- thêm cột ở lec05-s06-03;
- dùng phần trống ở lec05-s06-03, lec05-s06-04, lec05-s06-05;
- chuyển dòng "Bài 06" từ lec05-s06-08 sang lec05-s06-01.

Sơ đồ lec05-s06-02 được làm nhẹ bằng cách gỡ số ví dụ, không cần tách trang. Nếu tác giả vẫn muốn tách sơ đồ thành hai trang (bài toán 1, bài toán 2), phải gộp lec05-s06-07 với lec05-s06-08: bảng bài tập ở trên, tài liệu tham khảo rút còn ba dòng ở dưới.

## Thứ tự ưu tiên sửa

1. **lec05-s06-01:** mũi tên "vẫn 1,48 ngày → Bài 06", lời giải có "nhưng", hình hiện cùng nhịp.
2. **lec05-s06-03 và lec05-s06-02:** viết lại "Vì sao" của THEO-NHÓM (trọng số theo cỡ hợp; bốc đều theo f(r); mất cận). Tách màu tím cho giả thiết. Gỡ số ví dụ sang cột "Ví dụ".
3. **lec05-s06-02:** một dòng bước chạy cho TÍNH-CHỮ-KÝ và THEO-NHÓM (+∞, cột có ô 1, nhóm theo f(r)). Tách đường dữ liệu khỏi nhãn đỏ.
4. **lec05-s06-04:** chú thích hạng tử chi phí, ký hiệu đủ, cách giữ bất biến, hàng ước lượng và biểu đồ chi phí kho.
5. **lec05-s06-05:** dải hình "Giá sốc / Mua ngay", sửa nhãn hàng 1 và hàng 4, viết quy tắc BỎ-VÔ-CỰC thành câu.
6. **lec05-s06-06, lec05-s06-07, lec05-s06-08:** ghi kết quả đã dùng, tên mục tiêu, gỡ dòng Bài 06.

## Chấm điểm

Bản này tiến bộ rõ ở phần dẫn dắt: lớp ở lec05-s06-02 đúng thứ tự, lời giải ở lec05-s06-01 đủ hai vế, bảng lec05-s06-05 tách hai ước lượng. Nhưng mục Kể lại như sinh viên vẫn còn các chỗ "không rút ra được từ trang chiếu":
- mối nối 1,48 ngày → Bài 06;
- vì sao chia nhóm theo f(r) thì không chệch, và việc mất cận;
- bước khởi tạo +∞ và "chỉ cột có ô 1" của TÍNH-CHỮ-KÝ;
- các hạng tử chi phí;
- thừa số 1/2;
- "1/6 so với 1/5".

Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa đủ điều kiện để từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

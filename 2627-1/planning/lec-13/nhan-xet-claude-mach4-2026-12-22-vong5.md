# Nhận xét của Claude CLI (thay Codex): mạch 4 "Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b`; 12 trang (lec13-s04-00, lec13-s04-01, lec13-s04-02, lec13-s04-03, lec13-s04-04, lec13-s04-05, lec13-s04-06, lec13-s04-07, lec13-s04-08, lec13-s04-09, lec13-s04-10, lec13-s04-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-22-vong4.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Phần giảng đang đúng trần 72 trang (NT-DSFA-15): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Cải tiến và thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1. Không `fragment` ngoài ví dụ chạy tay ngay sau listing.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec13-s04-00, lec13-s04-01, lec13-s04-02, lec13-s04-03, lec13-s04-04, lec13-s04-05, lec13-s04-06, lec13-s04-07, lec13-s04-08, lec13-s04-09, lec13-s04-10, lec13-s04-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Mạch 4 (kết nối theo khối), bản sau chỉnh sửa: nhận xét

Tôi đã đọc 12 ảnh trong `trang/`, tệp `mach.md`, `nhan-xet-truoc.md` và các mạch 1, 5, 6, 7 trong `cac-mach-khac.md`. Tôi không có ảnh của bản trước. Vì vậy, khi nói trang nào "đã sửa" hay "chưa sửa", tôi so ảnh hiện tại với mô tả bản trước trong `nhan-xet-truoc.md`.

**Kiểm số.** Tôi tính lại mọi số trên trang và không thấy số nào sai:
- 35 = 8 + 8 + 4 + 6 + 6 + 3.
- Bộ đếm ở s04-05 đi 3·2 → 10·4.
- Các dòng 40 100 / 200 / 4 810 và 40 400 / 800 / 7 240.
- ⌈100/18⌉ = 6 cho 2 500 / 12 / 298; ⌈400/18⌉ = 23 cho 2 700 / 46 / 454.
- 500 / 2 / 58.

Chỉ có một chỗ ghi chưa chính xác: "100 —÷18→ 6" trên lec13-s04-03, vì 100 : 18 ≈ 5,6. Viết đúng phải là ⌈100/18⌉ = 6.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 1, vòng lặp lồng quét lại toàn bộ `s` cho **mỗi bản ghi** của `r`. Với M = 3 và sinh viên làm bảng ngoài, như vậy là 5 000 lượt quét, 220 410 ms (lec13-s04-01). Phần này vẫn xét mọi cặp, nên vẫn đúng với mọi θ. Khác ở chỗ `r` được nạp theo **nhóm M − 2 khối**, và một lượt quét `s` phục vụ cả nhóm. Số lượt quét vì thế giảm 5 000 → 100 → 6.

Mạch đi theo thứ tự: tính chất → phân rã thành lưới ô → ý tưởng → mã giả → chạy tay → cài đặt → tính đúng → chi phí → chọn quan hệ ngoài → bài tập.

**Không rút ra được từ trang chiếu (lec13-s04-01):**
- Bảng hai cột không có tiêu đề cột. Sinh viên phải tự đoán cột trái là "tính chất", cột phải là "hệ quả cho thuật toán".
- Ô "khối s ghép cả nhóm r đã nạp" dùng chữ "nhóm" trước khi chữ này được định nghĩa ở s04-02 và s04-03.

### 2. Các phương pháp

**a) Vòng lặp lồng (nhắc lại, hàng trên hình lec13-s04-03)**
- **Ý tưởng:** mỗi bản ghi của `r` quét trọn `s`.
- **Kể lại được:** bộ nhớ có ba ô (khối `r`, ô ra, đệm `s`); lấy một bản ghi (ô tô đậm), đọc lần lượt 400 khối `s` vào đệm, xong thì sang bản ghi kế tiếp.

**b) Kết nối theo khối (lec13-s04-03 → s04-08)**
- **Ý tưởng:** dùng cùng M ô bộ nhớ, nhưng thứ gây ra một lượt quét `s` là một nhóm M − 2 khối chứ không phải một bản ghi.
- **Các bước:**
  1. Chia `r` thành các nhóm, mỗi nhóm tối đa M − 2 khối liền nhau.
  2. Với mỗi nhóm: nạp nhóm vào bộ nhớ, định vị về khối đầu của `s`.
  3. Đọc lần lượt từng khối `s` vào đệm, so mọi bản ghi trong nhóm với mọi bản ghi trong khối. Cặp nào thỏa θ thì đưa vào ô ra; ô ra đầy thì chuyển đi.
  4. Hết `s` thì sang nhóm sau.
- **Hình chạy tay s04-05 kể được trọn vẹn:**
  - mỗi nhóm có một mũi tên "quét s";
  - dải bộ nhớ ở dưới cho thấy đúng 2 ô nhóm, 1 ô đệm, 1 ô ra;
  - nhãn "+1 · +0" cho thấy đọc khối kế tiếp của `s` không tốn lần định vị.
- **Vì sao đúng:**
  - Lưới s04-02 chia 35 cặp vào 6 ô, mỗi cặp nằm trong đúng một ô, và thuật toán đi qua mỗi ô một lần.
  - Phi ví dụ ở s04-07 cho thấy bỏ sót ô thì mất d8N, d13N.
- **Khác vòng lặp lồng:** đơn vị gây ra một lượt quét đổi từ *bản ghi* sang *nhóm khối*.

**Không rút ra được từ trang chiếu:**
- **lec13-s04-03, hai phép chia:**
  - "÷50" là số bản ghi mỗi khối. Sinh viên chỉ biết được nếu tự đếm 10 × 5 ô trong hình.
  - "÷18" là M − 2 khi M = 20; trang không ghi. Phép này phải lấy trần mới ra 6.
  - Hình chỉ vẽ M = 3, tức "nhóm: 1 khối". Đúng cái nhóm *nhiều* khối mà tiêu đề trang hứa ("nhóm M − 2 khối") thì không có hình.
- **lec13-s04-02, "nhóm: 2 khối":** trang không cho biết vì sao là 2 (M = 4 chỉ xuất hiện ở s04-05). Sang trang sau lại là "nhóm: 1 khối". Sinh viên thấy cỡ nhóm đổi 2 → 1 → 2 mà không có lý do.
- **lec13-s04-07, phi ví dụ:**
  - Câu mới "đọc s một lượt, chia cho hai nhóm" đã giúp hiểu được: `s` được chia cho hai nhóm.
  - Nhưng sinh viên vẫn không biết *vì sao* C₁ thuộc nhóm 1 còn C₂, C₃ thuộc nhóm 2, nhóm 2 được nạp vào bộ nhớ lúc nào, và lỗi này ứng với dòng nào của mã giả.
  - Sinh viên cũng dễ thắc mắc vì sao "đọc s một lượt" ở đây sai, trong khi trường hợp biên ở s04-04 ("một nhóm, quét s một lần") lại đúng.
- **"Mọi θ" (s04-00, s04-01):** mọi lượt chạy trong mạch đều dùng so bằng. Sinh viên chưa thấy thuật toán chạy với θ khác, trong khi câu hỏi ở lec13-s06-05 lại dùng r.A < s.B.

**c) Chọn quan hệ ngoài (lec13-s04-09, s04-10)**
- **Ý tưởng:** số hạng chính ℓ·b_s bằng nhau khi đổi vai (100·400 = 400·100). Phần quyết định là b_r và 2ℓ, nên bảng nhỏ hơn nên làm ngoài.
- **Các bước:** tính chi phí cho cả hai cách gán vai, rồi chọn cách rẻ hơn.

**Không rút ra được từ trang chiếu (lec13-s04-10):**
- **Vì sao kết luận đảo chiều.** Trang s04-09 cho biết với vòng lặp lồng thì *đăng ký học* làm ngoài nhanh hơn (141 640 < 220 410 ms). Trang s04-10 lại kết luận *sinh viên*, nhưng không có câu nào giải thích vì sao. Lý do: số hạng chính của vòng lặp lồng là n_r·b_s, tính theo *bản ghi*, nên không đối xứng (5 000·400 ≠ 10 000·100). Số hạng chính của kết nối theo khối tính theo *khối* nên đối xứng.
- **Vì sao Hệ quả cần điều kiện "M − 2 chia hết b_r".** Hai dòng M = 20 không thỏa điều kiện này mà sinh viên vẫn thắng. Trang không có phản ví dụ, nên sinh viên sẽ nghĩ điều kiện là thừa.
- **"Chọn" là một bước của thuật toán.** Không có câu hay mã giả nào nói hệ thống tính cả hai vai rồi gọi KẾT-NỐI-THEO-KHỐI với vai rẻ hơn.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời (chỉ từ mặt trang) |
|---|---|
| $r\bowtie_\theta s=\bigcup_j\bigcup_k B_j\bowtie_\theta C_k$ (s04-02) | Kết quả là hợp của các ô; mỗi ô ghép một nhóm B_j của `r` với một khối C_k của `s`. Nhóm rời nhau phủ `r`, khối rời nhau phủ `s`, nên mỗi cặp nằm trong đúng một ô (số trong vòng tròn cộng lại được 35, chấm đậm được 5). **Không rút ra được:** vì sao được xét riêng từng ô. Lý do là "θ chỉ xét hai bản ghi", nằm ở s04-01, không được dẫn lại; lời giải thích còn mang nhãn "Trực quan" chứ không phải "Chứng minh". |
| $\ell=\lceil b_r/(M-2)\rceil$ (s04-03) | ℓ là số nhóm, cũng là số lượt quét `s` (cùng màu mòng két với "quét s: 100 lần"). M − 2 là phần bộ nhớ còn lại sau ô ra và ô đệm, đúng như ngoặc (M − 2) + 1 + 1 = M. Lấy trần vì nhóm cuối có thể thiếu (s04-06). **Không rút ra được:** b_r = 100 của bảng sinh viên chỉ suy ngược được từ "M = 3: ℓ = 100"; ÷50 và ÷18 là gì. |
| $2\cdot3+4=10$; $2\cdot2=4$ (s04-05) | 2 nhóm × 3 khối `s`, cộng 4 khối `r`; mỗi nhóm 2 lần định vị (nạp nhóm, về C₁). **Kể lại được.** Số 2 chính là ℓ nhưng không tô màu ℓ. |
| Truyền $\ell b_s+b_r$; định vị $2\ell$ (s04-08) | (1) ℓ lượt quét, mỗi lượt b_s khối; (2) mỗi khối `r` đọc một lần. Định vị: ℓ lần nạp nhóm, ℓ lần về đầu `s`. **Không rút ra được:** cột ms. Muốn tính phải nhớ t_T = 0,1 ms và t_S = 4 ms từ lec13-s01-02. |
| Bất biến (s04-07) | Sau nhóm j, đã xuất đủ kết quả của các nhóm 1..j. Khởi tạo là rỗng; kết thúc khi các nhóm phủ hết `r`. Có thêm nhãn "bất biến vỡ" trên lưới phi ví dụ. **Vướng:** "hàng j" trỏ tới lưới nào? Lưới trên trang này là lưới *sai*, còn lưới đúng ở s04-05 thì ghi "nhóm 1", không ghi B₁. Dòng duy trì cần Mệnh đề nhưng không dẫn tới Mệnh đề. |
| Hệ quả và chứng minh (s04-10) | Vế trái là chi phí khi `r` làm ngoài, vế phải khi `s` làm ngoài; bất đẳng thức thứ hai so số lần định vị. **Không rút ra được:** điều kiện chia hết dùng ở đâu (để vế trái không cần lấy trần); mỗi lý do ở dòng "⌈x⌉ ≥ x, b_r ≤ b_s" dùng cho số hạng nào. |

**Kết luận phần kể lại:** gần đủ, nhưng vẫn còn đúng những chỗ hở của vòng trước:
- cỡ nhóm và hai phép chia (s04-02, s04-03);
- cơ chế của phi ví dụ (s04-07);
- điều kiện chia hết và việc kết luận đảo chiều (s04-10).

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất trước | Hiện trạng | Đánh giá |
|---|---|---|---|
| s04-07 (ưu tiên 1) | Sửa câu phi ví dụ; thêm dải thời gian; nối với bất biến; sửa dòng duy trì | **Làm một phần** | Câu dẫn đã đổi thành "Phi ví dụ: đọc s một lượt, chia cho hai nhóm." Ô (B₁, C₂) có thêm nhãn "bất biến vỡ". Cả hai đúng hướng. Còn thiếu: chưa nói "chỉ đúng khi có một nhóm"; chưa có dải thời gian; chưa gắn với một dòng mã giả. Nhãn "bất biến vỡ" chen vào cùng dải tiêu đề với "bỏ sót", nên ô này giờ mang bốn nhãn. Bất biến nói về *thời điểm* "sau nhóm 1", không nói về một ô. Chú thích hình trong `mach.md` vẫn ghi "quét s một lần cho cả hai nhóm", chưa khớp với câu mới. |
| s04-09/10 (ưu tiên 2) | Đóng khung thành cải tiến, có ý tưởng và mã giả; phản ví dụ cho điều kiện chia hết | **Chưa làm** | Tiêu đề vẫn là "Ví dụ". |
| s04-03 (ưu tiên 3) | Chú thích ÷50 và ⌈÷18⌉; ghi b_r = 100; thêm hàng hình M = 20 | **Chưa làm** | |
| s04-08 (ưu tiên 4) | Bộ nhớ; ba trường hợp; số phép so θ; công thức ms | **Chưa làm** | |
| s04-02 (ưu tiên 5) | Nhãn "M = 4"; đổi "Trực quan" thành "Chứng minh" | **Chưa làm** | |
| s04-06 (ưu tiên 6) | Điểm cài đặt thật; bỏ hoặc viết lại gạch MySQL | **Chưa làm** | |
| s04-11 (ưu tiên 7) | Câu (c) với θ là < | **Chưa làm** | |
| s04-01, s04-04, s04-05 (ưu tiên 8) | Tiêu đề cột hoặc gộp trang; bỏ tham số j; tô màu ℓ | **Chưa làm** | |

**Tóm lại:** vòng này chỉ sửa câu chữ và một nhãn trên s04-07. Bảy nhóm đề xuất còn lại vẫn để nguyên. Vì vậy các nhận định dưới đây phần lớn nhắc lại vòng trước; tôi chỉ thêm vài điểm mới (đánh dấu **[mới]**).

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | lec13-s01-09, s01-11; nhắc lại ở s04-01 | Đúng quy tắc: bài toán, ví dụ (r, s 7 × 5) và ứng dụng đều nêu ở mạch 1. **Lệch:** câu vấn đề "M = 3: quét s 5 000 lần" lặp nguyên văn ở dòng đầu s04-03. |
| Tính chất, có chứng minh | s04-01, s04-02 | **Lệch:** lời giải thích của Mệnh đề mang nhãn "Trực quan", không dẫn lại tính chất θ. |
| Ý tưởng | s04-03 | Đạt về vị trí. **Thiếu** hình nhóm nhiều khối. |
| Mã giả có hàm con tên riêng | s04-04 | Đạt: NẠP-NHÓM và GHÉP-KHỐI đều được gọi lại. Tham số j của NẠP-NHÓM không được dùng ("khối kế tiếp"). |
| Chạy tay ngay sau mã giả, hiện dần | s04-05 | **Đạt tốt.** Đây là trang duy nhất có lượt bấm, đúng quy tắc không `fragment`. |
| Cài đặt | s04-06 | **Lệch:** gạch 2 là chi phí (2ℓ, đã có ở s04-08); gạch 3 là ứng dụng (MySQL), trái quy tắc "ứng dụng nêu một lần ở mạch 1", và mốc "trước 8.0.20" không được giải thích. Thiếu điểm cài đặt thật. |
| Đánh giá: bất biến và cách giữ | s04-07 | Có, kèm phi ví dụ. Dòng duy trì chưa dẫn tới Mệnh đề; nhãn "bất biến vỡ" gắn vào ô chứ không vào thời điểm. |
| Đánh giá: thời gian, bộ nhớ, ba trường hợp | s04-08 | Có thời gian và trường hợp tốt nhất. **Thiếu:** bộ nhớ (chỉ ngầm ở ngoặc s04-03), xấu nhất, trung bình, số phép so θ. |
| Cải tiến, vòng rút gọn | s04-09, s04-10 | **Lệch:** tiêu đề "Ví dụ"; không có câu ý tưởng; **không có mã giả**. Phần độ phức tạp (bảng và Hệ quả) thì có. |
| Bài tập cuối mạch | s04-11 | Đúng vị trí. **Vấn đề:** đáp án (a) và (b) đã có sẵn ở hàng "tốt nhất" trên s04-08 (500 lần truyền, M ≥ b_r + 2). |

---

## Góp ý theo trang

**Ngân sách trang:** không đề xuất nào thêm trang. Các trang s04-01, s04-06, s04-09, s04-11 đều còn nửa trang trống.

### lec13-s04-01
- Thêm tiêu đề cột **"Tính chất của bài toán | Hệ quả cho thuật toán"**.
- Viết lại ô dưới thành: "một khối `s` đã đọc ghép được với *mọi* bản ghi `r` đang ở bộ nhớ". Câu này không cần dùng chữ "nhóm".

### lec13-s04-02
- Đổi nhãn cạnh B₁ thành **"M = 4: nhóm M − 2 = 2 khối"**.
- Đổi "Trực quan." thành **"Chứng minh."** và mở đầu bằng: "θ chỉ xét hai bản ghi (s04-01), nên ô (j, k) chỉ cần B_j và C_k; …".

### lec13-s04-03
- Bỏ dòng "Vòng lặp lồng, M = 3: quét s 5 000 lần" (đã có ở s04-01) để lấy chỗ.
- Ghi chú thích dưới hai mũi tên của chuỗi:
  - "÷50 bản ghi/khối: bản ghi → khối";
  - "⌈÷18⌉, M − 2 = 18: khối → nhóm".
- Tô mũi tên thứ nhất cùng màu hàng "theo khối M = 3" của hình, mũi tên thứ hai cùng màu hàng mới (dưới đây).
- **Hình:** thêm hàng thứ ba thu nhỏ **"theo khối, M = 20"**:
  - một dải 18 ô khối hẹp viền đậm, nhãn "nhóm: 18 khối";
  - tiếp theo là ô ra và ô đệm `s`;
  - nhãn mòng két "quét s: 6 lần".
- Thêm nhãn "sinh viên: b_r = 100 khối" ở cạnh trái.
- Với hàng mới này, sinh viên *thấy* được cả hai bước lợi: từ bản ghi sang khối, rồi từ khối sang nhóm.

### lec13-s04-04
- Đổi thành NẠP-NHÓM(r): hàm đọc "khối kế tiếp" nên không dùng j.
- Nếu muốn giữ j thì đổi dòng trong thân hàm thành "định vị tới khối (j − 1)(M − 2) + 1".

### lec13-s04-05 (đã tốt)
- **[mới]** Ghi thêm "B₁", "B₂" cạnh "nhóm 1", "nhóm 2", để dòng "hàng j" của bất biến ở s04-07 trỏ đúng vào lưới này.
- Ở lượt bấm cuối (được phép, vì nằm trong ví dụ chạy tay): "= ℓ·b_s + b_r; 2ℓ", tô số 2 màu ℓ.

### lec13-s04-06
Viết lại thành các điểm cài đặt thật:
1. Nhóm cuối có thể dưới M − 2 khối (giữ nguyên).
2. "Mỗi nhóm phải định vị về C₁; quét tiếp từ chỗ nhóm trước dừng là sai (phi ví dụ s04-07)." Bỏ "2ℓ", vì đó là chi phí và đã có ở s04-08.
3. "Nhóm `r` và `s` lưu liền nhau: nạp nhóm 1 lần định vị, quét `s` 1 lần định vị (nhãn +0 ở s04-05)."
4. Khối ra đầy thì chuyển cho phép toán kế, không tính vào chi phí (giữ nguyên).
5. Tùy chọn: quét `s` xuôi rồi ngược xen kẽ, vì khối cuối còn trong đệm. Cách này bớt ℓ − 1 lần truyền (M = 3: 40 100 → 40 001).

Về gạch MySQL: bỏ hẳn, hoặc viết dạng tham số: "cỡ nhóm = vùng đệm kết nối (vd. `join_buffer_size`)", và bỏ "trước 8.0.20".

### lec13-s04-07 (ưu tiên 1)
Khuyến nghị đổi phi ví dụ sang lỗi **"bỏ dòng *định vị tới khối đầu của s*"**. Hình giữ nguyên ngôn ngữ hiện có:
- Hàng B₁: ba ô "đã xét" (a3A, b1G | d8N, d13N | —).
- Hàng B₂: ba ô gạch chéo "bỏ sót: s đã hết"; m5B khoanh viền, nhãn "mất".
- Bên phải mỗi hàng ghi trạng thái bất biến: "sau B₁: đủ ✓", "sau B₂: thiếu m5B ⇒ bất biến vỡ".
- Câu dẫn: "Phi ví dụ: bỏ dòng định vị về C₁ ⇒ `s` chỉ được đọc một lượt (chỉ đúng khi có một nhóm, s04-04)."

Lý do nên đổi:
- Lỗi gắn với đúng một dòng mã giả và với gạch 2 mới của s04-06.
- Không cần giải thích nhóm 2 được nạp lúc nào.
- Nhãn bất biến gắn vào *thời điểm sau nhóm j*, không phải vào ô, đúng nghĩa của bất biến.
- Ô (B₁, C₂) hiện mang bốn nhãn; cách mới bớt chật.

Nếu giữ hình hiện tại thì cần:
- thêm dải thời gian trên lưới: "nạp B₁ · đọc C₁ | nạp B₂ · đọc C₂ | đọc C₃";
- chuyển nhãn "bất biến vỡ" ra cuối hàng B₁: "sau B₁: thiếu B₁ ⋈ C₂".

Ở cả hai cách, sửa dòng duy trì thành: "mọi k: các ô (B_j, C₁..C_{b_s}) hợp thành B_j ⋈θ s (Mệnh đề, s04-02)".

### lec13-s04-08
Thay câu "Trực quan" (đang lặp tiêu đề s04-03) bằng hai dòng:
- "**Bộ nhớ:** (M − 2) nhóm + 1 đệm + 1 ra. **Tốt nhất:** b_r ≤ M − 2. **Xấu nhất:** M = 3. **Trung bình:** bằng xấu nhất với cùng M, vì I/O không phụ thuộc giá trị khóa. **Phép so θ:** vẫn n_r·n_s = 5·10⁷; chỉ I/O giảm."
- "ms = 0,1·truyền + 4·định vị (lec13-s01-02)."

### lec13-s04-09 → s04-10: cải tiến vòng rút gọn
**lec13-s04-09:**
- Đổi tiêu đề thành **"Cải tiến: chọn quan hệ ngoài, câu hỏi"**.
- Ở nửa dưới đang trống, thêm câu ý tưởng: "ℓ phụ thuộc bảng ngoài: tính chi phí hai vai, chạy vai rẻ hơn".
- Thêm mã giả 4 dòng. Mã giả này không lộ đáp án:

  ```
  CHỌN-NGOÀI(r, s, θ, M)
    nếu CHI-PHÍ(r, s, M) ≤ CHI-PHÍ(s, r, M):
      KẾT-NỐI-THEO-KHỐI(r, s, θ, M)
    ngược lại: KẾT-NỐI-THEO-KHỐI(s, r, θ đảo vai, M)
  ```

**lec13-s04-10:**
- **[mới]** Thêm một dòng giải thích vì sao kết luận đảo chiều: "Vòng lặp lồng: n_r·b_s tính theo *bản ghi*, 5 000·400 > 10 000·100 nên đăng ký học thắng. Theo khối: ℓ·b_s tính theo *khối*, đối xứng, nên b_r và 2ℓ quyết định." Dòng này khép lại cái bẫy mà câu hỏi ở s04-09 đã giăng.
- Thêm phản ví dụ, dùng lại số của s04-05: "s ngoài (3 khối, nhỏ hơn): ⌈3/2⌉·4 + 3 = 11 > 10, vì 2 không chia hết 3." Có thể dẫn tiếp tới lec13-s07-07 (M = 8: 201 800 > 201 500).
- Ghi lý do ngay dưới từng số hạng của chứng minh: "chia hết ⇒ không cần trần", "⌈x⌉ ≥ x", "b_r ≤ b_s".
- Ghi rõ: hai dòng M = 20 nằm ngoài điều kiện của Hệ quả (Hệ quả chỉ là điều kiện đủ).
- **[mới]** Trang này đang dày (bảng, lời giải, đẳng thức, Hệ quả, hai bất đẳng thức). Có thể chuyển dòng "ℓ b_s: 100·400 = …" lên nửa dưới s04-09 làm gợi ý, hoặc thu bảng còn 2 dòng M = 3 và gộp hai dòng M = 20 vào một câu.

### lec13-s04-11
Giữ 13.4 nhưng thêm câu (c), vì (a) và (b) đã có đáp án ở s04-08:
- **Đề:** "Chạy KẾT-NỐI-THEO-KHỐI trên r, s của s04-02 với θ: r.A < s.A; ghi số cặp khớp vào từng ô."
- **Đáp án:** hàng B₁ là 1 | 4 | 4; hàng B₂ là 0 | 0 | 1; tổng 10.

Câu này là lượt chạy duy nhất với θ khác so bằng, nên kiểm chứng được câu "mọi θ". Nó cũng chuẩn bị cho câu r.A < s.B ở lec13-s06-05.

---

## Thứ tự ưu tiên sửa

1. **lec13-s04-07:** phi ví dụ gắn với một dòng mã giả; nhãn bất biến theo thời điểm; dòng duy trì dẫn tới Mệnh đề.
2. **lec13-s04-09/10:** khung cải tiến (ý tưởng, mã giả); dòng giải thích kết luận đảo chiều; phản ví dụ 11 > 10.
3. **lec13-s04-03:** chú thích ÷50, ⌈÷18⌉, b_r = 100; hàng hình M = 20.
4. **lec13-s04-08:** bộ nhớ, ba trường hợp, số phép so θ, công thức ms.
5. **lec13-s04-02:** nhãn "M = 4"; đổi sang "Chứng minh" và dẫn lại tính chất θ.
6. **lec13-s04-06:** điểm cài đặt thật; xử lý gạch MySQL.
7. **lec13-s04-11:** câu (c) với θ là <.
8. **lec13-s04-01, s04-04, s04-05:** tiêu đề cột, tham số j, nhãn B_j và màu ℓ.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

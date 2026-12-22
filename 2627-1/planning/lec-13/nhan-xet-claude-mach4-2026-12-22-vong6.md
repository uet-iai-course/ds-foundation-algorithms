# Nhận xét của Claude CLI (thay Codex): mạch 4 "Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b` cộng thay đổi chưa commit; 12 trang (lec13-s04-00, lec13-s04-01, lec13-s04-02, lec13-s04-03, lec13-s04-04, lec13-s04-05, lec13-s04-06, lec13-s04-07, lec13-s04-08, lec13-s04-09, lec13-s04-10, lec13-s04-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-22-vong5.md`.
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
Đã đọc đủ 12 ảnh, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Báo cáo ở dưới.

# Nhận xét mạch 4 (kết nối theo khối) sau chỉnh sửa

**Cách so sánh.** Tôi không có ảnh bản trước, nên so ảnh hiện tại với mô tả bản trước trong `nhan-xet-truoc.md`.

**Vòng này chỉ sửa một chỗ.** Trang lec13-s04-08 thêm dòng $T=0{,}1\,b+4\,S:\ 40\,100\cdot0{,}1+200\cdot4=4\,810$. Mười một trang còn lại khớp nguyên văn với mô tả bản trước. Trang s04-07 vẫn giữ bản đã sửa ở vòng trước.

**Kiểm số.** Tôi tính lại mọi số trên trang và không thấy số nào sai:
- 35 = 8 + 8 + 4 + 6 + 6 + 3; bộ đếm ở s04-05 đi từ 3·2 đến 10·4.
- 2 000 100 / 5 100 / 220 410; 40 100 / 200 / 4 810; 40 400 / 800 / 7 240.
- ⌈100/18⌉ = 6 cho 2 500 / 12 / 298; ⌈400/18⌉ = 23 cho 2 700 / 46 / 454; 500 / 2 / 58.
- Hai bất đẳng thức trong phần chứng minh ở s04-10 đúng.

Vẫn còn một chỗ ghi chưa chính xác: "100 →÷18→ 6" ở s04-03, vì 100 : 18 ≈ 5,6. Viết đúng là ⌈100/18⌉ = 6.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

- **Vấn đề:** ở mạch 1, vòng lặp lồng cho mỗi bản ghi sinh viên quét lại toàn bộ bảng đăng ký học. Với M = 3, bảng đăng ký học bị quét 5 000 lần, mất 220 410 ms (s04-01).
- **Cách giải quyết:** phần này vẫn xét mọi cặp, nên đúng với mọi θ. Nhưng thứ gây ra một lượt quét `s` không còn là một bản ghi, mà là một nhóm M − 2 khối của `r`. Số lượt quét vì thế còn 100 (M = 3), hay 6 (M = 20).
- **Đường đi của mạch:** hai tính chất → phân rã thành lưới ô → ý tưởng → mã giả → chạy tay → cài đặt → tính đúng → chi phí → chọn quan hệ ngoài → bài tập.

**Không rút ra được từ trang chiếu (lec13-s04-01):**
- Bảng hai cột không có tiêu đề. Sinh viên phải tự đoán cột trái là "tính chất", cột phải là "hệ quả cho thuật toán".
- Ô "khối s ghép cả nhóm r đã nạp" dùng chữ "nhóm" trước khi chữ này được định nghĩa ở s04-03.

### 2. Các phương pháp

**a) Vòng lặp lồng (nhắc lại ở hàng trên của hình s04-03)**
- **Ý tưởng:** mỗi bản ghi của `r` quét trọn `s`.
- **Kể lại được:** bộ nhớ có ba ô (khối `r`, ô ra, đệm `s`). Lấy một bản ghi (ô tô đậm), đọc lần lượt 400 khối `s` vào đệm. Xong thì sang bản ghi kế tiếp, tổng cộng 5 000 lượt quét.

**b) Kết nối theo khối (s04-03 đến s04-08)**
- **Ý tưởng:** dùng cùng M ô bộ nhớ. Dành M − 2 ô cho một nhóm khối của `r`; mỗi khối `s` đọc vào được ghép với cả nhóm.
- **Các bước:**
  1. Nạp nhóm kế tiếp, gồm tối đa M − 2 khối liền nhau của `r`.
  2. Định vị về khối đầu của `s`.
  3. Đọc lần lượt từng khối `s` vào đệm. So mọi bản ghi trong nhóm với mọi bản ghi trong khối; cặp nào thỏa θ thì đưa vào ô ra. Ô ra đầy thì chuyển đi.
  4. Hết `s` thì sang nhóm sau.
- **Hình chạy tay s04-05 kể được trọn:** mỗi nhóm có một mũi tên "quét s"; dải bộ nhớ cho thấy 2 ô nhóm, 1 ô đệm, 1 ô ra; nhãn "+1 · +0" cho thấy đọc khối `s` kế tiếp không tốn lần định vị.
- **Vì sao đúng:** lưới ở s04-02 chia 35 cặp vào 6 ô, mỗi cặp nằm trong đúng một ô. Thuật toán đi qua mỗi ô một lần. Phi ví dụ ở s04-07 cho thấy bỏ sót ô thì mất d8N, d13N.
- **Khác vòng lặp lồng:** thứ gây ra một lượt quét đổi từ *bản ghi* sang *nhóm khối*.

**Không rút ra được từ trang chiếu:**
- **lec13-s04-03:**
  - "÷50" là số bản ghi mỗi khối; trang không ghi.
  - "÷18" là M − 2 với M = 20, và phải lấy trần mới ra 6; trang cũng không ghi.
  - Hình chỉ vẽ M = 3, tức nhóm 1 khối. Đúng loại nhóm *nhiều khối* mà tiêu đề trang hứa thì không có hình.
  - b_r = 100 của bảng sinh viên chỉ suy ngược được từ "ℓ = 100".
- **lec13-s04-02:** nhãn "nhóm: 2 khối" không có lý do (M = 4 chỉ xuất hiện ở s04-05). Sang s04-03 lại là "nhóm: 1 khối", nên sinh viên thấy cỡ nhóm đổi 2 → 1 → 2.
- **lec13-s04-07:** câu "đọc s một lượt, chia cho hai nhóm" cho biết `s` bị chia, nhưng không cho biết:
  - vì sao C₁ thuộc B₁ còn C₂, C₃ thuộc B₂;
  - B₂ được nạp lúc nào;
  - lỗi này ứng với dòng nào của mã giả;
  - vì sao "quét s một lần" đúng ở trường hợp biên s04-04 mà ở đây lại sai.
- **lec13-s04-00, s04-01, "mọi θ":** mọi lượt chạy trong mạch đều dùng so bằng. Sinh viên chưa thấy thuật toán chạy với θ khác.

**c) Chọn quan hệ ngoài (s04-09, s04-10)**
- **Ý tưởng:** số hạng chính ℓ·b_s không đổi khi đổi vai (100·400 = 400·100). Phần quyết định là b_r và 2ℓ, nên bảng nhỏ hơn làm ngoài.

**Không rút ra được từ trang chiếu (lec13-s04-10):**
- **Vì sao kết luận đảo chiều.** Ngay trên s04-09, vòng lặp lồng cho đăng ký học làm ngoài nhanh hơn. Nhưng không có câu nào giải thích vì sao với kết nối theo khối thì sinh viên làm ngoài lại thắng.
- **Vì sao cần điều kiện "M − 2 chia hết b_r".** Hai dòng M = 20 không thỏa điều kiện mà sinh viên vẫn thắng, nên sinh viên sẽ nghĩ điều kiện là thừa.
- **Chọn là một bước của thuật toán.** Không có câu hay mã giả nào nói hệ thống tính chi phí cả hai vai rồi chạy vai rẻ hơn.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời (chỉ từ mặt trang) |
|---|---|
| $r\bowtie_\theta s=\bigcup_j\bigcup_k B_j\bowtie_\theta C_k$ (s04-02) | Kết quả là hợp của các ô, mỗi ô ghép một nhóm B_j với một khối C_k. Các ô rời nhau và phủ hết 35 cặp. **Không rút ra được** vì sao được xét riêng từng ô ("θ chỉ xét hai bản ghi" nằm ở s04-01, không được dẫn lại). Lời giải thích còn mang nhãn "Trực quan" chứ không phải "Chứng minh". |
| $\ell=\lceil b_r/(M-2)\rceil$, (M − 2) + 1 + 1 = M (s04-03) | ℓ là số nhóm, cũng là số lượt quét `s` (cùng màu mòng két). M − 2 là phần bộ nhớ còn lại sau ô ra và ô đệm. Lấy trần vì nhóm cuối có thể thiếu (s04-06). **Không rút ra được:** ÷50, ÷18, b_r = 100. |
| $2\cdot3+4=10$; $2\cdot2=4$ (s04-05) | 2 nhóm × 3 khối `s`, cộng 4 khối `r`; mỗi nhóm 2 lần định vị. **Kể lại được.** Chưa ghi rằng đây chính là ℓ·b_s + b_r và 2ℓ. |
| Truyền $\ell b_s+b_r$; định vị $2\ell$ (s04-08) | (1) ℓ lượt quét, mỗi lượt b_s khối; (2) mỗi khối `r` đọc một lần. Định vị: ℓ lần nạp nhóm, ℓ lần về đầu `s`. **Kể lại được.** |
| $T=0{,}1\,b+4\,S$ (s04-08, **mới**) | Mỗi lần truyền 0,1 ms, mỗi lần định vị 4 ms; giải thích được cột ms ở s04-08 và s04-10. **Kể lại được**, nhưng sinh viên phải tự hiểu b là cột "Truyền", S là cột "Định vị"; trang không ghi. |
| Bất biến (s04-07) | Sau nhóm j, đã xuất đủ kết quả của các nhóm 1..j. **Vướng:** dòng "hàng j" trỏ tới lưới nào? Lưới trên trang này là lưới *sai*. Dòng duy trì cũng không dẫn về Mệnh đề. |
| $\ell b_s$ bằng nhau; Hệ quả và chứng minh (s04-10) | Vế trái là chi phí khi `r` làm ngoài, vế phải khi `s` làm ngoài; bất đẳng thức thứ hai so số lần định vị. **Không rút ra được:** điều kiện chia hết dùng ở đâu (để vế trái không cần lấy trần); lý do "⌈x⌉ ≥ x" và "b_r ≤ b_s" dùng cho số hạng nào; "r làm ngoài" nghĩa là "không tốn hơn" hay "nhanh hơn". |

**Kết luận phần kể lại:** vòng này lấp được một chỗ hở (cột ms). Các chỗ hở chặn điểm 9 vẫn nguyên:
- s04-02 và s04-03: cỡ nhóm, hai phép chia;
- s04-07: phi ví dụ diễn ra thế nào;
- s04-10: vì sao kết luận đảo chiều, vì sao cần điều kiện chia hết.

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Trang (ưu tiên trước) | Đề xuất | Hiện trạng | Đánh giá |
|---|---|---|---|
| s04-07 (1) | Gắn phi ví dụ với một dòng mã giả; nhãn bất biến theo thời điểm; dòng duy trì dẫn về Mệnh đề | **Chưa làm** | Giữ nguyên bản vòng trước. Ô (B₁, C₂) vẫn mang bốn nhãn. |
| s04-09/10 (2) | Khung cải tiến (ý tưởng, mã giả); giải thích kết luận đảo chiều; phản ví dụ 11 > 10 | **Chưa làm** | Tiêu đề vẫn là "Ví dụ". |
| s04-03 (3) | Chú thích ÷50, ⌈÷18⌉, b_r = 100; hàng hình M = 20 | **Chưa làm** | |
| s04-08 (4) | Bộ nhớ; ba trường hợp; số phép so θ; công thức ms | **Làm 1/4** | Dòng T làm tốt: đúng số, cùng dạng với lec13-s02-11 ($T=0{,}1\,b+4\,S$), giải thích được cả cột ms ở s04-10. Còn hai thiếu sót nhỏ: chưa ghép b, S với tên cột; chưa dẫn nguồn t_T, t_S (lec13-s01-02). Bộ nhớ, xấu nhất, trung bình, phép so θ chưa có. Dòng "Trực quan" lặp tiêu đề s04-03 vẫn còn. |
| s04-02 (5) | Nhãn "M = 4"; đổi "Trực quan" thành "Chứng minh" | **Chưa làm** | |
| s04-06 (6) | Điểm cài đặt thật; bỏ gạch MySQL | **Chưa làm** | |
| s04-11 (7) | Câu (c) với θ là < | **Chưa làm** | |
| s04-01, s04-04, s04-05 (8) | Tiêu đề cột; bỏ tham số j; nhãn B_j và màu ℓ | **Chưa làm** | |

Vì vòng này gần như không đổi, tôi sắp lại đề xuất ở cuối báo cáo thành hai gói. Gói A chỉ sửa chữ, gói B vẽ lại hình. Riêng gói A đã gỡ được phần lớn chỗ hở ở mục Kể lại.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | lec13-s01-09, s01-11; nhắc lại ở s04-01 | Đúng quy tắc "ứng dụng nêu một lần ở mạch 1". **Lệch nhẹ:** câu "Vòng lặp lồng, M = 3: quét s 5 000 lần" lặp ở dòng đầu s04-03. |
| Tính chất (có chứng minh) | s04-01, s04-02 | **Lệch:** Mệnh đề chỉ có lời "Trực quan", không có chứng minh và không dẫn lại tính chất θ. Chứng minh chỉ cần một câu. |
| Ý tưởng | s04-03 | Đúng vị trí. **Thiếu** hình nhóm nhiều khối. |
| Mã giả có hàm con tên riêng | s04-04 | Đạt: NẠP-NHÓM và GHÉP-KHỐI đều được gọi lại. Tham số j của NẠP-NHÓM thừa. |
| Chạy tay ngay sau mã giả, hiện dần | s04-05 | **Đạt tốt.** Đây là trang duy nhất có lượt bấm, đúng quy tắc không `fragment`. |
| Cài đặt | s04-06 | **Lệch:** gạch 2 là chi phí (2ℓ, đã có ở s04-08). Gạch 3 là ứng dụng (MySQL), trái quy tắc "ứng dụng nêu một lần ở mạch 1". |
| Đánh giá: bất biến và cách giữ | s04-07 | Có, kèm phi ví dụ. Dòng duy trì chưa dẫn về Mệnh đề; phi ví dụ không gắn với dòng mã giả nào. |
| Đánh giá: thời gian, bộ nhớ, ba trường hợp | s04-08 | Có thời gian, có tốt nhất, nay có thêm ms. **Thiếu:** bộ nhớ, xấu nhất, trung bình, số phép so θ. |
| Cải tiến, vòng rút gọn | s04-09, s04-10 | **Lệch:** tiêu đề "Ví dụ"; không có câu ý tưởng; **không có mã giả**. Phần độ phức tạp (bảng và Hệ quả) thì có. |
| Bài tập cuối mạch | s04-11 | Đúng vị trí. Ráp đáp án hàng "tốt nhất" ở s04-08 với quy tắc chọn ngoài ở s04-10 là ra lời giải, nên chỉ là bài củng cố nhẹ. Chưa kiểm câu "mọi θ". |

---

## Góp ý theo trang

**Ngân sách trang:** không đề xuất nào thêm trang. Mọi sửa đổi nằm trong trang hiện có. Chỗ trống có sẵn: nửa dưới của s04-01, s04-06, s04-09, s04-11. Riêng s04-10 đang đầy, nên đề xuất ở đó kèm phần cắt bớt.

### lec13-s04-01
- Thêm tiêu đề cột **"Tính chất của bài toán | Hệ quả cho thuật toán"**.
- Viết lại ô dưới thành "một khối `s` đã đọc ghép được với *mọi* bản ghi `r` đang ở bộ nhớ". Câu này không cần chữ "nhóm".
- Ô "xét mọi cặp" có thể thêm "⇒ số phép so θ luôn là n_r·n_s". Câu này chuẩn bị cho dòng phép so ở s04-08.

### lec13-s04-02
- Đổi nhãn cạnh B₁ thành **"M = 4: nhóm M − 2 = 2 khối"**.
- Đổi "Trực quan." thành **"Chứng minh."** với nội dung: "θ chỉ xét hai bản ghi (s04-01), nên mỗi cặp được quyết định trong ô chứa nó; nhóm rời nhau phủ r, khối rời nhau phủ s, nên mỗi cặp ở đúng một ô."

### lec13-s04-03
- Bỏ dòng "Vòng lặp lồng, M = 3: quét s 5 000 lần." Thông tin này đã có ở s04-01 và trong nhãn hình "quét s: 5 000 lần".
- Sửa chuỗi số và ghi chú thích dưới hai mũi tên:
  - mũi tên 1: "÷50 (bản ghi/khối): bản ghi → khối";
  - mũi tên 2: "⌈÷18⌉ (M − 2, M = 20): khối → nhóm 18 khối".
- **Hình:** thêm hàng thứ ba thu nhỏ **"theo khối, M = 20"**: một dải 18 ô khối hẹp viền đậm, nhãn "nhóm: 18 khối"; tiếp theo là ô ra và ô đệm `s`; nhãn mòng két "quét s: 6 lần". Đặt ngoặc "(M − 2) + 1 + 1 = M" dưới hàng này.
- Thêm nhãn "sinh viên: b_r = 100 khối" ở cạnh trái.

Với ba hàng, sinh viên thấy được cả hai bước lợi: từ bản ghi sang khối, rồi từ khối sang nhóm.

### lec13-s04-04
- Đổi thành NẠP-NHÓM(r), vì thân hàm đọc "khối kế tiếp" chứ không dùng j.

### lec13-s04-05 (đã tốt)
- Ghi "B₁", "B₂" cạnh "nhóm 1", "nhóm 2". Khi đó dòng "hàng j" của bất biến ở s04-07 trỏ được vào lưới đúng này.
- Ở lượt bấm cuối (được phép, vì nằm trong ví dụ chạy tay), ghi "= ℓ b_s + b_r; 2ℓ" và tô số 2 màu ℓ. Đây là cầu nối duy nhất còn thiếu giữa ví dụ và công thức ở s04-08.

### lec13-s04-06
Viết lại thành các điểm cài đặt thật, và bỏ gạch MySQL (trái quy tắc ứng dụng ở mạch 1):
1. Nhóm cuối có thể dưới M − 2 khối (giữ nguyên).
2. "Mỗi nhóm phải định vị về C₁. Quét tiếp từ chỗ nhóm trước dừng là sai (phi ví dụ s04-07)." Bỏ "2ℓ", vì đó là chi phí và đã có ở s04-08.
3. "Nhóm của `r` và cả `s` lưu liền nhau: nạp một nhóm tốn 1 lần định vị, quét `s` tốn 1 lần định vị (nhãn +0 ở s04-05)."
4. Khối ra đầy thì chuyển cho phép toán kế, không tính vào chi phí (giữ nguyên).

### lec13-s04-07
**Khuyến nghị:** đổi phi ví dụ sang lỗi **"bỏ dòng *định vị tới khối đầu của s*"**, giữ ngôn ngữ hình hiện có:
- Hàng B₁: ba ô "đã xét": a3A, b1G | d8N, d13N | —.
- Hàng B₂: ba ô gạch chéo "bỏ sót: s đã hết"; m5B khoanh viền, nhãn "mất".
- Cuối mỗi hàng ghi trạng thái bất biến: "sau B₁: đủ ✓", "sau B₂: thiếu m5B ⇒ bất biến vỡ".
- Câu dẫn: "Phi ví dụ: bỏ dòng định vị về C₁ ⇒ `s` chỉ được đọc một lượt; chỉ đúng khi có một nhóm (trường hợp biên s04-04)."

Lý do nên đổi:
- Lỗi gắn với đúng một dòng mã giả.
- Không phải giải thích B₂ được nạp lúc nào.
- Nhãn bất biến gắn vào *thời điểm sau nhóm j*, đúng nghĩa của bất biến.
- Ô (B₁, C₂) bớt chật bốn nhãn.

Dù chọn cách nào, cũng sửa dòng duy trì thành: "mọi k: các ô (B_j, C₁..C_{b_s}) hợp thành B_j ⋈θ s (Mệnh đề, s04-02)".

### lec13-s04-08
- Đổi tiêu đề cột thành "Truyền b", "Định vị S". Cách khác: viết dòng mới thành "ms = 0,1·truyền + 4·định vị (t_T, t_S: lec13-s01-02)".
- Đổi nhãn hàng "theo khối, M = 3" thành **"xấu nhất: M = 3"** (sửa một từ, nhưng lấp được ô "xấu nhất" của trình tự).
- Thay dòng "Trực quan" (đang lặp tiêu đề s04-03) bằng: "**Bộ nhớ:** đúng M khối. **Trung bình** bằng xấu nhất ở cùng M, vì số I/O không phụ thuộc giá trị khóa. **Phép so θ:** vẫn n_r·n_s = 5·10⁷; chỉ I/O giảm."

### lec13-s04-09: cải tiến, vòng rút gọn
- Đổi tiêu đề thành **"Cải tiến: chọn quan hệ ngoài, câu hỏi"**.
- Ở nửa dưới đang trống, thêm câu ý tưởng: "ℓ phụ thuộc bảng ngoài: tính chi phí hai vai, chạy vai rẻ hơn."
- Thêm mã giả 4 dòng. Mã giả này không lộ đáp án:
  ```
  CHỌN-NGOÀI(r, s, θ, M)
    nếu CHI-PHÍ(r, s, M) ≤ CHI-PHÍ(s, r, M):
      KẾT-NỐI-THEO-KHỐI(r, s, θ, M)
    ngược lại: KẾT-NỐI-THEO-KHỐI(s, r, θ đảo vai, M)
  ```

### lec13-s04-10
**Lấy chỗ:** thu hai dòng M = 20 của bảng thành một câu: "M = 20: sinh viên 298 < 454 ms, dù 18 không chia hết 100: Hệ quả chỉ là điều kiện đủ."

**Thêm vào chỗ vừa trống:**
- Dòng giải thích vì sao kết luận đảo chiều: "Vòng lặp lồng: n_r·b_s tính theo *bản ghi*, 5 000·400 > 10 000·100. Theo khối: ℓ·b_s tính theo *khối* nên đối xứng; b_r và 2ℓ quyết định."
- Phản ví dụ, dùng lại số của s04-05: "Bảng nhỏ hơn làm ngoài vẫn có thể thua: s (3 khối) ngoài: ⌈3/2⌉·4 + 3 = 11 > 10, vì 2 không chia hết 3."

**Sửa Hệ quả:**
- Đánh số **"Hệ quả 13.23"**, vì lec13-s07-07 dẫn đúng số này mà trang hiện không có.
- Viết lại kết luận thành "r làm ngoài không tốn hơn, cả truyền lẫn định vị".
- Ghi lý do ngay dưới từng số hạng của chứng minh: "chia hết ⇒ không cần trần", "⌈x⌉ ≥ x", "b_r ≤ b_s".

### lec13-s04-11
Giữ (a), (b) làm câu củng cố và thêm câu (c):
- **Đề:** "Chạy KẾT-NỐI-THEO-KHỐI trên r, s của s04-02 với θ: r.A < s.A; ghi số cặp khớp vào từng ô."
- **Đáp án:** hàng B₁ là 1 | 4 | 4; hàng B₂ là 0 | 0 | 1; tổng 10.

Câu này kiểm chứng câu "mọi θ", và chuẩn bị cho câu r.A < s.B ở lec13-s06-05.

---

## Thứ tự ưu tiên sửa

**Gói A: chỉ sửa chữ, không vẽ lại.** Gỡ được phần lớn các chỗ "không rút ra được":
1. **lec13-s04-03:** chú thích dưới hai mũi tên (÷50 bản ghi/khối; ⌈÷18⌉, M − 2 = 18); nhãn b_r = 100; bỏ dòng lặp.
2. **lec13-s04-10:** dòng giải thích kết luận đảo chiều; phản ví dụ 11 > 10; "Hệ quả 13.23 … không tốn hơn".
3. **lec13-s04-09:** tiêu đề "Cải tiến"; câu ý tưởng; mã giả CHỌN-NGOÀI.
4. **lec13-s04-02:** nhãn "M = 4: nhóm M − 2 = 2 khối"; đổi "Trực quan" thành "Chứng minh".
5. **lec13-s04-08:** nhãn "xấu nhất: M = 3"; dòng bộ nhớ, trung bình, phép so θ; ghép b, S với tên cột.
6. **lec13-s04-01, s04-04, s04-05, s04-06, s04-11:** tiêu đề cột; NẠP-NHÓM(r); B₁/B₂ và "= ℓ b_s + b_r"; viết lại phần cài đặt; câu (c).

**Gói B: sửa hình.**
1. **lec13-s04-07:** phi ví dụ "bỏ dòng định vị về C₁", nhãn bất biến cuối hàng.
2. **lec13-s04-03:** hàng thứ ba "theo khối, M = 20".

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

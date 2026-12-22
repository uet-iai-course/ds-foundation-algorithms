# Nhận xét của Claude CLI (thay Codex): mạch 4 "Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `683b6b9` cộng thay đổi chưa commit; 12 trang (lec13-s04-00, lec13-s04-01, lec13-s04-02, lec13-s04-03, lec13-s04-04, lec13-s04-05, lec13-s04-06, lec13-s04-07, lec13-s04-08, lec13-s04-09, lec13-s04-10, lec13-s04-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Mạch 4 (kết nối theo khối), bản sau chỉnh sửa: kể lại như sinh viên, đối chiếu đề xuất trước, trình tự NT-DSFA-14 và góp ý

Tôi đã đọc đủ 12 ảnh trong `trang/`, cùng `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Tôi kiểm lại mọi số trên trang và không thấy số nào sai:
- 35 cặp: 8 + 8 + 4 + 6 + 6 + 3.
- Ví dụ nhỏ: 2·3 + 4 = 10 lần truyền, 2·2 = 4 lần định vị.
- Sinh viên ngoài, M = 3: 40 100 truyền, 200 định vị, 4 810 ms. Hàng b_r ≤ M − 2: 500 truyền, 2 định vị, 58 ms.
- Cả bốn dòng bảng lec13-s04-10: 40 400/800/7 240; 2 500/12/298; 2 700/46/454.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 1, vòng lặp lồng quét lại bảng `s` một lần **cho mỗi bản ghi** của `r`. Với sinh viên làm ngoài và M = 3, bảng đăng ký học bị quét 5 000 lần (lec13-s04-03). Phần này giữ cách "xét mọi cặp", nên vẫn đúng với **mọi điều kiện θ**. Điểm khác là `r` được nạp thành từng **nhóm M − 2 khối**: một khối `s` đã nằm trong bộ nhớ thì ghép luôn với cả nhóm. Nhờ vậy mỗi nhóm chỉ quét `s` một lần, và số lần quét giảm từ 5 000 xuống 100.

Mạch đi theo thứ tự: tính chất (θ chỉ xét hai bản ghi) → mệnh đề chia lưới cặp thành các ô (nhóm × khối) → ý tưởng → mã giả → ví dụ chạy tay → cài đặt → tính đúng → chi phí → chọn quan hệ ngoài → bài tập.

### 2. Các phương pháp

**a) Vòng lặp lồng (nhắc lại, hàng trên của hình lec13-s04-03)**
- **Ý tưởng:** mỗi bản ghi của `r` quét toàn bộ `s`.
- **Các bước:** bộ nhớ có 3 ô: một khối `r`, một khối ra, một khối đệm `s`. Lấy một bản ghi (ô tô đậm), đọc lần lượt 400 khối `s` vào đệm và so từng cặp. Xong thì sang bản ghi kế tiếp và quét lại từ đầu.
- **Kể lại được.**

**b) Kết nối theo khối (lec13-s04-03 → s04-05)**
- **Ý tưởng:** cùng bộ nhớ đó, nhưng một lượt quét `s` phục vụ *cả khối* (tổng quát là cả nhóm M − 2 khối) của `r`, thay vì một bản ghi.
- **Các bước** (kể được từ mã giả lec13-s04-04 và hình lec13-s04-05):
  1. Chia `r` thành các nhóm, mỗi nhóm tối đa M − 2 khối liền nhau. Số nhóm là ℓ.
  2. Với mỗi nhóm: định vị rồi đọc nhóm vào M − 2 ô bộ nhớ, sau đó định vị về khối đầu của `s`.
  3. Đọc lần lượt từng khối C_k của `s` vào ô đệm. So mọi bản ghi của nhóm với mọi bản ghi của C_k. Cặp nào thỏa θ thì ghi vào ô ra; ô ra đầy thì chuyển đi.
  4. Hết `s` thì sang nhóm sau.
- **Hình lec13-s04-05 giúp kể lại rất rõ.** Dải bộ nhớ có 2 ô nhóm (f7, m5 | q6), 1 ô đệm `s` (C₃: mB) và 1 ô ra (m5B). Mũi tên "quét s" nằm dưới mỗi hàng. Bộ đếm 10 · 4 khớp với dòng 2·3 + 4.
- **Vì sao đúng:** lưới ở lec13-s04-02 chia 35 cặp thành 6 ô. Mỗi cặp nằm trong đúng một ô, và thuật toán đi qua mỗi ô đúng một lần.
- **Khác vòng lặp lồng ở đâu:** mỗi **nhóm** quét `s` một lần, thay vì mỗi **bản ghi**. Số phép so θ vẫn như cũ.
- **Không rút ra được từ trang chiếu:**
  - *Lợi ích của nhóm nhiều khối (lec13-s04-03).* Hình chỉ vẽ M = 3, khi đó nhóm chỉ có 1 khối. Sinh viên thấy được phần lợi "theo bản ghi → theo khối" (5 000 → 100). Phần lợi thứ hai, "nhóm lớn thì quét `s` ít hơn nữa", chỉ hiện ra muộn ở lec13-s04-10 (M = 20: ℓ = 6).
  - *Lỗi mà phi ví dụ mô tả (lec13-s04-07).* Câu "nhóm 1 chỉ gặp C₁, nhóm 2 gặp C₂, C₃" không nói thuật toán sai đã làm gì. Sinh viên không đoán được đó là lỗi "đọc mỗi khối `s` một lần, chia `s` cho các nhóm". Nếu lỗi là "quên định vị về C₁" thì nhóm 1 quét hết `s`, nhóm 2 không gặp khối nào, và cặp bị mất sẽ là m5B chứ không phải d8N, d13N.
  - *Bước định vị ở mỗi bước của ví dụ (lec13-s04-05).* Ảnh trạng thái cuối chỉ có nhãn "+1 C₃". Nhãn không tách phần truyền với phần định vị, nên sinh viên không thấy rằng đọc C₂, C₃ là **+0 định vị** vì các khối nằm liền nhau.
  - *"Mọi θ" (lec13-s04-00, s04-01).* Mọi ví dụ trong mạch đều là so bằng. Sinh viên tin "mọi θ" vì mã giả GHÉP-KHỐI chỉ gọi θ(t_r, t_s), nhưng chưa thấy một lượt chạy nào với θ khác so bằng. Câu tự kiểm tra lec13-s06-05 lại hỏi đúng r.A < s.B.

**c) Chọn quan hệ ngoài (lec13-s04-09, s04-10)**
- **Ý tưởng:** chọn quan hệ ít khối hơn làm ngoài, để có ít nhóm hơn, từ đó ít lần quét và ít lần định vị hơn.
- **Các bước:** tính ℓ, số lần truyền và số lần định vị cho cả hai cách, rồi chọn cách nhanh hơn.
- **Cái bẫy hay:** với vòng lặp lồng thì đăng ký học làm ngoài nhanh hơn, còn với kết nối theo khối thì ngược lại.
- **Không rút ra được từ trang chiếu (lec13-s04-10):**
  - *Vì sao kết quả đảo chiều.* Trang không chỉ ra rằng số hạng chính ℓ·b_s gần như đối xứng: 100·400 = 400·100 = 40 000. Chênh lệch chỉ nằm ở b_r cộng thêm và ở 2ℓ lần định vị (200 so với 800, tức 800 so với 3 200 ms). Ở vòng lặp lồng, n_r·b_s không đối xứng (5 000·400 khác 10 000·100).
  - *Vì sao Hệ quả cần điều kiện "M − 2 chia hết b_r".* Trang không có phản ví dụ.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời |
|---|---|
| $r\bowtie_\theta s=\bigcup_j\bigcup_k B_j\bowtie_\theta C_k$ (lec13-s04-02) | Kết quả bằng hợp kết quả của các ô; mỗi ô ghép một nhóm B_j của `r` với một khối C_k của `s`. Các nhóm rời nhau phủ `r`, các khối rời nhau phủ `s`, nên mỗi cặp nằm trong đúng một ô (lưới 6 ô, 35 cặp, 5 chấm khớp). Vạch nét đứt trong mỗi nhóm cho thấy nhóm gồm 2 khối. **Không rút ra được từ trang chiếu (lec13-s04-02):** mối liên hệ "nhóm = M − 2 khối" với M = 4. Trang chỉ ghi "nhóm: 2 khối", không nêu M. Trang cũng không nói vì sao được tách thành từng ô (θ chỉ xét hai bản ghi). Ý này nằm ở trang trước nhưng không được dẫn lại. |
| $\ell=\lceil b_r/(M-2)\rceil$ (lec13-s04-03) | ℓ là số nhóm, cũng là số lần quét `s` (cùng màu xanh mòng két với nhãn "quét s: 100 lần"). Mẫu số M − 2 là phần bộ nhớ còn lại sau khi trừ 1 ô ra và 1 ô đệm `s`; ngoặc dưới hình ghi (M − 2) + 1 + 1 = M. Lấy trần vì nhóm cuối có thể thiếu khối (lec13-s04-06). Kể lại được. Chỉ một điểm nhỏ: để kiểm "M = 3: ℓ = 100" thì phải nhớ b_r = 100 của bảng sinh viên từ mạch 1. |
| $2\cdot3+4=10$; $2\cdot2=4$ (lec13-s04-05) | 2 nhóm × 3 khối `s`, cộng 4 khối `r`; mỗi nhóm 2 lần định vị (nạp nhóm, về C₁). Kể lại được: dòng đầu ghi b_r = 4, b_s = 3 và bộ đếm chạy theo từng ô. |
| Truyền $\ell b_s+b_r$; định vị $2\ell$ (lec13-s04-08) | (1) ℓ lần quét, mỗi lần đọc b_s khối; (2) mỗi khối `r` đọc đúng một lần khi nạp nhóm. Định vị: ℓ lần nạp nhóm và ℓ lần về đầu `s`. Kể lại được. |
| Chứng minh Hệ quả (lec13-s04-10) | Vế trái là chi phí khi `r` làm ngoài, vế phải là chi phí khi `s` làm ngoài; bất đẳng thức thứ hai so số lần định vị. **Không rút ra được từ trang chiếu (lec13-s04-10):** vì sao bất đẳng thức đúng (so từng số hạng: ⌈x⌉ ≥ x và b_r ≤ b_s), và điều kiện chia hết được dùng ở đâu (để ℓ_r = b_r/(M − 2) đúng, không cần lấy trần). |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất trước | Hiện trạng | Đánh giá |
|---|---|---|---|
| lec13-s04-01 | Viết lại cột phải thành câu; bỏ dòng g(A) | **Chưa làm** | Dòng 3 vẫn dùng g chưa định nghĩa. Mạch 5 lại dùng h (lec13-s05-10) cho cùng ý. |
| lec13-s04-02 | Bỏ j ≤ ℓ | **Đã làm** | Tốt. |
| | Vạch chia khối trong nhóm | **Đã làm** | Rất tốt: B₁ = [a3, b1][d8, d13], B₂ = [f7, m5][q6], cùng nhãn "nhóm: 2 khối". |
| | Định nghĩa B_j theo M | **Một phần** | Có "2 khối", chưa có "M = 4, M − 2 = 2". |
| | Chứng minh phân hoạch | **Một phần** | Câu "Trực quan" chính là chứng minh nhưng không gọi tên như vậy, và không dẫn lại tính chất θ. |
| | Sửa chỉ số chồng lên ngoặc | **Đã làm** | Dàn trang sạch. |
| | Hiện lưới dần theo lượt bấm | Không làm | **Đúng**: quy tắc không cho `fragment` ngoài ví dụ chạy tay. |
| lec13-s04-03 | Ngoặc (M − 2) + 1 + 1 = M | **Đã làm** | Tốt. Hình hai hàng có cùng bố cục bộ nhớ, làm nổi rõ ý "cùng bộ nhớ, chỉ đổi vòng lặp". |
| | Hàng M = 20 | **Chưa làm** | Ý "M − 2" vẫn chưa hiện ra trong hình. |
| | Thời gian (ms) | **Chưa làm** | |
| lec13-s04-04 | Gắn "▷ quét s" vào dòng lặp k | **Đã làm** | |
| | Tham số j thừa của NẠP-NHÓM | **Chưa làm** | |
| lec13-s04-05 | Dải bộ nhớ 4 ô | **Đã làm** | Thay đổi giá trị nhất của lần sửa này. |
| | Ghi b_r = 4, b_s = 3 | **Đã làm** | |
| | Nhãn bước nhảy của bộ đếm | **Một phần** | Nhãn chưa tách truyền với định vị. |
| | Lượt chạy với θ khác so bằng | **Chưa làm** | |
| lec13-s04-06 | Tách chi phí và ứng dụng, thêm điểm cài đặt thật | **Chưa làm** | Trang giữ nguyên 3 gạch. |
| lec13-s04-07 | Bước duy trì dẫn lại Mệnh đề | **Một phần** | Có "các ô hàng j", chưa có "theo Mệnh đề". |
| | Hình cho phi ví dụ, gọi tên lỗi | **Chưa làm** | Nhận xét trước gọi tên lỗi là "quên định vị về C₁", điều này không khớp với kịch bản trên trang (xem mục 2b). |
| lec13-s04-08 | Đổi tiêu đề cột | **Đã làm** | |
| | Ghi "ℓ nạp, ℓ quét" | **Đã làm** | Tốt. |
| | Bộ nhớ, CPU, tốt nhất / xấu nhất / trung bình | **Chưa làm** | |
| | Thanh so sánh | **Chưa làm** | |
| lec13-s04-10 | Phát biểu rõ "b_r ≤ b_s" | **Đã làm** | |
| | Chứng minh | **Đã làm** | Chứng minh chỉ là hai bất đẳng thức trơ, không có lý do đi kèm. |
| | Phản ví dụ khi không chia hết | **Chưa làm** | |
| lec13-s04-11 | Gợi ý theo lượt bấm | Không làm | **Đúng** (quy tắc `fragment`). |
| Trang mới | Trang ứng dụng | Không làm | **Đúng**: ứng dụng chỉ nêu một lần ở lec13-s01-11. |
| Trang mới | Trang cải tiến | Không làm | Đúng vì đề xuất cũ không nêu trang nào được gộp hoặc bỏ. Tuy vậy, bước cải tiến vẫn còn thiếu (xem dưới). |

**Tóm lại:** ba chỗ chặn lớn nhất của lần trước đã được sửa tốt: dải bộ nhớ ở lec13-s04-05, vạch khối ở lec13-s04-02 và ngoặc M ở lec13-s04-03. Các trang lec13-s04-01, s04-06, s04-07 gần như còn nguyên. lec13-s04-08 chỉ được sửa nhãn.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán | lec13-s04-01 ("Nhắc lại", bài toán đặt ở lec13-s01-09) | Đạt, vì bài toán thuộc mạch 1. **Lệch nhẹ:** vấn đề cụ thể (quét `s` 5 000 lần) đến muộn ở lec13-s04-03, sau phần tính chất. |
| Ví dụ | lec13-s04-02 (r, s nhỏ của lec13-s01-09) | Đạt về vị trí. **Thiếu** ví dụ θ khác so bằng, trong khi cả mạch nhấn mạnh "mọi θ". |
| Ứng dụng | lec13-s01-11 | Đúng quy tắc. **Lệch:** gạch MySQL ở lec13-s04-06 là một ứng dụng nêu lại, nằm trong trang cài đặt, và "trước 8.0.20" không được giải thích. |
| Tính chất (có chứng minh) | lec13-s04-01, s04-02 | **Lệch:** dòng 3 của lec13-s04-01 không dùng trong mạch này (thuộc mạch 5), và g chưa định nghĩa. Chứng minh của Mệnh đề mang nhãn "Trực quan". |
| Ý tưởng | lec13-s04-03 | Đạt. Hình chỉ có M = 3. |
| Mã giả, hàm con có tên và được gọi lại | lec13-s04-04 | Đạt: NẠP-NHÓM và GHÉP-KHỐI. Lỗi nhỏ: tham số j thừa; "ghi khối ra cuối" lệch với "chuyển đi" trong GHÉP-KHỐI. |
| Ví dụ chạy tay ngay sau, hiện theo lượt bấm | lec13-s04-05 | **Đạt tốt.** Đây là trang duy nhất có lượt bấm (đúng quy tắc). |
| Cài đặt | lec13-s04-06 | **Lệch:** gạch 2 là chi phí, gạch 3 là ứng dụng. Thiếu các điểm cài đặt thật. |
| Đánh giá: bất biến | lec13-s04-07 | Có. Phi ví dụ không gọi tên lỗi, không có hình. |
| Đánh giá: thời gian, bộ nhớ, tốt nhất / xấu nhất / trung bình | lec13-s04-08 | **Thiếu** bộ nhớ, CPU và ba trường hợp. Hàng "b_r ≤ M − 2" không ghi M bằng bao nhiêu. |
| Cải tiến (vòng rút gọn: ý tưởng, mã giả, độ phức tạp) | lec13-s04-09, s04-10 | **Lệch:** "chọn quan hệ ngoài" có ý tưởng và độ phức tạp nhưng **không có mã giả**, và không được gọi là cải tiến. |
| Bài tập cuối mạch | lec13-s04-11 | Đạt. |

---

## Góp ý theo trang

Mọi góp ý dưới đây **không thêm trang**. Chỗ nào có thể cần thêm trang, tôi nêu rõ trang được gộp.

**lec13-s04-01**
- Bỏ dòng 3 (so bằng, g(A)): mạch 5 sẽ tự nêu lại bằng h ở lec13-s05-10.
- Đưa vấn đề lên đầu trang, ngay dưới "Nhắc lại": "Vòng lặp lồng, M = 3: quét `s` 5 000 lần, 220 410 ms (lec13-s01-10)". Như vậy trình tự bài toán → tính chất được giữ, và sinh viên thấy cái giá ngay từ đầu.
- Viết cột phải dòng 2 thành câu: "khối `s` đã nạp ghép được với mọi bản ghi `r` đang ở bộ nhớ".
- *Nếu cần một trang trống* cho cải tiến hay ví dụ θ bất đẳng thức: gộp hai dòng còn lại của trang này thành một dòng đầu của lec13-s04-02, đặt trên "Mệnh đề", và bỏ trang lec13-s04-01.

**lec13-s04-02**
- Đổi nhãn "Trực quan." thành "Chứng minh." Thêm một mệnh đề phụ: "θ chỉ xét hai bản ghi, nên ô (j, k) chỉ cần B_j và C_k".
- Thêm cạnh nhãn "nhóm: 2 khối": "M = 4: nhóm M − 2 = 2 khối, mỗi khối 2 bản ghi".

**lec13-s04-03**
- Thêm vào dòng công thức: "M = 20: ℓ = ⌈100/18⌉ = 6". Không phải vẽ thêm hàng.
- Nếu còn chỗ, thêm hàng thứ ba "theo khối, M = 20": 18 ô khối trơn (không vẽ lưới bản ghi), viền đậm, nhãn "nhóm: 18 khối", "quét s: 6 lần". Khi đó thu nhỏ lưới bản ghi của hai hàng trên.
- Ghi nhãn ngay dưới từng ô của ngoặc: "M − 2: nhóm · 1: ra · 1: đệm s". Đặt "khối r" trên ô trái của hàng vòng lặp lồng.

**lec13-s04-04**
- Bỏ j khỏi NẠP-NHÓM(r, j), vì hàm đọc "khối kế tiếp".
- Sửa dòng cuối thành "chuyển khối ra cuối nếu còn bản ghi", cho khớp GHÉP-KHỐI.

**lec13-s04-05** (chỉ trang này được dùng lượt bấm)
- Ở cột trái, vẽ nhóm thành **hai ô khối** [a3, b1][d8, d13] và [f7, m5][q6], cho khớp dải bộ nhớ và vạch khối ở lec13-s04-02. Hiện nay cột trái vẽ 4 ô bản ghi rời, trong khi dải bộ nhớ vẽ 2 ô khối.
- Tách nhãn bước thành hai màu, khớp bộ đếm truyền · định vị:
  - ô (1, C₁): "+2 · +1 nạp nhóm; +1 · +1 về C₁, đọc C₁";
  - ô (1, C₂): "+1 · **+0** C₂ liền";
  - ô (1, C₃): "+1 · +0 C₃";
  - ô (2, C₁) lặp lại như ô (1, C₁).

  Dòng "+0 định vị" là bài học về khối liền nhau đã học ở mạch 1 và 2.

**lec13-s04-06**
Viết lại thành các điểm cài đặt thật:
1. NẠP-NHÓM đọc *tối đa* M − 2 khối, nên nhóm cuối có thể ngắn hơn (giữ nguyên gạch hiện có).
2. Mỗi nhóm phải định vị lại về C₁ và quét trọn `s`, không được quét tiếp từ chỗ nhóm trước dừng (dẫn sang phi ví dụ ở lec13-s04-07).
3. `s` lưu liền nhau, nên một lần quét chỉ tốn 1 lần định vị.
4. Khối ra chuyển thẳng cho phép toán sau, không tính vào chi phí. Quy ước này cũng nên ghi ở lec13-s04-08.
5. Quét `s` lần lượt xuôi rồi ngược: khối cuối còn trong đệm, bớt ℓ − 1 lần truyền (M = 3: 40 100 → 40 001).

Gạch MySQL: hoặc bỏ, vì ứng dụng đã có ở lec13-s01-11; hoặc giữ như một tham số cài đặt, "MySQL: `join_buffer_size` đặt kích thước nhóm", và bỏ "trước 8.0.20" vì không được giải thích.

**lec13-s04-07**
- Gọi tên lỗi trong phi ví dụ: "Sai: đọc mỗi khối `s` một lần và chia `s` cho các nhóm (nhóm 1 lấy C₁, nhóm 2 lấy C₂, C₃)".
- Thêm hình: lưới 2 × 3 thu nhỏ từ lec13-s04-02. Các ô (1, C₂), (1, C₃), (2, C₁) gạch chéo xám, nhãn "không xét". Hai chấm d8–dN, d13–dN khoanh đỏ, nhãn "mất d8N, d13N". Trang còn nhiều chỗ trống.
- Bước duy trì: "vòng k đi qua mọi C_k; theo Mệnh đề, các ô (j, ·) cho đủ B_j ⋈_θ s, không trùng".

**lec13-s04-08**
- Ghi "(M ≥ 102)" vào hàng b_r ≤ M − 2.
- Thêm dưới bảng, ngay trên dòng "Trực quan.":
  - **Bộ nhớ:** M khối = (M − 2) + 1 + 1.
  - **Tốt nhất:** b_r ≤ M − 2, mỗi bảng đọc một lần, 58 ms.
  - **Xấu nhất:** M = 3.
  - **Trung bình:** bằng chi phí ở mọi trường hợp cùng M, vì chi phí không phụ thuộc giá trị khóa.
  - **CPU:** n_r·n_s = 5·10⁷ phép so θ.

**lec13-s04-09 → s04-10: biến thành cải tiến vòng rút gọn, không thêm trang**
- **lec13-s04-09:** đổi tiêu đề thành "Cải tiến: chọn quan hệ ngoài, câu hỏi". Trang đang trống nhiều, nên thêm *ý tưởng* và *mã giả* ngắn mà không lộ đáp án:
  ```
  THEO-KHỐI-CHỌN-NGOÀI(r, s, θ, M)
    cᵣ ← chi phí khi r ngoài; cₛ ← chi phí khi s ngoài
    nếu cᵣ ≤ cₛ: KẾT-NỐI-THEO-KHỐI(r, s, θ, M)
    ngược lại: KẾT-NỐI-THEO-KHỐI(s, r, θ đảo vai, M)   ▷ xuất tᵣ·tₛ đúng thứ tự cột
  ```
- **lec13-s04-10:**
  - Viết lại lời giải: "ℓ·b_s như nhau (100·400 = 400·100); chênh ở b_r cộng thêm và 2ℓ định vị: 200 so với 800. Vòng lặp lồng thì ngược lại, vì n_r·b_s không đối xứng (5 000·400 khác 10 000·100)."
  - Ghi lý do bên cạnh chứng minh: "chia hết: ℓ_r = b_r/(M − 2) đúng; so từng số hạng: ⌈x⌉ ≥ x, b_r ≤ b_s".
  - Thêm phản ví dụ trong ngoặc ở dòng Hệ quả: "không chia hết có thể sai: b_r = 3, b_s = 4, M = 4: r ngoài 2·4 + 3 = 11, s ngoài 2·3 + 4 = 10".

**lec13-s04-11**
Thêm câu (c), lấy ví dụ θ khác so bằng cho mạch mà không tốn trang: "Chạy KẾT-NỐI-THEO-KHỐI trên r, s của lec13-s04-02 với θ: r.A < s.A theo thứ tự chữ cái. Mỗi ô có bao nhiêu cặp khớp?"

Đáp án để kiểm: tổng 10 cặp, chia theo ô:

| | C₁ | C₂ | C₃ |
|---|---|---|---|
| B₁ | 1 | 4 | 4 |
| B₂ | 0 | 0 | 1 |

Câu này cho thấy thuật toán không đổi, chỉ có phép thử trong GHÉP-KHỐI là khác. Nó cũng chuẩn bị cho câu r.A < s.B ở lec13-s06-05.

---

## Thứ tự ưu tiên sửa

1. **lec13-s04-07:** gọi tên lỗi và vẽ lưới cho phi ví dụ. Đây là chỗ hiện sinh viên không kể lại được.
2. **lec13-s04-10:** thêm câu giải thích vì sao đảo chiều (ℓ·b_s đối xứng), lý do cho chứng minh và phản ví dụ.
3. **lec13-s04-09/s04-10:** đóng khung thành cải tiến vòng rút gọn, có mã giả.
4. **lec13-s04-06:** viết lại thành cài đặt thật; xử lý gạch MySQL.
5. **lec13-s04-08:** thêm bộ nhớ, ba trường hợp và CPU.
6. **lec13-s04-05:** tách nhãn truyền với định vị; vẽ nhóm theo khối.
7. **lec13-s04-03:** thêm M = 20.
8. **lec13-s04-01:** bỏ dòng g(A).
9. **lec13-s04-11:** thêm câu θ bất đẳng thức.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

# Nhận xét của Claude CLI (thay Codex): mạch 4 "Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `7f41a9d` cộng thay đổi chưa commit; 12 trang (lec13-s04-00, lec13-s04-01, lec13-s04-02, lec13-s04-03, lec13-s04-04, lec13-s04-05, lec13-s04-06, lec13-s04-07, lec13-s04-08, lec13-s04-09, lec13-s04-10, lec13-s04-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-22-vong3.md`.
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

Tôi đã đọc 12 ảnh trong `trang/`, các tệp `mach.md` và `nhan-xet-truoc.md`, và các mạch 1, 6, 7 trong `cac-mach-khac.md`. Tôi tính lại mọi số trên trang và không thấy số nào sai:
- 35 = 8+8+4+6+6+3.
- 2·3 + 4 = 10 lần truyền; 2·2 = 4 lần định vị.
- 40 100 / 200 / 4 810 và 40 400 / 800 / 7 240.
- ⌈100/18⌉ = 6 → 2 500 / 12 / 298; ⌈400/18⌉ = 23 → 2 700 / 46 / 454.
- 500 / 2 / 58; 2 000 100 / 5 100 / 220 410.

Có một chỗ ghi không chính xác: "100 —÷18→ 6" trên lec13-s04-03, vì 100 : 18 ≈ 5,6 chứ không bằng 6.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 1, vòng lặp lồng quét lại cả `s` cho **từng bản ghi** của `r`. Với M = 3 và sinh viên làm bảng ngoài, như vậy là 5 000 lượt quét và 220 410 ms (lec13-s04-01). Phần này giữ cách "xét mọi cặp", nên vẫn đúng với mọi điều kiện θ. Điểm khác là `r` được nạp vào bộ nhớ theo **nhóm M − 2 khối**, và mỗi khối `s` vừa đọc được ghép luôn với cả nhóm. Nhờ vậy số lượt quét `s` giảm 5 000 → 100 → 6.

Mạch đi theo thứ tự: tính chất → phân rã lưới cặp → ý tưởng → mã giả → chạy tay → cài đặt → tính đúng → chi phí → chọn quan hệ ngoài → bài tập.

*Chỗ vướng:* ở lec13-s04-01, dòng thứ hai của bảng nói "khối s ghép cả nhóm r đã nạp", nhưng chữ "nhóm" chưa được định nghĩa ở trang này. Bảng cũng không có tiêu đề cột, nên sinh viên phải tự đoán cột trái là tính chất của bài toán, cột phải là hệ quả cho thuật toán.

### 2. Các phương pháp

**a) Vòng lặp lồng (nhắc lại; hàng trên của hình lec13-s04-03)**
- **Ý tưởng:** mỗi bản ghi `r` quét trọn `s`.
- **Các bước:** bộ nhớ có ba ô: khối `r`, ô ra, đệm `s`. Lấy một bản ghi (ô tô đậm), đọc lần lượt 400 khối `s` vào đệm và so từng cặp. Xong thì sang bản ghi kế tiếp và quét lại từ đầu.
- **Kể lại được.**

**b) Kết nối theo khối (lec13-s04-03 → s04-07)**
- **Ý tưởng:** dùng cùng M ô bộ nhớ, nhưng một lượt quét `s` phục vụ cả nhóm M − 2 khối của `r` chứ không phải một bản ghi.
- **Các bước:**
  1. Chia `r` thành ℓ nhóm, mỗi nhóm có tối đa M − 2 khối liền nhau.
  2. Với mỗi nhóm: định vị rồi đọc nhóm vào bộ nhớ, sau đó định vị về khối đầu của `s`.
  3. Đọc lần lượt từng khối `s` vào ô đệm. So mọi bản ghi của nhóm với mọi bản ghi của khối đó. Cặp thỏa θ thì đưa vào ô ra; ô ra đầy thì chuyển đi.
  4. Hết `s` thì sang nhóm sau.
- **Hình chạy tay lec13-s04-05 giúp kể lại rất tốt:**
  - mỗi nhóm có một mũi tên "quét s";
  - dải bộ nhớ ở dưới cho thấy đúng hai ô nhóm, một ô đệm, một ô ra;
  - nhãn "+1 · +0" cho thấy đọc khối kế tiếp của `s` không tốn lần định vị.
- **Vì sao đúng:** lưới ở lec13-s04-02 chia 35 cặp vào 6 ô, mỗi cặp nằm trong đúng một ô. Thuật toán đi qua mỗi ô đúng một lần. Hình phi ví dụ mới (lec13-s04-07) cho thấy nếu bỏ sót ô thì mất d8N, d13N.
- **Khác vòng lặp lồng ở đâu:** thứ gây ra một lượt quét `s` không còn là một *bản ghi* mà là một *nhóm khối*.

**Không rút ra được từ trang chiếu:**
- **lec13-s04-03, chuỗi "5 000 —÷50→ 100 —÷18→ 6":**
  - Trang không ghi 50 là số bản ghi mỗi khối. Sinh viên phải tự đếm lưới 10 × 5 ô trong hình.
  - Trang không ghi 18 là M − 2 khi M = 20.
  - 100 : 18 không bằng 6; cần viết ⌈100/18⌉.
  - Hình chỉ vẽ M = 3, tức "nhóm: 1 khối". Bước lợi thứ hai (÷18, nhóm nhiều khối), đúng điều mà tiêu đề trang hứa, không có hình nào.
- **lec13-s04-02, "nhóm: 2 khối":** con số 2 không có lý do trên trang (M = 4 chỉ xuất hiện ở s04-05). Trang ngay sau lại nói "M = 3, nhóm: 1 khối". Sinh viên thấy cỡ nhóm đổi 2 → 1 → 2 mà không biết tại sao.
- **lec13-s04-07, phi ví dụ:** hình cho biết ô nào đã xét, ô nào bị bỏ sót, nhưng không nói thuật toán sai **đã làm gì**:
  - Vì sao nhóm 1 chỉ gặp C₁, còn nhóm 2 lại gặp C₂, C₃? Nhóm 2 được nạp vào lúc nào?
  - Mã giả bị hỏng ở dòng nào?
  - Câu "quét s một lần cho cả hai nhóm" vẫn mâu thuẫn bề mặt với trường hợp biên **đúng** ở s04-04 ("một nhóm, quét s một lần").
- **"Mọi θ" (lec13-s04-00, s04-01):** mọi lượt chạy trong mạch đều dùng so bằng. Sinh viên chưa thấy thuật toán chạy với θ khác, trong khi lec13-s06-05 lại hỏi đúng r.A < s.B.

**c) Chọn quan hệ ngoài (lec13-s04-09, s04-10)**
- **Ý tưởng:** số hạng chính ℓ·b_s gần như không đổi khi đổi vai (100·400 = 400·100, đã có trên trang). Vì vậy bảng ngoài nhỏ hơn thắng nhờ hai phần còn lại: b_r cộng thêm nhỏ hơn, và 2ℓ lần định vị ít hơn.
- **Các bước:** tính ℓ, số lần truyền và số lần định vị cho hai cách gán vai, rồi chọn cách rẻ hơn.
- **Kể lại được phần lớn.**

**Không rút ra được từ trang chiếu (lec13-s04-10):**
- **Vì sao Hệ quả cần "M − 2 chia hết b_r":** hai dòng M = 20 trong bảng không thỏa điều kiện chia hết (18 không chia hết 100), vậy mà sinh viên vẫn thắng. Không có phản ví dụ, sinh viên sẽ nghĩ điều kiện này thừa.
- **"Chọn" là một bước của thuật toán:** trang chỉ có bảng số. Không có câu nào nói hệ thống tính cả hai vai rồi gọi KẾT-NỐI-THEO-KHỐI với vai rẻ hơn.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời |
|---|---|
| $r\bowtie_\theta s=\bigcup_j\bigcup_k B_j\bowtie_\theta C_k$ (lec13-s04-02) | Kết quả bằng hợp kết quả của mọi ô; mỗi ô ghép một nhóm B_j của `r` với một khối C_k của `s`. Nhóm rời nhau phủ `r`, khối rời nhau phủ `s`, nên mỗi cặp nằm trong đúng một ô. Các số khoanh tròn cộng lại bằng 35, chấm đậm cộng lại bằng 5. **Không rút ra được:** vì sao được tách thành từng ô (θ chỉ xét hai bản ghi, ý này ở lec13-s04-01, không được dẫn lại); vì sao nhóm có 2 khối (M = 4 không ghi). |
| $\ell=\lceil b_r/(M-2)\rceil$ và chuỗi 5 000 → 100 → 6 (lec13-s04-03) | ℓ là số nhóm, cũng là số lượt quét `s`: cùng màu mòng két với "quét s: 100 lần". M − 2 là phần bộ nhớ còn lại sau ô ra và ô đệm, như ngoặc dưới hình ghi (M − 2) + 1 + 1 = M. **Không rút ra được:** ÷50 và ÷18 là gì; b_r = 100 chỉ suy ngược được từ "M = 3: ℓ = 100"; "÷18 → 6" phải là lấy trần. |
| $2\cdot3+4=10$; $2\cdot2=4$ (lec13-s04-05) | 2 nhóm × 3 khối `s` cộng 4 khối `r`; mỗi nhóm 2 lần định vị (nạp nhóm, về C₁). Kể lại được. Số 2 chính là ℓ nhưng không tô màu ℓ như ở dòng đầu trang. |
| Truyền $\ell b_s+b_r$; định vị $2\ell$; cột ms (lec13-s04-08) | (1) ℓ lượt quét, mỗi lượt b_s khối; (2) mỗi khối `r` đọc đúng một lần. Định vị: ℓ lần nạp nhóm, ℓ lần về đầu `s`. Kể lại được. Riêng cột ms phải nhớ t_T = 0,1 ms, t_S = 4 ms từ lec13-s01-02; trang không nhắc lại. |
| Bất biến (lec13-s04-07) | Sau nhóm j, đã xuất đủ phần kết quả của các nhóm 1..j. Khởi tạo là rỗng; kết thúc khi các nhóm phủ hết `r`. Dòng duy trì "mọi k: hàng j hợp thành B_j ⋈ s" phải đọc thêm Mệnh đề mới hiểu, và trang không dẫn tới Mệnh đề. Chữ "hàng j" trỏ về lưới **đúng** ở s04-05, trong khi lưới trên chính trang này là lưới **sai**. |
| Chứng minh Hệ quả (lec13-s04-10) | Vế trái là chi phí khi `r` làm ngoài, vế phải khi `s` làm ngoài; bất đẳng thức thứ hai so số lần định vị. Dòng lý do "⌈x⌉ ≥ x, b_r ≤ b_s" giúp so được từng số hạng. **Không rút ra được:** điều kiện chia hết dùng ở đâu (để vế trái không cần lấy trần). |

**Kết luận phần kể lại:** gần đủ. Ba chỗ còn hở là s04-02/s04-03 (cỡ nhóm và hai phép chia), phi ví dụ s04-07 (thuật toán sai đã làm gì), và điều kiện chia hết ở s04-10.

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất trước | Hiện trạng | Đánh giá |
|---|---|---|---|
| lec13-s04-01 | Bỏ dòng g(A); đưa vấn đề 5 000 lượt quét lên đầu | **Đã làm** | Tốt. Nhưng câu "Vòng lặp lồng, M = 3: quét s 5 000 lần" giờ lặp nguyên văn ở dòng đầu s04-03. Trang còn mỏng: hai dòng chữ và bảng hai dòng không tiêu đề cột. |
| lec13-s04-02 | Ghi "M = 4: nhóm M − 2 = 2 khối" | **Chưa làm** | Cỡ nhóm vẫn nhảy 2 → 1 → 2 qua ba trang. |
| | Đổi "Trực quan." thành "Chứng minh.", dẫn lại tính chất θ | **Chưa làm** | |
| lec13-s04-03 | Chuỗi 5 000 → 100 → 6 | **Đã làm, một phần** | Chuỗi rất đắt giá. Còn thiếu: chú thích ÷50 (bản ghi/khối) và ÷18 (M − 2, M = 20); ghi ⌈·⌉; nhãn b_r = 100. |
| lec13-s04-04 | Bỏ tham số j của NẠP-NHÓM | **Chưa làm** | Chữ không còn chạm mép khung. |
| lec13-s04-05 | Tô số 2 màu ℓ; ghi "= ℓ·b_s + b_r" | **Chưa làm** | Nhỏ. |
| lec13-s04-06 | Viết lại thành điểm cài đặt thật; xử lý gạch MySQL | **Chưa làm** | Giữ nguyên bốn gạch. |
| lec13-s04-07 | Hình phi ví dụ; gọi tên lỗi; tách duy trì hai tầng | **Đã làm phần hình** | Lưới đã xét / bỏ sót / mất, khoanh d8N, d13N: rõ, cùng ngôn ngữ hình với s04-05. Câu chữ chưa sửa ("quét s một lần cho cả hai nhóm"), kịch bản lỗi chưa kể, chưa nối với bất biến. |
| lec13-s04-08 | Bộ nhớ; tốt nhất / xấu nhất / trung bình; số phép so θ; công thức ms | **Chưa làm** | Trang vẫn còn chỗ trống; câu "Trực quan" lặp tiêu đề s04-03. |
| lec13-s04-09/10 | Đóng khung thành cải tiến, có ý tưởng và mã giả | **Chưa làm** | Tiêu đề vẫn là "Ví dụ". |
| lec13-s04-10 | Nêu phần đối xứng; lý do chứng minh; phản ví dụ | **Đã làm hai trong ba** | Có "ℓ b_s: 100·400 = 400·100 = 40 000" và "⌈x⌉ ≥ x, b_r ≤ b_s": tốt. Còn thiếu phản ví dụ cho điều kiện chia hết. |
| lec13-s04-11 | Câu (c) với θ bất đẳng thức | **Chưa làm** | |

**Tóm lại:** lần này đã làm ba trong năm ưu tiên lớn: hình phi ví dụ, phần đối xứng ở s04-10, chuỗi lượt quét ở s04-03. Cả ba đều đúng hướng nhưng còn dở dang ở phần chữ. Khung cải tiến (s04-09/10), đánh giá đủ (s04-08) và cài đặt thật (s04-06) chưa được động tới.

---

## Đối chiếu trình tự NT-DSFA-14 (mọi chỗ lệch)

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán | lec13-s04-01 | **Đạt.** Vấn đề 5 000 lượt quét nay đã ở đầu mạch. **Lệch nhỏ:** câu vấn đề lặp lại ở s04-03. |
| Ví dụ | lec13-s04-02 (dùng lại r, s của lec13-s01-09) | Đạt về vị trí, dù đứng sau bảng tính chất. **Thiếu** ví dụ với θ khác so bằng, trong khi mạch khẳng định "mọi θ". |
| Ứng dụng | lec13-s01-11 | Đúng quy tắc. **Lệch:** gạch MySQL ở lec13-s04-06 nêu lại ứng dụng trong mạch 4, kèm mốc "trước 8.0.20" không giải thích. |
| Tính chất (có chứng minh) | lec13-s04-01, s04-02 | **Lệch:** lý lẽ của Mệnh đề mang nhãn "Trực quan", không phải "Chứng minh", và không dẫn lại "θ chỉ xét hai bản ghi". |
| Ý tưởng | lec13-s04-03 | Đạt. **Thiếu** hình cho nhóm nhiều khối, tức chính ý "M − 2" trong tiêu đề trang. |
| Mã giả có hàm con tên riêng | lec13-s04-04 | Đạt: NẠP-NHÓM và GHÉP-KHỐI được gọi lại. Tham số j của NẠP-NHÓM thừa. |
| Chạy tay ngay sau, hiện dần | lec13-s04-05 | **Đạt tốt.** Đây là trang duy nhất có lượt bấm, đúng quy tắc không `fragment`. |
| Cài đặt | lec13-s04-06 | **Lệch:** gạch 2 là chi phí (2ℓ), gạch 3 là ứng dụng. Thiếu các điểm cài đặt thật. |
| Đánh giá: bất biến | lec13-s04-07 | Có, và nay có hình phi ví dụ. Chưa chỉ ra bất biến vỡ ở đâu trong hình. |
| Đánh giá: thời gian, bộ nhớ, ba trường hợp | lec13-s04-08 | **Thiếu:** bộ nhớ chỉ ngầm ở ngoặc s04-03; không có xấu nhất, trung bình, số phép so θ. "Tốt nhất" đã có tên. |
| Cải tiến (vòng rút gọn: ý tưởng, mã giả, độ phức tạp) | lec13-s04-09, s04-10 | **Lệch:** đặt tên "Ví dụ"; có độ phức tạp (bảng, Hệ quả), nhưng ý tưởng không thành câu riêng và **không có mã giả**. |
| Bài tập cuối mạch | lec13-s04-11 | Đạt về vị trí. **Vấn đề:** đáp án 13.4 nằm sẵn ở hàng "tốt nhất: b_r ≤ M − 2 (M ≥ 102): 500 · 2" trên s04-08 (và lec13-s01-10). Cả (a) đọc mỗi bảng một lần lẫn (b) bộ nhớ b_r + 2 đều đọc được ngay trên đó. |

---

## Góp ý theo trang

**Ngân sách trang:** không đề xuất nào dưới đây thêm trang, vì các trang s04-06, s04-08, s04-09, s04-11 đều còn nửa dưới trống.
- **Khuyến nghị:** gộp lec13-s04-01 vào lec13-s04-02 (đặt hai dòng tính chất ngay trên "Mệnh đề"). Việc này bỏ được câu vấn đề lặp ở s04-03, trả lại một trang trong trần 72.
- Nếu tác giả muốn có trang riêng cho mã giả cải tiến, đó là trang được dùng lại.

### lec13-s04-01
- Nếu chưa gộp: thêm tiêu đề cột "Tính chất | Hệ quả cho thuật toán".
- Đổi "khối s ghép cả nhóm r đã nạp" thành "một khối s đã đọc ghép được với *mọi* bản ghi r đang ở bộ nhớ". Câu này dùng được ngay mà không cần chữ "nhóm".

### lec13-s04-02
- Sửa nhãn cạnh B₁ thành **"M = 4: nhóm M − 2 = 2 khối"**. Một nhãn là đủ chặn chuyện cỡ nhóm 2 → 1 → 2.
- Đổi "Trực quan." thành **"Chứng minh."** và mở đầu bằng: "θ chỉ xét hai bản ghi, nên ô (j, k) chỉ cần B_j và C_k; nhóm rời nhau phủ r, khối rời nhau phủ s: mỗi cặp ở đúng một ô."

### lec13-s04-03
- Bỏ dòng đầu "Vòng lặp lồng, M = 3: quét s 5 000 lần" vì đã ở s04-01.
- Ghi chú thích ngay trên mũi tên của chuỗi: **"5 000 —÷50 bản ghi/khối→ 100 —⌈÷18⌉, M − 2 = 18→ 6"**.
- Thêm nhãn cạnh hàng trên: "sinh viên: b_r = 100 khối × 50 bản ghi".
- Hình: thêm hàng thứ ba thu nhỏ **"theo khối, M = 20"**:
  - một khung dài gồm 18 ô khối viền đậm, nhãn "nhóm: 18 khối";
  - tiếp theo là ô ra, ô đệm `s`;
  - nhãn mòng két "quét s: 6 lần".
  - Hàng này nằm vừa chỗ của dòng "Vòng lặp lồng…" đã bỏ.
- Có hàng này, sinh viên *thấy* được hai bước lợi của chuỗi: theo khối, rồi theo nhóm.

### lec13-s04-04
- Đổi NẠP-NHÓM(r, j) thành NẠP-NHÓM(r): hàm đọc "khối kế tiếp" nên không dùng j.

### lec13-s04-05 (đã tốt)
- Tô số 2 trong "2·3 + 4" và "2·2" bằng màu ℓ.
- Ở lượt bấm cuối thêm "= ℓ·b_s + b_r; 2ℓ". Mục này nằm trong ví dụ chạy tay nên được phép hiện theo lượt bấm.

### lec13-s04-06: viết lại thành cài đặt thật
1. Nhóm cuối có thể dưới M − 2 khối (giữ).
2. "Mỗi nhóm phải định vị về C₁, không quét tiếp từ chỗ nhóm trước dừng (xem phi ví dụ s04-07)." Bỏ "2ℓ" vì đó là chi phí, đã có ở s04-08.
3. "`s` lưu liền: một lượt quét chỉ một lần định vị (nhãn +0 ở s04-05)."
4. "Quét `s` xuôi rồi ngược xen kẽ: khối cuối còn trong đệm, bớt ℓ − 1 lần truyền." Kiểm số: M = 3 thì 40 100 → 40 001.
5. Khối ra (giữ).

Bỏ gạch MySQL, vì ứng dụng đã có ở lec13-s01-11. Nếu muốn giữ thì viết dạng tham số cài đặt "`join_buffer_size` ≈ cỡ nhóm" và bỏ "trước 8.0.20".

### lec13-s04-07 (ưu tiên 1: hoàn tất phần chữ cho hình mới)
- **Sửa dòng tiêu đề của phi ví dụ:** "Sai: chỉ đọc `s` một lượt, chia cho hai nhóm (đúng khi chỉ có một nhóm, s04-04)."
- **Thêm dải thời gian** ngay trên lưới, cùng ngôn ngữ với dải bộ nhớ ở s04-05:
  - ba ô liên tiếp ghi "bộ nhớ: nhóm 1 · đệm: C₁ | nhóm 2 · đệm: C₂ | nhóm 2 · đệm: C₃";
  - mỗi ô có mũi tên xuống đúng ô "đã xét" tương ứng.
  - Sinh viên thấy ngay: mỗi khối `s` chỉ gặp nhóm đang nằm trong bộ nhớ lúc nó được đọc.
- **Nối với bất biến:** cạnh ô "mất" thêm nhãn "sau nhóm 1: bất biến vỡ, thiếu B₁ ⋈ C₂".
- **Phương án khác, đơn giản hơn và gắn với một dòng mã giả:** vẽ lỗi "bỏ dòng *định vị tới khối đầu của s*".
  - Hàng B₁ có cả ba ô "đã xét"; hàng B₂ có cả ba ô "bỏ sót" vì `s` đã hết; m5B khoanh "mất".
  - Lỗi này khớp trực tiếp với gạch 2 mới của s04-06.
- **Dòng duy trì:** viết "mọi k: các ô (j, 1..b_s) hợp thành B_j ⋈θ s (Mệnh đề, s04-02)".

### lec13-s04-08
Thay câu "Trực quan" (đang lặp tiêu đề s04-03) bằng ba dòng:
- "**Bộ nhớ:** M = (M − 2) nhóm + 1 đệm s + 1 ra. **Tốt nhất:** b_r ≤ M − 2 (hàng 3). **Xấu nhất:** M = 3 (hàng 2). **Trung bình:** như nhau, vì chi phí I/O không phụ thuộc giá trị khóa hay số cặp khớp."
- "**Phép so θ:** vẫn n_r·n_s = 5·10⁷; chỉ I/O giảm."
- "ms = 0,1·truyền + 4·định vị (lec13-s01-02)."

Dòng thứ hai chặn một hiểu lầm rất dễ gặp: tưởng kết nối theo khối giảm cả số phép so.

### lec13-s04-09 → s04-10: cải tiến vòng rút gọn, không thêm trang

**lec13-s04-09:**
- Đổi tiêu đề thành **"Cải tiến: chọn quan hệ ngoài, câu hỏi"**.
- Thêm câu ý tưởng: "ℓ phụ thuộc bảng ngoài: tính chi phí cả hai vai, chạy vai rẻ hơn."
- Thêm mã giả ngắn vào nửa dưới đang trống; mã giả không lộ đáp án:
  ```
  CHỌN-NGOÀI-THEO-KHỐI(r, s, θ, M)
    nếu CHI-PHÍ(r, s, M) ≤ CHI-PHÍ(s, r, M):
      KẾT-NỐI-THEO-KHỐI(r, s, θ, M)
    ngược lại: KẾT-NỐI-THEO-KHỐI(s, r, θ đảo vai, M)
  ```

**lec13-s04-10:**
- Thêm phản ví dụ, lấy **ngay ví dụ nhỏ s04-05** nên sinh viên đã quen số:
  - "s ngoài (3 khối, nhỏ hơn): ⌈3/2⌉·4 + 3 = 11 lần truyền > 10 khi r ngoài, vì 2 không chia hết 3."
  - Hình thức: một dòng chữ, không cần hình.
  - Dòng này trả lời câu "vì sao cần điều kiện chia hết". Nó cũng chuẩn bị cho câu "phần làm tròn quyết định" ở lec13-s07-07.
- Ghi chú ở chứng minh: "chia hết: vế trái không cần trần".
- Nói rõ hai dòng M = 20 nằm ngoài phạm vi Hệ quả nhưng vẫn cho cùng kết luận.
- Tô 40 000 cùng một màu ở cả hai dòng M = 3 của bảng.

### lec13-s04-11
Giữ 13.4 nhưng thêm câu (c), vì (a), (b) đã có đáp án ở hàng 3 của s04-08:
- **Đề:** "Chạy KẾT-NỐI-THEO-KHỐI trên r, s của s04-02 với θ: r.A < s.A (thứ tự chữ cái). Ghi số cặp khớp vào từng ô."
- **Đáp án:** hàng B₁ là 1 | 4 | 4, hàng B₂ là 0 | 0 | 1, tổng 10.
- **Vì sao nên thêm:**
  - đây là lượt chạy duy nhất với θ khác so bằng, chứng thực "mọi θ";
  - nó cho thấy thuật toán không đổi, chỉ phép thử trong GHÉP-KHỐI đổi;
  - nó chuẩn bị cho câu r.A < s.B ở lec13-s06-05.

---

## Thứ tự ưu tiên sửa

1. **lec13-s04-07:** câu chữ của phi ví dụ, dải thời gian "khối nào gặp nhóm nào", nối với bất biến.
2. **lec13-s04-09/10:** đóng khung thành cải tiến, có ý tưởng và mã giả; phản ví dụ chia hết lấy từ ví dụ s04-05.
3. **lec13-s04-03:** chú thích ÷50, ⌈÷18⌉, b_r = 100; hàng hình M = 20 (nhóm 18 khối).
4. **lec13-s04-08:** bộ nhớ, ba trường hợp, số phép so θ, công thức ms.
5. **lec13-s04-02:** nhãn M = 4; đổi "Trực quan" thành "Chứng minh".
6. **lec13-s04-06:** cài đặt thật; bỏ hoặc viết lại gạch MySQL.
7. **lec13-s04-11:** câu (c) với θ là <.
8. **lec13-s04-01:** gộp vào s04-02; **s04-04, s04-05:** các chỉnh nhỏ.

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

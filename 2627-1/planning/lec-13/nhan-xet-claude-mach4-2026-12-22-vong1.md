# Nhận xét của Claude CLI (thay Codex): mạch 4 "Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `b114f16` cộng thay đổi chưa commit; 12 trang (lec13-s04-00, lec13-s04-01, lec13-s04-02, lec13-s04-03, lec13-s04-04, lec13-s04-05, lec13-s04-06, lec13-s04-07, lec13-s04-08, lec13-s04-09, lec13-s04-10, lec13-s04-11).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/4

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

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
# Mạch 4 (kết nối theo khối): đọc như sinh viên, đối chiếu trình tự NT-DSFA-14 và góp ý

Tôi đã đọc đủ 12 ảnh trong `trang/`, tệp `mach.md` và tệp `cac-mach-khac.md`. Tôi kiểm lại mọi số liệu trên trang: 35 cặp, 10 lần truyền và 4 lần định vị, các dòng 40 100/200/4 810, cả bảng chọn quan hệ ngoài ở lec13-s04-10. Mọi số đều đúng.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 1, kết nối vòng lặp lồng quét lại cả bảng `s` cho **mỗi bản ghi** của `r`. Với sinh viên làm ngoài và M = 3, bảng đăng ký học bị quét 5 000 lần. Phần này giữ nguyên tinh thần "xét mọi cặp", nên vẫn dùng được với **mọi điều kiện θ**. Điểm khác là `r` được nạp theo **nhóm M − 2 khối**, và mỗi nhóm chỉ quét `s` một lần, nên số lần quét giảm từ 5 000 xuống 100.

Mạch đi theo thứ tự: tính chất của bài toán, mệnh đề phân rã thành các ô, ý tưởng, mã giả, ví dụ chạy tay, cài đặt, tính đúng, chi phí, chọn quan hệ ngoài, bài tập.

*Ghi chú:* trang chiếu chỉ cho biết "quét 5 000 lần", không cho biết thời gian. Con số 220 410 ms của vòng lặp lồng phải đợi tới lec13-s04-08 mới xuất hiện. Ngay đầu mạch, sinh viên chưa thấy cái giá phải trả là bao nhiêu.

### 2. Các phương pháp

**a) Vòng lặp lồng (nhắc lại, lec13-s04-03, hàng trên của hình)**
- **Ý tưởng:** mỗi bản ghi của `r` quét toàn bộ `s`.
- **Các bước:** nạp một khối `r` vào bộ nhớ. Lấy bản ghi đầu tiên, đọc lần lượt từng khối `s` vào đệm, so bản ghi đó với từng bản ghi của `s`. Chuyển sang bản ghi kế tiếp và quét lại `s` từ đầu.
- **Nhược điểm:** số lần quét bằng số bản ghi của `r`.

**b) Kết nối theo khối (lec13-s04-03 → s04-05)**
- **Ý tưởng:** nạp một lúc M − 2 khối của `r`. Mỗi khối `s` đã nạp vào thì ghép luôn với **cả nhóm**, nên quét `s` một lần là đủ cho cả nhóm.
- **Các bước:**
  1. Chia `r` thành các nhóm, mỗi nhóm gồm tối đa M − 2 khối liền nhau.
  2. Với mỗi nhóm: nạp nhóm vào bộ nhớ, định vị về khối đầu của `s`.
  3. Đọc lần lượt từng khối của `s` vào đệm và so mọi bản ghi trong nhóm với mọi bản ghi trong khối đó. Cặp nào khớp thì ghi vào khối ra; khối ra đầy thì chuyển đi.
  4. Hết `s` thì nạp nhóm tiếp theo.
  5. Bộ nhớ dùng như sau: M − 2 khối cho nhóm, 1 khối đệm `s`, 1 khối ra.
- **Vì sao giải được vấn đề:** lưới ở lec13-s04-02 cho thấy mỗi cặp (bản ghi r, bản ghi s) nằm trong đúng một ô (nhóm, khối). Thuật toán đi qua mọi ô đúng một lần, nên không mất cặp nào và cũng không lặp cặp nào.
- **Khác vòng lặp lồng ở đâu:** quét `s` một lần cho mỗi **nhóm**, thay vì một lần cho mỗi **bản ghi**. Số lần so sánh vẫn như cũ.
- **Không rút ra được từ trang chiếu:**
  - **Vì sao là "M − 2" với M tổng quát** (lec13-s04-03). Hình chỉ vẽ M = 3, khi đó nhóm chỉ có 1 khối. Sinh viên dễ hiểu nhầm rằng kết nối theo khối chỉ là "mỗi khối quét s một lần" và không thấy được lợi ích khi nhóm lớn.
  - **Trạng thái bộ nhớ trong ví dụ** (lec13-s04-05). Trang không vẽ ô nào đang chứa gì. Sinh viên không đối chiếu được "M = 4" với 2 ô nhóm + 1 đệm `s` + 1 ô ra.
  - **Vì sao bộ đếm nhảy như vậy** (lec13-s04-05). Sau ô đầu tiên bộ đếm là 3 · 2, nhưng trang không nói 3 = 2 khối nhóm + 1 khối C₁, và 2 = 1 lần định vị nạp nhóm + 1 lần định vị về C₁.
  - **Ý nghĩa của "khối s ghép cả nhóm r" và "g(A)"** (lec13-s04-01). Ký hiệu g chưa được định nghĩa ở đâu trước đó.

**c) Chọn quan hệ ngoài (lec13-s04-09, s04-10)**
- **Ý tưởng:** chọn quan hệ ít khối hơn làm quan hệ ngoài, vì số lần quét `s` bằng số nhóm của quan hệ ngoài.
- **Các bước:** tính số nhóm, số lần truyền và số lần định vị cho cả hai cách, rồi so sánh.
- **Khác vòng lặp lồng:** với vòng lặp lồng, đăng ký học làm ngoài nhanh hơn (141 640 so với 220 410 ms). Với kết nối theo khối thì ngược lại. Đây là một cái bẫy hay.
- **Không rút ra được từ trang chiếu (lec13-s04-10):**
  - Vì sao Hệ quả cần điều kiện "M − 2 chia hết b_r".
  - Chữ b_r trong Hệ quả là của quan hệ nào: quan hệ ngoài hay quan hệ nhỏ hơn?
  - Ví dụ M = 20 (18 không chia hết 100) vẫn cho quan hệ nhỏ thắng, nên sinh viên không hiểu điều kiện chặn điều gì.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời |
|---|---|
| $r\bowtie_\theta s=\bigcup_{j,k} B_j\bowtie_\theta C_k$ (lec13-s04-02) | Kết quả kết nối bằng hợp các kết quả nhỏ, mỗi kết quả nhỏ ghép một nhóm $B_j$ của `r` với một khối $C_k$ của `s`. Các ô rời nhau và phủ hết mọi cặp, như lưới 6 ô có tổng 35 cặp. **Không rút ra được từ trang chiếu (lec13-s04-02):** chỉ số $j\le\ell$ dùng ký hiệu ℓ, mà ℓ tới lec13-s04-03 mới được định nghĩa. $B_j$ có bao nhiêu khối, liên quan gì tới M, trang cũng không nói (trang này không nêu M). Hai nhóm cũng không được nói là tạo thành một **phân hoạch** của `r`. |
| $\ell=\lceil b_r/(M-2)\rceil$ (lec13-s04-03) | ℓ là số nhóm, cũng chính là số lần quét `s`. Mẫu số là số khối dành cho nhóm sau khi trừ 1 khối đệm `s` và 1 khối ra. Lấy trần vì nhóm cuối có thể thiếu, nhưng điều này lec13-s04-06 mới nói. Muốn kiểm "M = 3: ℓ = 100", sinh viên phải nhớ b_r = 100 từ mạch 1 (lec13-s01-05). |
| Truyền $\ell\,b_s+b_r$; định vị $2\ell$ (lec13-s04-08) | (1) ℓ lần quét, mỗi lần đọc đủ $b_s$ khối. (2) Mỗi khối `r` chỉ đọc một lần. Định vị: mỗi nhóm 1 lần để nạp nhóm và 1 lần để về đầu `s`. Phần này kể lại được. **Trang không nói** công thức bỏ qua lần ghi kết quả. |
| $2\cdot3+4=10$; $2\cdot2=4$ (lec13-s04-05) | 2 nhóm × 3 khối `s`, cộng 4 khối `r`. **Không rút ra được từ trang chiếu (lec13-s04-05):** số "4" là $b_r$. `r` có 7 bản ghi, 2 bản ghi mỗi khối nên có 4 khối, nhưng hình vẽ nhóm thành dãy bản ghi rời chứ không chia khối, và nhóm 2 thực ra là [f7, m5][q6]. |
| Hệ quả: "M − 2 chia hết b_r thì quan hệ ít khối làm ngoài" (lec13-s04-10) | **Không rút ra được từ trang chiếu.** Trang không có chứng minh, cũng không có phản ví dụ cho trường hợp không chia hết. |

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán | lec13-s04-01 (chỉ một dòng "Nhắc lại") | **Lệch nhẹ.** Không có trang bài toán riêng của mạch. Điều mạch này cần giải là "giảm số lần quét `s` mà vẫn đúng với mọi θ", nhưng câu đó chỉ xuất hiện gián tiếp ở dòng đầu lec13-s04-03. |
| Ví dụ | — | **Thiếu.** Mạch không đặt lại ví dụ trước phần tính chất. Ví dụ `r`, `s` nhỏ mượn từ lec13-s01-09 và chỉ xuất hiện lồng trong mệnh đề ở lec13-s04-02. Cả mạch tuyên bố dùng được với "mọi θ" nhưng **mọi ví dụ đều là so bằng**, không có θ dạng bất đẳng thức nào. Bài tự kiểm tra ở lec13-s06-05 lại hỏi đúng $r.A<s.B$. |
| Ứng dụng thực tế | lec13-s04-06 (một gạch đầu dòng về MySQL) | **Sai vị trí và thiếu nội dung.** Ứng dụng nằm lẫn trong trang cài đặt. "join_buffer_size", "trước 8.0.20" và chuyện gì xảy ra sau 8.0.20 đều không được giải thích. |
| Tính chất (có chứng minh) | lec13-s04-01, s04-02 | **Lệch.** Dòng 3 của lec13-s04-01 (so bằng, $g(A)$) không dùng trong mạch này mà thuộc mạch 5, và ký hiệu g chưa được định nghĩa. Mệnh đề ở lec13-s04-02 chỉ có câu "Trực quan" và hình, không có chứng minh hai dòng (các nhóm phân hoạch r, các khối phân hoạch s, θ chỉ phụ thuộc cặp bản ghi). |
| Ý tưởng | lec13-s04-03 | Đúng vị trí. Hình chỉ có trường hợp M = 3, nên ý "nhóm M − 2 khối" không hiện ra trong hình. |
| Mã giả có hàm con, gọi lại | lec13-s04-04 | **Đạt.** Có NẠP-NHÓM và GHÉP-KHỐI, đều được gọi lại. Lỗi nhỏ: dòng "▷ quét s" đứng riêng thành một dòng trống. Tham số j của NẠP-NHÓM không được dùng. |
| Ví dụ chạy tay ngay sau, hiện theo lượt bấm | lec13-s04-05 | **Đạt về vị trí** (7 lượt bấm, bộ đếm cập nhật). Còn thiếu trạng thái bộ nhớ và cách chia khối của `r`. |
| Cài đặt | lec13-s04-06 | **Lệch.** Gạch thứ 2 là chi phí, gạch thứ 3 là ứng dụng. Còn thiếu các điểm cài đặt thật: dùng khối ra và chuyển thẳng; quét `s` xuôi rồi ngược để tận dụng khối còn trong đệm; dựng bảng băm trên nhóm khi θ là so bằng; nhóm cuối thiếu khối thì NẠP-NHÓM "đọc tối đa". |
| Đánh giá: bất biến | lec13-s04-07 | Có. Bước "duy trì" chỉ ghi kết quả, không dẫn lại mệnh đề ở s04-02. Phi ví dụ thì không gọi tên lỗi (quên định vị về C₁) và không có hình. |
| Đánh giá: thời gian, bộ nhớ, tốt nhất/xấu nhất/trung bình | lec13-s04-08 | **Thiếu.** Không nói bộ nhớ (M khối = M − 2 + 1 + 1). Không có chi phí CPU ($n_r n_s$ phép so, không phụ thuộc dữ liệu). Không ghi rõ trường hợp tốt nhất ($b_r\le M-2$, tức M ≥ 102), xấu nhất (M = 3), và trường hợp trung bình trùng với hai trường hợp kia vì chi phí không phụ thuộc giá trị khóa. Tiêu đề cột "Sinh viên ngoài" dễ đọc nhầm thành tên một dòng. |
| Cải tiến (lặp lại vòng từ ý tưởng) | lec13-s04-09, s04-10 | **Lệch.** "Chọn quan hệ ngoài" là chọn tham số, không phải cải tiến thuật toán theo vòng ý tưởng → mã giả → độ phức tạp. Hệ quả không có chứng minh. Không có cải tiến nào cho thuật toán (quét xuôi ngược, băm trong nhóm, cầu nối sang dùng chỉ mục ở mạch 5). |
| Bài tập cuối mạch | lec13-s04-11 | Đạt. Nên thêm gợi ý nối với dòng "$b_r\le M-2$" ở s04-08. |

---

## Góp ý theo trang

**lec13-s04-01**
- Viết lại cột phải thành câu đầy đủ: "θ chỉ nhìn hai bản ghi, nên khi một khối s đã nằm trong bộ nhớ, ta ghép được nó với *mọi* bản ghi r đang có trong bộ nhớ".
- Bỏ dòng 3 (so bằng, $g(A)$), hoặc thay g bằng h và ghi "dùng ở mạch 5". Dòng này chưa định nghĩa và không phục vụ mạch.

**lec13-s04-02**
- Ghi rõ ngay trên trang: "$B_j$ là M − 2 khối liền nhau thứ j của r; $C_k$ là khối thứ k của s; ví dụ M = 4, mỗi khối 2 bản ghi".
- Thay $j\le\ell$ bằng "$j$ chạy qua các nhóm", hoặc định nghĩa ℓ tại đây.
- Thêm phần chứng minh: "các $B_j$ rời nhau, phủ r; các $C_k$ rời nhau, phủ s; θ chỉ phụ thuộc cặp, nên mỗi cặp nằm trong đúng một ô".
- Sửa lỗi dàn trang: chỉ số dưới dấu ∪ đang chồng lên dấu ngoặc nhọn.
- Trong lưới, vẽ vạch mảnh chia mỗi nhóm thành khối: B₁ = [a3, b1][d8, d13], B₂ = [f7, m5][q6].
- Hiện theo lượt bấm: lưới trống → chia nhóm → chia khối → chấm khớp.

**lec13-s04-03**
- Thêm hàng thứ ba "theo khối, M = 20": nhóm 18 khối tô đậm, mũi tên ghi "quét s: 6 lần".
- Đặt dấu ngoặc dưới ba ô bộ nhớ ghi "M − 2 (nhóm) + 1 (đệm s) + 1 (ra) = M".
- Đưa ngay vào trang con số thời gian: 220 410 ms → 4 810 ms → 298 ms.

**lec13-s04-04**
- Gắn chú thích "▷ quét s" vào dòng "với k ← 1..bₛ".
- Bỏ tham số j của NẠP-NHÓM, hoặc ghi "khối thứ (j − 1)(M − 2) + 1".

**lec13-s04-05**
- Thêm **dải bộ nhớ 4 ô** cập nhật theo từng lượt bấm: [a3 b1][d8 d13][đệm: aA bG][ra: a3A b1G], …
- Thêm chú thích cho mỗi bước nhảy của bộ đếm: "+2 nạp nhóm, +1 C₁ · +1 định vị nhóm, +1 về C₁", rồi "+1 C₂", …
- Ghi "$b_r$ = 4 (7 bản ghi, 2 bản ghi/khối), $b_s$ = 3" ngay dòng đầu, để công thức 2·3 + 4 tự giải thích.
- Thêm một lượt chạy với θ không phải so bằng, ví dụ $r.B > 7$ ghép với mọi `s`, hoặc so theo thứ tự chữ cái $r.A < s.A$. Mục đích là chứng minh bằng ví dụ rằng "mọi θ" là thật.

**lec13-s04-06**
- Chuyển gạch 2 sang trang chi phí, chuyển gạch 3 sang một trang ứng dụng.
- Thay bằng các điểm cài đặt thật:
  - NẠP-NHÓM đọc tối đa M − 2 khối, nên nhóm cuối ngắn hơn và ℓ lấy trần.
  - Khối ra đầy thì chuyển thẳng cho phép toán sau, không tính vào chi phí.
  - Quét `s` lần lượt xuôi rồi ngược, vì khối cuối còn trong đệm (bớt ℓ − 1 lần truyền).
  - Khi θ là so bằng, dựng bảng băm trên nhóm để giảm số phép so.

**lec13-s04-07**
- Bước "duy trì": ghi "vòng k đi qua mọi khối của s; theo Mệnh đề, các ô $(j,k)$ cho đủ $B_j\bowtie_\theta s$".
- Thêm hình cho phi ví dụ: lại lưới 2 × 3, chỉ tô các ô (1, C₁), (2, C₂), (2, C₃), gạch chéo ô (1, C₂) và ghi "mất d8N, d13N". Gọi tên lỗi: "không định vị về C₁, nhóm 2 quét tiếp từ chỗ nhóm 1 dừng".

**lec13-s04-08**
- Đổi tiêu đề cột đầu thành "Cách (sinh viên ngoài)".
- Thêm các dòng sau:
  - **Bộ nhớ:** M khối.
  - **CPU:** $n_r n_s$ = 5·10⁷ phép so θ, mọi trường hợp.
  - **Tốt nhất:** $b_r\le M-2$ (M ≥ 102), 500 lần truyền.
  - **Xấu nhất:** M = 3.
  - **Trung bình = tốt nhất = xấu nhất ở cùng M**, vì chi phí không phụ thuộc giá trị khóa.
- Thêm ba thanh ngang cùng tỉ lệ (truyền/định vị) như ở lec13-s01-08 và s02-11, có thể dùng trục logarit, với các nhãn 220 410 / 4 810 / 58 ms.

**lec13-s04-10**
- Ghi rõ Hệ quả là về **quan hệ ít khối hơn** $r$ với $(M-2)\mid b_r$.
- Thêm chứng minh hai dòng: $\frac{b_rb_s}{M-2}+b_r \le \lceil\frac{b_s}{M-2}\rceil b_r+b_s$, và số định vị cũng không lớn hơn.
- Thêm phản ví dụ cho trường hợp không chia hết: $b_r=3$, $b_s=4$, $M=4$. Khi đó r ngoài tốn 2·4 + 3 = 11 lần truyền, s ngoài tốn 2·3 + 4 = 10, nên quan hệ lớn hơn lại thắng.
- Thêm đồ thị ms theo M (3…102) cho hai cách chọn quan hệ ngoài.

**lec13-s04-11**
- Gợi ý (hiện ở lượt bấm sau): "xem dòng $b_r\le M-2$ ở lec13-s04-08: cần bao nhiêu khối để quét mỗi bảng một lần?"

---

## Trang mới đề xuất

1. **"Ứng dụng: kết nối theo khối trong hệ thống thật"** (đặt sau lec13-s04-01). Bảng ba cột Hệ thống | Khi nào dùng | Vai trò của nhóm M − 2 khối:
   - MySQL đến 8.0.19: Block Nested-Loop, bộ đệm `join_buffer_size` chính là "nhóm".
   - MySQL từ 8.0.20: thay bằng kết nối băm, cả khi không có điều kiện so bằng; bộ đệm kết nối chứa bảng băm.
   - Spark SQL: BroadcastNestedLoopJoin cho kết nối có điều kiện không phải so bằng.
   - PostgreSQL: Nested Loop với nút Materialize.

   Một câu kết luận: "θ không phải so bằng, không có chỉ mục thì bộ tối ưu chỉ còn họ vòng lặp lồng".
2. **"Cải tiến (vòng rút gọn): ghép nhóm bằng bảng băm"** (sau lec13-s04-10).
   - **Ý tưởng:** khi θ là so bằng, NẠP-NHÓM dựng bảng băm trên $B_j$.
   - **Mã giả:** GHÉP-KHỐI chỉ tra mỗi $t_s$ vào bảng băm thay vì so với mọi $t_r$.
   - **Độ phức tạp:** I/O không đổi, CPU giảm từ $|B_j|\cdot|C_k|$ xuống khoảng $|C_k|$ lần tra.
   - Nối sang MySQL 8.0.20 và sang kết nối băm ở mạch 5.

   Có thể thêm dòng "quét s xuôi ngược: bớt ℓ − 1 lần truyền".

---

## Thứ tự ưu tiên sửa

1. **lec13-s04-05:** thêm dải bộ nhớ, chú thích các bước nhảy của bộ đếm và cách chia khối của `r`. Đây là chỗ chặn khả năng "kể lại cách thuật toán chạy".
2. **lec13-s04-03:** thêm hàng M = 20 và dấu ngoặc giải thích M − 2.
3. **lec13-s04-02:** định nghĩa $B_j$, $C_k$, ℓ ngay trên trang và thêm chứng minh phân hoạch.
4. **lec13-s04-10:** sửa phát biểu Hệ quả, thêm chứng minh và phản ví dụ.
5. Thêm trang ứng dụng và trang cải tiến; tách lec13-s04-06 thành cài đặt thật.
6. **lec13-s04-08:** bổ sung bộ nhớ, CPU, tốt nhất/xấu nhất và thanh so sánh.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

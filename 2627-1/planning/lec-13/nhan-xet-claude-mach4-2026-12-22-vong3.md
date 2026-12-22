# Nhận xét của Claude CLI (thay Codex): mạch 4 "Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `6c19c1e`; 12 trang (lec13-s04-00, lec13-s04-01, lec13-s04-02, lec13-s04-03, lec13-s04-04, lec13-s04-05, lec13-s04-06, lec13-s04-07, lec13-s04-08, lec13-s04-09, lec13-s04-10, lec13-s04-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Mạch 4 (kết nối theo khối), bản sau chỉnh sửa lần hai: nhận xét

Tôi đã đọc 12 ảnh trong `trang/`, tệp `mach.md`, `nhan-xet-truoc.md`, và các mạch 1, 5, 6 trong `cac-mach-khac.md`. Tôi tính lại mọi số trên trang và không thấy số nào sai:
- **Lưới cặp:** 35 = 8+8+4+6+6+3.
- **Ví dụ nhỏ:** 2·3+4 = 10 lần truyền, 2·2 = 4 lần định vị. Bộ đếm sau từng bước là 3·2 → 4·2 → 5·2 → 8·4 → 9·4 → 10·4.
- **Bảng lec13-s04-08 và s04-10:**
  - 40 100 / 200 / 4 810;
  - 40 400 / 800 / 7 240;
  - ⌈100/18⌉ = 6 → 2 500 / 12 / 298;
  - ⌈400/18⌉ = 23 → 2 700 / 46 / 454;
  - 500 / 2 / 58.
- **Chứng minh Hệ quả:** hai bất đẳng thức đều đúng.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Ở mạch 1, vòng lặp lồng quét lại cả bảng `s` **cho từng bản ghi** của `r`. Với sinh viên làm bảng ngoài và M = 3, như vậy là 5 000 lượt quét và 220 410 ms. Phần này giữ cách "xét mọi cặp", nên vẫn chạy được với mọi điều kiện θ. Điểm khác là `r` được nạp theo **nhóm M − 2 khối**: một khối `s` đã đọc vào bộ nhớ thì ghép luôn với cả nhóm. Nhờ vậy mỗi nhóm chỉ quét `s` một lần.

Mạch đi theo thứ tự: tính chất → mệnh đề chia lưới cặp thành ô → ý tưởng → mã giả → chạy tay → cài đặt → tính đúng → chi phí → chọn quan hệ ngoài → bài tập.

### 2. Các phương pháp

**a) Vòng lặp lồng (nhắc lại, hàng trên hình lec13-s04-03)**
- **Ý tưởng:** mỗi bản ghi `r` quét toàn bộ `s`.
- **Các bước:** bộ nhớ có 3 ô (khối `r`, ra, đệm `s`). Lấy một bản ghi (ô tô đậm), đọc lần lượt 400 khối `s` vào đệm và so từng cặp. Xong thì sang bản ghi kế tiếp và quét lại từ đầu.
- **Kể lại được.**

**b) Kết nối theo khối (lec13-s04-03 → s04-05)**
- **Ý tưởng:** cùng 3 ô bộ nhớ (tổng quát là M ô), nhưng một lượt quét `s` phục vụ *cả nhóm* khối của `r`, thay vì một bản ghi.
- **Các bước:**
  1. Chia `r` thành ℓ nhóm, mỗi nhóm tối đa M − 2 khối liền nhau.
  2. Với mỗi nhóm: định vị, đọc nhóm vào M − 2 ô, rồi định vị về khối đầu của `s`.
  3. Đọc lần lượt từng khối C_k vào ô đệm. So mọi bản ghi của nhóm với mọi bản ghi của C_k. Cặp thỏa θ thì ghi ra; ô ra đầy thì chuyển đi.
  4. Hết `s` thì sang nhóm sau.
- **Hình lec13-s04-05 giúp kể lại rất tốt.**
  - Cột trái vẽ mỗi nhóm thành hai ô khối [f7, m5][q6], khớp dải bộ nhớ bên dưới.
  - Mỗi hàng có một mũi tên "quét s".
  - Bộ đếm "truyền · định vị" có hai màu, nhãn bước "+1 · +0" cho thấy đọc khối kế tiếp của `s` không tốn định vị.
- **Vì sao đúng:** lưới ở lec13-s04-02 chia 35 cặp vào 6 ô. Mỗi cặp nằm trong đúng một ô, và thuật toán đi qua mỗi ô đúng một lần.
- **Khác vòng lặp lồng ở đâu:** đơn vị gây ra một lượt quét `s` đổi từ *bản ghi* sang *nhóm khối*.
- **Không rút ra được từ trang chiếu:**
  - *lec13-s04-03: lợi ích của nhóm nhiều khối.*
    - Hình chỉ có M = 3, nên "nhóm" chỉ là 1 khối. Dòng công thức có thêm "M = 20: ℓ = 6", nhưng không ghi b_r = 100 hay ⌈100/18⌉. Vì vậy sinh viên không tự kiểm được con số 6, và không thấy "nhóm 18 khối" nằm ở đâu trong hình.
    - Trang cũng không nói vì sao 5 000 giảm xuống đúng 100: lần giảm này bằng 50 bản ghi/khối (lec13-s01-05).
  - *lec13-s04-07: phi ví dụ.* Câu "Phi ví dụ (quét s một lần): nhóm 1 gặp C₁; nhóm 2 gặp C₂, C₃" không nói thuật toán sai đã làm gì.
    - Chữ "quét s một lần" lại trùng với trường hợp **đúng** ở lec13-s04-04 ("b_r ≤ M − 2: một nhóm, quét s một lần"). Sinh viên dễ hiểu ngược rằng quét `s` một lần là sai.
    - Sinh viên phải tự đoán ra kịch bản "đọc `s` một lần, chia các khối của `s` cho các nhóm".
  - *"Mọi θ" (lec13-s04-00, s04-01).* Mọi lượt chạy trong mạch đều dùng so bằng. Sinh viên chỉ tin "mọi θ" vì GHÉP-KHỐI gọi θ(t_r, t_s), chứ chưa thấy một lượt chạy nào với θ khác. Câu tự kiểm tra lec13-s06-05 lại hỏi đúng r.A < s.B.

**c) Chọn quan hệ ngoài (lec13-s04-09, s04-10)**
- **Ý tưởng:** bảng ngoài ít khối hơn thì có ít nhóm hơn, nên ít lần định vị hơn.
- **Các bước:** tính ℓ, số lần truyền và số lần định vị cho cả hai cách, rồi chọn cách nhanh hơn.
- **Cái bẫy hay:** với vòng lặp lồng, đăng ký học làm ngoài nhanh hơn. Với kết nối theo khối thì ngược lại.
- **Không rút ra được từ trang chiếu (lec13-s04-10):**
  - *Vì sao kết quả đảo chiều.* Trang không chỉ ra rằng 100·400 = 400·100, tức số hạng chính ℓ·b_s gần như đối xứng. Phần chênh lệch chỉ nằm ở b_r cộng thêm và ở 2ℓ lần định vị. Với vòng lặp lồng thì n_r·b_s không đối xứng.
  - *Vì sao Hệ quả cần "M − 2 chia hết b_r".* Hai dòng M = 20 trong bảng (18 không chia hết 100) không thuộc phạm vi Hệ quả, mà sinh viên làm ngoài vẫn thắng. Thiếu một phản ví dụ, sinh viên sẽ nghĩ điều kiện chia hết là thừa.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời |
|---|---|
| $r\bowtie_\theta s=\bigcup_j\bigcup_k B_j\bowtie_\theta C_k$ (lec13-s04-02) | Kết quả bằng hợp kết quả của các ô; mỗi ô ghép một nhóm của `r` với một khối của `s`. Nhóm rời nhau phủ `r`, khối rời nhau phủ `s`, nên mỗi cặp nằm trong đúng một ô. Vạch nét đứt cho thấy nhóm gồm 2 khối. **Không rút ra được từ trang chiếu (lec13-s04-02):** (i) "nhóm 2 khối" đến từ M = 4. Trang không ghi M, trong khi trang kế tiếp dùng M = 3 và trang sau nữa lại dùng M = 4. (ii) Vì sao được tách thành từng ô: θ chỉ xét hai bản ghi. Ý này có ở lec13-s04-01 nhưng không được dẫn lại. |
| $\ell=\lceil b_r/(M-2)\rceil$ (lec13-s04-03) | ℓ là số nhóm, cũng là số lượt quét `s` (cùng màu xanh mòng két với "quét s: 100 lần"). M − 2 là phần bộ nhớ còn lại sau ô ra và ô đệm; ngoặc dưới hình ghi (M − 2) + 1 + 1 = M. Lấy trần vì nhóm cuối có thể thiếu khối (lec13-s04-06). **Thiếu trên trang:** b_r = 100, cần để kiểm 100 và 6. |
| $2\cdot3+4=10$; $2\cdot2=4$ (lec13-s04-05) | 2 nhóm × 3 khối `s`, cộng 4 khối `r`; mỗi nhóm có 2 lần định vị (nạp nhóm, về C₁). Kể lại được. Số 2 ở đây là ℓ nhưng không tô màu ℓ như ở dòng đầu trang. |
| Truyền $\ell b_s+b_r$; định vị $2\ell$; cột ms (lec13-s04-08) | (1) ℓ lượt quét, mỗi lượt b_s khối; (2) mỗi khối `r` đọc một lần. Định vị: ℓ lần nạp, ℓ lần về đầu `s`. Kể lại được. Cột ms phải nhớ $t_T=0{,}1$, $t_S=4$ ms từ lec13-s01-02; trang không nhắc lại. |
| Bất biến (lec13-s04-07) | Sau nhóm j đã xuất đủ phần kết quả của các nhóm 1..j. Ba dòng khởi tạo / duy trì / kết thúc kể lại được. "Hàng j" là hàng của lưới, nhưng trang không ghi "theo Mệnh đề". |
| Chứng minh Hệ quả (lec13-s04-10) | Vế trái là chi phí khi `r` làm ngoài, vế phải khi `s` làm ngoài; bất đẳng thức thứ hai so số lần định vị. **Không rút ra được từ trang chiếu (lec13-s04-10):** vì sao bất đẳng thức đúng (⌈x⌉ ≥ x và b_r ≤ b_s), và điều kiện chia hết được dùng ở đâu (để vế trái không cần lấy trần). |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất trước | Hiện trạng | Đánh giá |
|---|---|---|---|
| lec13-s04-01 | Bỏ dòng g(A); đưa vấn đề 5 000 lượt quét lên đầu | **Chưa làm** | g vẫn chưa được định nghĩa; mạch 5 dùng h cho cùng ý. |
| lec13-s04-02 | Ghi "M = 4: nhóm M − 2 = 2 khối" | **Chưa làm** | Gây ra chuyện M đổi 4 → 3 → 4 qua ba trang (xem góp ý). |
| | Đổi "Trực quan." thành "Chứng minh.", dẫn lại tính chất θ | **Chưa làm** | |
| lec13-s04-03 | Thêm M = 20 | **Một phần** | Có "M = 20: ℓ = 6" trong dòng công thức, nhưng không có ⌈100/18⌉ hay b_r = 100, và hình vẫn chỉ có nhóm 1 khối. |
| | Nhãn dưới từng ô của ngoặc | Chưa làm | Nhỏ. |
| lec13-s04-04 | "chuyển khối ra cuối…" khớp GHÉP-KHỐI | **Đã làm** | Tốt. |
| | Bỏ tham số j thừa của NẠP-NHÓM | **Chưa làm** | |
| lec13-s04-05 | Vẽ nhóm thành hai ô khối | **Đã làm** | Tốt: khớp vạch khối ở s04-02 và dải bộ nhớ. |
| | Tách nhãn bước thành truyền · định vị | **Đã làm** | Tốt: hai màu khớp bộ đếm. "+1 · +0: C₂ liền" là bài học khối liền nhau của mạch 1. |
| lec13-s04-06 | Viết lại thành điểm cài đặt thật; xử lý gạch MySQL | **Một phần** | Thêm gạch "khối ra đầy: chuyển cho phép toán kế, không tính". MySQL "trước 8.0.20" vẫn không giải thích; chưa có quét xuôi/ngược và `s` lưu liền. |
| lec13-s04-07 | Gọi tên lỗi, vẽ hình phi ví dụ, dẫn Mệnh đề | **Chưa làm** | Ưu tiên số 1 của lần trước, vẫn y nguyên. |
| lec13-s04-08 | Ghi "(M ≥ 102)" | **Đã làm** | |
| | Bộ nhớ, CPU, tốt nhất / xấu nhất / trung bình | **Chưa làm** | Trang còn chỗ trống. |
| lec13-s04-09/10 | Đóng khung thành cải tiến, có mã giả | **Chưa làm** | Tiêu đề vẫn là "Ví dụ". |
| lec13-s04-10 | Giải thích vì sao đảo chiều; lý do cho chứng minh; phản ví dụ | **Chưa làm** | |
| lec13-s04-11 | Câu (c) với θ bất đẳng thức | **Chưa làm** | |

**Tóm lại:** lần sửa này tập trung vào lec13-s04-05 (rất tốt) và vài nhãn nhỏ ở s04-03, s04-04, s04-06, s04-08. Ba ưu tiên đầu của lần trước chưa được động tới:
- phi ví dụ ở s04-07;
- lời giải và chứng minh ở s04-10;
- khung cải tiến ở s04-09/10.

---

## Đối chiếu trình tự NT-DSFA-14 (mọi chỗ lệch)

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán | lec13-s04-01 ("Nhắc lại") | Đạt, vì bài toán thuộc mạch 1. **Lệch:** vấn đề cụ thể (5 000 lượt quét, 220 410 ms) chỉ xuất hiện ở lec13-s04-03, sau phần tính chất. |
| Ví dụ | lec13-s04-02 | Đạt về vị trí. **Thiếu** ví dụ θ khác so bằng, dù mạch khẳng định "mọi θ". |
| Ứng dụng | lec13-s01-11 | Đúng quy tắc. **Lệch:** gạch MySQL ở lec13-s04-06 là ứng dụng được nêu lại trong mạch 4, kèm mốc phiên bản không giải thích. |
| Tính chất (có chứng minh) | lec13-s04-01, s04-02 | **Lệch:** dòng 3 của s04-01 không dùng trong mạch này và g chưa được định nghĩa. Lý lẽ của Mệnh đề mang nhãn "Trực quan" chứ không phải "Chứng minh". |
| Ý tưởng | lec13-s04-03 | Đạt. Hình chưa cho thấy phần "M − 2". |
| Mã giả có hàm con tên riêng | lec13-s04-04 | Đạt: NẠP-NHÓM và GHÉP-KHỐI được gọi lại. Còn tham số j thừa; chữ chạm sát mép khung ("liền nhau", "▷ ghép khối"). |
| Chạy tay ngay sau, hiện dần | lec13-s04-05 | **Đạt tốt.** Đây là trang duy nhất dùng lượt bấm, đúng quy tắc. |
| Cài đặt | lec13-s04-06 | **Lệch:** gạch 2 là chi phí (2ℓ), gạch 3 là ứng dụng. Thiếu các điểm cài đặt thật (quét xuôi/ngược, `s` lưu liền). |
| Đánh giá: bất biến | lec13-s04-07 | Có, nhưng phi ví dụ khó hiểu và không có hình. |
| Đánh giá: thời gian, bộ nhớ, ba trường hợp | lec13-s04-08 | **Thiếu** bộ nhớ, số phép so θ và nhãn tốt nhất / xấu nhất / trung bình. Hàng "M ≥ 102" thực chất là trường hợp tốt nhất nhưng không gọi tên. |
| Cải tiến (vòng rút gọn) | lec13-s04-09, s04-10 | **Lệch:** đặt tên "Ví dụ"; có độ phức tạp (bảng, Hệ quả) nhưng **không có ý tưởng phát biểu thành lời và không có mã giả**. |
| Bài tập cuối mạch | lec13-s04-11 | Đạt về vị trí. **Vấn đề mới:** đáp án của 13.4 đã nằm sẵn ở hàng "b_r ≤ M − 2 (M ≥ 102): 500, 2" trên lec13-s04-08 (bộ nhớ b_r + 2 khối, đọc mỗi bảng một lần). Bài tập vì thế gần như không còn gì để tự nghĩ. |

---

## Góp ý theo trang

Không đề xuất nào dưới đây thêm trang; mọi nội dung mới đặt vào chỗ trống sẵn có. Nếu tác giả vẫn muốn có một trang riêng cho cải tiến, hãy gộp lec13-s04-01 vào đầu lec13-s04-02 (xem mục s04-01) để giữ trần 72 trang.

**lec13-s04-01**
- Bỏ dòng 3 (so bằng, g(A)). Mạch 5 tự nêu lại bằng h ở lec13-s05-10.
- Thay vào đó một dòng nêu vấn đề, ngay dưới "Nhắc lại": "Vòng lặp lồng, M = 3, sinh viên ngoài: quét `s` 5 000 lần, 220 410 ms (lec13-s01-10)."
- Nếu cần một trang trống: chuyển hai dòng tính chất còn lại lên đầu lec13-s04-02, ngay trên "Mệnh đề", rồi bỏ trang này.

**lec13-s04-02**
- Sửa nhãn cạnh B₁ thành "M = 4: nhóm M − 2 = 2 khối". Hiện M nhảy 4 (ngầm) → 3 → 4 qua ba trang; một nhãn là đủ để sinh viên không lạc.
- Đổi "Trực quan." thành "Chứng minh." và mở đầu bằng "θ chỉ xét hai bản ghi, nên ô (j, k) chỉ cần B_j và C_k; …".

**lec13-s04-03**
- Thay vế phải của dòng công thức bằng một chuỗi số lượt quét, đây là thông điệp trực quan nhất của cả mạch: **"quét s: 5 000 —÷50 (bản ghi/khối)→ 100 —÷18 (khối/nhóm, M = 20)→ 6"**, giữ màu mòng két cho các số lượt quét. Như vậy sinh viên thấy hai bước lợi: theo khối, rồi theo nhóm.
- Ghi nhãn trên ô trái của hàng trên: "sinh viên: b_r = 100 khối, 50 bản ghi/khối". Có số này, sinh viên tự kiểm được ℓ = 100 và ⌈100/18⌉ = 6.

**lec13-s04-04**
- Đổi NẠP-NHÓM(r, j) thành NẠP-NHÓM(r): hàm đọc "khối kế tiếp" nên không dùng j.
- Thu hẹp chữ hoặc nới khung để "liền nhau" và "▷ ghép khối" không chạm mép.

**lec13-s04-05** (đã tốt; hai chỉnh nhỏ)
- Tô số 2 trong "2·3 + 4" và "2·2" bằng màu ℓ (mòng két). Đây là cầu nối màu sang công thức ℓ·b_s + b_r ở s04-08.
- Ở lượt bấm cuối có thể ghi thêm "= ℓ·b_s + b_r". Mục này nằm trong ví dụ chạy tay nên được phép hiện theo lượt bấm.

**lec13-s04-06**: viết lại 4 gạch thành cài đặt thật.
1. Nhóm cuối có thể dưới M − 2 khối (giữ).
2. "Mỗi nhóm định vị lại về C₁; không quét tiếp từ chỗ nhóm trước dừng." Bỏ "2ℓ lần định vị" vì đó là chi phí, đã có ở s04-08. Gạch này dẫn sang phi ví dụ.
3. "`s` lưu liền nhau: một lượt quét chỉ 1 lần định vị (nhãn +0 ở s04-05)."
4. "Quét `s` xuôi rồi ngược xen kẽ: khối cuối còn trong đệm, bớt ℓ − 1 lần truyền." Kiểm số: M = 3 thì 40 100 → 40 001.
5. Khối ra (giữ).

Gạch MySQL: bỏ, vì ứng dụng đã có ở lec13-s01-11. Nếu giữ thì viết thành tham số cài đặt "`join_buffer_size` = kích thước nhóm" và bỏ "trước 8.0.20".

**lec13-s04-07** (ưu tiên 1, chưa làm từ lần trước)
- Viết lại phi ví dụ: "Sai: đọc `s` **một lần cho cả hai nhóm**. Khối `s` chỉ gặp nhóm đang ở bộ nhớ: nhóm 1 gặp C₁, nhóm 2 gặp C₂, C₃ → mất d8N, d13N." Thêm "(đúng khi chỉ có một nhóm, s04-04)" để gỡ mâu thuẫn với trường hợp biên.
- Thêm hình vào nửa dưới đang trống: lưới 2 × 3 thu nhỏ từ s04-02/s04-05.
  - Ô (1, C₁), (2, C₂), (2, C₃) nền xanh nhạt, nhãn "đã xét".
  - Ô (1, C₂), (1, C₃), (2, C₁) gạch chéo xám, nhãn "bỏ sót".
  - Hai chấm d8–dN, d13–dN trong ô (1, C₂) khoanh đỏ, nhãn "mất".
  - Bên cạnh, nhắc lại hai mũi tên "quét s" của s04-05 với chú thích "đúng: mỗi nhóm một lượt quét trọn".
- Bước duy trì: tách thành hai tầng, khớp hai vòng lặp. Vòng trong: "sau C_k, đã xuất B_j ⋈θ (C₁ ∪ … ∪ C_k)". Vòng ngoài: "k = b_s: đủ B_j ⋈θ s, theo Mệnh đề không trùng".

**lec13-s04-08**: thêm hai dòng vào chỗ trống dưới bảng, thay câu "Trực quan" đang lặp lại tiêu đề s04-03.
- "Bộ nhớ: M = (M − 2) + 1 + 1. **Tốt nhất:** b_r ≤ M − 2 (hàng 3). **Xấu nhất:** M = 3. **Trung bình:** như nhau, vì chi phí không phụ thuộc giá trị khóa."
- "Phép so θ: vẫn n_r·n_s = 5·10⁷, chỉ I/O giảm. ms = 0,1·truyền + 4·định vị."

Dòng thứ hai trả lời một hiểu lầm sinh viên rất dễ mắc: tưởng kết nối theo khối cũng giảm cả số phép so.

**lec13-s04-09 → s04-10: cải tiến vòng rút gọn, không thêm trang**
- **lec13-s04-09:** đổi tiêu đề thành "Cải tiến: chọn quan hệ ngoài, câu hỏi". Thêm mã giả ngắn vào chỗ trống; mã giả không lộ đáp án:
  ```
  THEO-KHỐI-CHỌN-NGOÀI(r, s, θ, M)
    nếu CHI-PHÍ(r, s, M) ≤ CHI-PHÍ(s, r, M): KẾT-NỐI-THEO-KHỐI(r, s, θ, M)
    ngược lại: KẾT-NỐI-THEO-KHỐI(s, r, θ đảo vai, M)
  ```
- **lec13-s04-10:**
  - Viết lại lời giải: "**100·400 = 400·100**: phần quét `s` như nhau. Chênh lệch ở +b_r (100 so với 400) và 2ℓ định vị (200 so với 800, tức 800 so với 3 200 ms). Vòng lặp lồng ngược lại, vì n_r·b_s: 5 000·400 khác 10 000·100." Có thể tô 40 000 cùng một màu trong cả hai dòng M = 3 để sinh viên thấy ngay phần đối xứng.
  - Thêm lý do vào chứng minh: "chia hết: ℓ_r = b_r/(M − 2), không cần trần; so từng số hạng: ⌈x⌉ ≥ x, b_r ≤ b_s."
  - Thêm phản ví dụ vào dòng Hệ quả: "không chia hết có thể sai: b_r = 3, b_s = 4, M = 4 → r ngoài 2·4 + 3 = 11, s ngoài 2·3 + 4 = 10". Nói thêm rằng hai dòng M = 20 trong bảng nằm ngoài Hệ quả nhưng vẫn cho cùng kết luận.

**lec13-s04-11**
- Giữ 13.4, nhưng thêm câu (c) để vừa có thử thách vừa có lượt chạy θ khác so bằng: "Chạy KẾT-NỐI-THEO-KHỐI trên r, s của s04-02 với θ: r.A < s.A (thứ tự chữ cái). Ghi số cặp khớp vào từng ô."
- Đáp án: hàng B₁ có 1 | 4 | 4, hàng B₂ có 0 | 0 | 1, tổng 10. Câu này cho thấy thuật toán không đổi, chỉ phép thử trong GHÉP-KHỐI đổi. Nó cũng chuẩn bị cho câu r.A < s.B ở lec13-s06-05.

---

## Thứ tự ưu tiên sửa

1. **lec13-s04-07:** gọi tên lỗi, gỡ mâu thuẫn "quét s một lần", thêm lưới phi ví dụ.
2. **lec13-s04-10:** nêu phần đối xứng 100·400 = 400·100, thêm lý do cho chứng minh và phản ví dụ.
3. **lec13-s04-09/10:** đóng khung thành cải tiến, có mã giả.
4. **lec13-s04-03:** chuỗi 5 000 → 100 → 6 kèm ÷50, ÷18, và nhãn b_r = 100.
5. **lec13-s04-08:** bộ nhớ, ba trường hợp, số phép so θ, công thức ms.
6. **lec13-s04-06:** cài đặt thật; xử lý gạch MySQL.
7. **lec13-s04-02:** nhãn M = 4; đổi nhãn thành "Chứng minh".
8. **lec13-s04-01:** bỏ g(A), đưa vấn đề lên đầu trang.
9. **lec13-s04-11:** câu (c); **lec13-s04-04, s04-05:** các chỉnh nhỏ.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

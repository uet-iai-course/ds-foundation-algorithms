# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `b114f16` cộng thay đổi chưa commit; 8 trang (lec13-s06-00, lec13-s06-01, lec13-s06-02, lec13-s06-03, lec13-s06-04, lec13-s06-05, lec13-s06-06, lec13-s06-07).
- Điểm: Ý đồ của mạch 6,0; Hiểu trực quan thuật toán 4,5; Mạch dẫn dắt 5,5; Trực quan hóa 6,0; Liên kết ví dụ–toán 5,0; Cân bằng trực giác–chứng minh 5,5; Từ lý thuyết đến thuật toán 5,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/6

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec13-s06-00, lec13-s06-01, lec13-s06-02, lec13-s06-03, lec13-s06-04, lec13-s06-05, lec13-s06-06, lec13-s06-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 6 “Tổng kết” (Bài 13, 8 trang lec13-s06-00 → lec13-s06-07)

## Kể lại như sinh viên

*(Vai sinh viên học phần này lần đầu, chỉ dựa vào ảnh và chữ trên 8 trang.)*

### 1. Ý đồ của phần này

Phần này gom lại các thuật toán sắp xếp ngoài bộ nhớ và kết nối đã học, kèm giả thiết và công thức chi phí của từng thuật toán (lec13-s06-01, lec13-s06-02). Sau đó nó trả lời câu hỏi mở đầu: trên hai bảng mẫu, sắp và ghép tốn bao nhiêu thời gian, và cách nào thắng (lec13-s06-03). Cuối cùng là bài tập 13.6, câu hỏi tự kiểm tra, bài tập về nhà và tài liệu.

Trang lec13-s06-00 hứa “chọn thuật toán theo kích thước, bộ nhớ, chỉ mục và điều kiện kết nối”. Tôi không tìm được trang nào cho quy tắc chọn. Gặp một cặp bảng mới, tôi không biết hỏi gì trước, chọn gì sau. **Quy tắc chọn: không rút ra được từ trang chiếu (lec13-s06-00, lec13-s06-02, lec13-s06-03).**

### 2. Từng phương pháp

| Phương pháp | Điều tôi kể được từ trang | Chỗ hổng |
|---|---|---|
| Sắp xếp–trộn | Có số lượt $p$, mỗi khối “đọc ghi $2p+1$ lần” (lec13-s06-00). Biểu đồ: $M=3$ thì 17 lần, $M=25$ thì 3 lần (lec13-s06-03). | Thuật toán làm gì từng bước (tạo đoạn $M$ khối, trộn $M-1$ đường mỗi lượt) và vì sao số lượt có dạng log: **không rút ra được từ trang chiếu (lec13-s06-01)**. |
| Khối đệm | Mỗi đoạn có một lô $b_b$ khối, nên số đường trộn $K$ giảm. “Lô 5” chạy 5 lần nhưng nhanh hơn “$M=25$” chạy 3 lần (lec13-s06-03). | Vì sao nhiều lượt hơn mà lại nhanh hơn (mỗi lô chỉ một lần định vị): **không rút ra được (lec13-s06-03)**. Cũng không thấy nó khác bản gốc ở chỗ nào: đổi số lượt lấy số lần định vị. |
| Chọn thay thế | Biết kết quả: đoạn dài ít nhất $M$ khối, trung bình $2M$ khối. | Cách làm (heap, bản ghi nhỏ hơn thì để dành cho đoạn sau) và lợi ích (ít đoạn hơn, có thể bớt một lượt): **không rút ra được (lec13-s06-01)**. |
| Phân rã theo nhóm khối | Công thức là hợp các ô $B_j\bowtie C_k$, đúng với mọi $\theta$. | Nó là cơ sở của thuật toán nào: **không rút ra được** (trang không nối với dòng “theo khối” ở lec13-s06-02). |
| Phân hoạch băm | Cần so bằng và cùng hàm $h$. | Vì sao so bằng là bắt buộc, chẳng hạn với $r.A<s.B$ thì cặp khớp rơi vào hai phân hoạch khác nhau: **không rút ra được (lec13-s06-01)**. |
| Vòng lặp lồng | Chi phí $n_r b_s+b_r$. Tôi đoán được: mỗi bản ghi của $r$ quét cả $s$ một lần. | Không. |
| Theo khối | Có “quét $s$ $\ell$ lần” (lec13-s06-03) và công thức $\lceil b_r/(M-2)\rceil b_s$. Tôi đoán được: mỗi nhóm khối của $r$ quét $s$ một lần. | Vì sao là $M-2$, và vì sao nó thắng băm ở $M=3$ dù quét $s$ tới 100 lần: **không rút ra được (lec13-s06-02, lec13-s06-03)**. |
| Dùng chỉ mục | Cần chỉ mục trả lời được $\theta$. | $c_s$ là gì và khi nào nên dùng chỉ mục: **không rút ra được (lec13-s06-02)**. Biểu đồ lec13-s06-03 không có cột kết nối dùng chỉ mục. |
| Trộn | Cần so bằng, hai bảng đã sắp, “$G_s$ vừa”. | $G_s$ là gì; nhóm cùng giá trị được ghép ra sao: **không rút ra được (lec13-s06-02)**. Biểu đồ không có cột kết nối trộn. |
| Băm, băm lai | “Mỗi khối 3 lần” (lec13-s06-03). | Ba lần là những lần nào (đọc, ghi phân hoạch, đọc lại để dựng hoặc dò), “lai” giữ gì trong bộ nhớ, và vì sao có điều kiện $M$ cỡ $\sqrt{b_s b_b}$: **không rút ra được (lec13-s06-02)**. |

### 3. Từng công thức chính

- **$p=\lceil\log_{M-1}(b_r/M)\rceil$** (lec13-s06-01): $b_r/M$ là số đoạn ban đầu, $M-1$ là số đoạn trộn một lúc, $\log$ đếm số lần chia cho tới khi còn một đoạn. **Không rút ra được từ trang chiếu.** Trang không gọi tên thành phần nào.
- **$b_r(2p+1)$**: lec13-s06-00 có chữ “$2p+1$ lần đọc ghi”. Phần $+1$ đến từ đâu (lượt cuối chỉ đọc, không ghi) thì **không rút ra được**. Trên lec13-s06-03 có “17 lần” nhưng không ghi $p=8$, nên sinh viên không nối được 17 với $2\cdot8+1$.
- **$2\lceil b_r/M\rceil+b_r(2p-1)$** (định vị): **không rút ra được.** Trang không nói số hạng đầu thuộc bước tạo đoạn (khối liền nhau), số hạng sau thuộc các lượt trộn xen kẽ.
- **$K=\lfloor M/b_b\rfloor-1$**: kể được một phần (chia bộ nhớ thành lô, trừ một lô cho đầu ra). Nhưng $p$ của dòng này phải tính với $K$ thay cho $M-1$, và điều đó **không có trên trang (lec13-s06-01)**.
- **$\lceil b_r/(M-2)\rceil b_s+b_r$**: kể được: số nhóm nhân số khối của $s$, cộng một lần đọc $r$. Riêng “$-2$” (một khối đệm cho $s$, một khối ra) thì **không rút ra được (lec13-s06-02)**.
- **$b_r(t_T+t_S)+n_r c_s$**: $c_s$ chưa định nghĩa. Dòng này tính bằng ms trong khi tiêu đề cột ghi “truyền”. **Không rút ra được (lec13-s06-02).**
- **$\le3(b_r+b_s)+4n_h$**: số 3 kể được nhờ lec13-s06-03. Phần $4n_h$ (khối ghi dở của mỗi phân hoạch) và $n_h$ là gì thì **không rút ra được**.
- **$2(b_{r_0}+b_{s_0})$**: **không rút ra được.** Trang không nói phân hoạch 0 được giữ lại trong bộ nhớ.
- **$M$ cỡ $\sqrt{b_s b_b}$**: **không rút ra được**, và cũng không có ở mạch nào trước. Đây là kết quả mới xuất hiện ở trang tổng kết.

**Kết luận của mục này:** nếu chỉ nhìn mặt trang, sinh viên đọc được *tên* và *công thức*, nhưng không kể lại được *ý tưởng* hay *cách chạy* của thuật toán nào. Câu hỏi chính của mạch là “chọn thế nào” thì không có lời đáp trên trang.

---

## Vai trò của mạch trong bài

Mạch 1 (lec13-s01-05) đặt câu hỏi: bộ nhớ 3 hay 25 khối; sinh viên 100 khối, đăng ký học 400 khối; sắp hoặc ghép thì tốn bao nhiêu lần đọc ghi. Mục tiêu 5 (lec13-s01-03) là “chọn thuật toán kết nối theo kích thước, bộ nhớ, chỉ mục”. Mạch 6 phải khép hai vòng này lại.

Hiện mạch mới khép được một nửa. lec13-s06-03 trả lời câu hỏi mở đầu bằng số liệu, và đây là trang tốt nhất của mạch. Mục tiêu “chọn thuật toán” thì chưa có trang nào đáp.

## Đối chiếu trình tự NT-DSFA-14

Mạch tổng kết không cần đi đủ vòng cho từng thuật toán. Tuy vậy, “chọn thuật toán” chính là bài toán riêng của mạch này, nên vẫn cần có bài toán, ví dụ, ứng dụng, quy tắc (mã giả hoặc lưu đồ) và bài tập.

| Bước chuẩn | Hiện trạng | Lệch |
|---|---|---|
| Bài toán | Chỉ có câu phụ đề ở lec13-s06-00. Câu hỏi trung tâm nằm ở lec13-s06-03, *sau* hai bảng công thức. | Đảo thứ tự: công thức đứng trước bài toán. Trang không nhắc lại số liệu của lec13-s01-05 (100 và 400 khối, $M=3$ hoặc 25). |
| Ví dụ | Số liệu bảng mẫu ở lec13-s06-03. | Nằm sau bảng. Bảng công thức (lec13-s06-01, lec13-s06-02) không có cột số liệu ví dụ. |
| Ứng dụng thực tế | Không có trang nào. lec13-s06-07 chỉ liệt kê tên tài liệu PostgreSQL, MySQL, Spark SQL. | Thiếu hẳn vai trò của bộ tối ưu truy vấn: hệ thống nào chọn cách nào, theo tham số nào. |
| Tính chất của bài toán | Hai dòng “phân rã theo nhóm khối” và “phân hoạch băm” trộn chung với kết quả thuật toán ở lec13-s06-01. | Không tách tính chất ra khỏi thuật toán. Cột “Giả thiết không được bỏ” không nói bỏ giả thiết thì hỏng gì. |
| Ý tưởng | Không có. | Không có ý tưởng một câu cho thuật toán nào (lec13-s06-01, lec13-s06-02). |
| Mã giả / quy tắc chọn, chạy tay theo lượt bấm | Không có quy trình chọn. lec13-s06-03 không có lượt bấm, mọi thứ hiện cùng lúc. | Lệch lớn nhất: phụ đề lec13-s06-00 hứa một quy tắc nhưng không trang nào trình bày nó. |
| Cài đặt | Không có. | Thiếu các điểm thực tế: chọn quan hệ ngoài nhỏ hơn, đệ quy phân hoạch, tràn bảng băm, chỉ mục phụ thuộc trạng thái bộ đệm. |
| Đánh giá | Có chi phí truyền. Cột “Bảo đảm” chỉ ghi “đúng” năm lần (lec13-s06-02). | Thiếu cột định vị ở lec13-s06-02, trong khi lec13-s06-03 cho thấy định vị quyết định thắng thua. Không có bất biến. Không có trường hợp xấu nhất: khóa lệch làm băm tràn, $G_s$ lớn làm trộn suy biến. Trung bình chỉ có ở dòng chọn thay thế. |
| Cải tiến | Các dòng bảng đứng ngang hàng. | Không thấy chuỗi cải tiến (vòng lặp lồng → theo khối → chỉ mục / trộn / băm → băm lai; sắp–trộn → khối đệm → chọn thay thế), cũng không thấy mỗi bước bớt được gì. |
| Bài tập cuối mạch | Có: lec13-s06-04, lec13-s06-05, lec13-s06-06. | lec13-s06-04 (13.6) là bài của mạch 3 và đã giải gần như y hệt ở lec13-s03-03, lec13-s03-04. Lời giải hiện ngay, không có lượt bấm. lec13-s06-06 ghi 13.6 là bài “trên lớp”, nhưng các bài trên lớp khác lại nằm ở mạch 7. lec13-s06-05 không có đáp án. |

## Vấn đề theo trang

- **lec13-s06-00.** Bốn mảnh chữ “$2p+1$ lần đọc ghi · lô $b_b$ · $\ell$ lần quét · đọc ghi ba lần” thiếu chủ ngữ. Sinh viên không biết là mỗi khối hay cả bảng, thuật toán nào, và $\ell$ là gì.
- **lec13-s06-01.**
  - Tiêu đề cột ghi “Công thức (truyền; định vị)”, nhưng dòng 1 có ba công thức, dòng 2 chỉ có định vị, dòng 3 là độ dài đoạn, dòng 4–5 là đẳng thức tập hợp. Cột không nhất quán.
  - Dòng chọn thay thế ghi “đoạn $\ge M$ khối”, thiếu điều kiện “trừ đoạn cuối” đã có ở lec13-s03-08.
  - Dòng khối đệm không nói $p$ tính với $K=\lfloor M/b_b\rfloor-1$. Sinh viên dễ dùng nhầm $p$ của dòng 1.
  - Giả thiết “bỏ lần ghi cuối” không xuất hiện, trong khi công thức $b_r(2p+1)$ phụ thuộc vào nó.
- **lec13-s06-02.**
  - Cột “Bảo đảm” gần như vô nghĩa.
  - Dòng chỉ mục tính bằng ms, các dòng khác tính bằng lần truyền.
  - $G_s$, $c_s$, $n_h$ chưa được định nghĩa trên trang.
  - “$M$ cỡ $\sqrt{b_s b_b}$” là kết quả mới, chưa chứng minh ở đâu. Ghi như hiện nay còn sai về nghĩa: đó là cận dưới để *không cần đệ quy*. Băm vẫn chạy với $M=3$ nhờ đệ quy, như lec13-s05-14 và chính biểu đồ lec13-s06-03 đã cho thấy.
  - Dòng băm lai thiếu giả thiết $s_0$ vừa $M-n_h b_b$ khối. Dòng băm thiếu giả thiết “không tràn”.
- **lec13-s06-03.**
  - Câu “theo khối quét $s$ $\ell$ lần; băm: mỗi khối 3 lần” nghiêng về băm nếu chỉ đếm lần truyền. Câu kế tiếp lại nói theo khối thắng ở $M=3$. Lý do nằm ở số lần định vị: 200 so với 6 000, dù theo khối truyền gấp khoảng 6 lần (40 100 so với 6 500). Trang không nói ra điều này. Đây là bài học quan trọng nhất của cả bài mà lại bị bỏ ngỏ.
  - Chữ “lần” mang hai nghĩa trên cùng một hình: số lần mỗi khối bị đọc ghi (17, 3, 5, 13) và số lần quét $s$ (100, 5, 26).
  - Ba ô bên dưới dùng ba thang trục tung khác nhau (20 000; 1 000; 100 000) mà không có chú thích.
  - Thanh “lô 5” không ghi $M=25$. Thanh “qua chỉ mục” không có số lần.
  - Cụm “gấp 100” không giải thích (mỗi bảng gấp 100 lần: 10 000 và 40 000 khối).
  - Hình không có cột kết nối trộn hay dùng chỉ mục, trong khi phụ đề lec13-s06-00 nhắc tới “chỉ mục”.
- **lec13-s06-04.** Bài này trùng ví dụ ở lec13-s03-04. Câu (c) thiếu bước “so các $p$ với nhau rồi lấy nhỏ nhất”. Lời giải hiện cùng câu hỏi.
- **lec13-s06-05.** Ba câu hỏi hay. Câu 2 có thể nối với lý do phân hoạch băm và trộn không dùng được khi điều kiện không phải so bằng. Câu 3 kiểm tra quy tắc $n_r\le1$ của lec13-s05-04. Nhưng không có gợi ý hay đáp án theo lượt bấm.
- **lec13-s06-07.** Mục “Đọc thêm: kết nối trộn lai, bộ lọc bit” không có lấy một dòng giới thiệu.

## Đề xuất (theo thứ tự ưu tiên)

### 1. Thêm trang “Chọn thuật toán kết nối” dạng lưu đồ, ngay sau lec13-s06-00

Hình mô tả bằng lời: lưu đồ từ trên xuống, mỗi lá ghi số liệu bảng mẫu. Hiện dần theo lượt bấm, mỗi lượt mở một nhánh.

- **Nút 1: $\theta$ có phải so bằng không?**
  - **Không:** đi tới nút “có chỉ mục trả lời được $\theta$ và $n_r$ rất nhỏ không?”.
    - **Có:** dùng chỉ mục (2 sinh viên, nút trong ở bộ đệm: 24,6 ms so với quét 44 ms).
    - **Không:** dùng theo khối, chọn quan hệ ít khối làm quan hệ ngoài (4 810 ms so với 7 240 ms).
  - **Có:** đi tiếp các nút dưới đây.
- **Nút 2: một quan hệ vừa $M-2$ khối?** Có thì dùng theo khối, chi phí $b_r+b_s$ (58 ms).
- **Nút 3: hai bảng đã sắp theo $A$?** Có thì dùng trộn (2 050 ms). Nếu chưa sắp, ghi chú bên cạnh: sắp trước rồi trộn tốn 34 654 ms khi $M=3$.
- **Nút 4: $M\ge\sqrt{b_s b_b}$ (không cần đệ quy)?** Có thì dùng băm; nếu còn dư bộ nhớ thì dùng băm lai (3 762 ms so với 4 190 ms).
- **Ô chốt ở đáy:** “So bằng ms, không chỉ đếm lần truyền. Trên đĩa từ $t_S=40\,t_T$, nên ở $M=3$ theo khối (4 810 ms) thắng băm (24 650 ms).”

Làm thêm một lưu đồ nhỏ cho bài toán sắp:

- $b_r\le M$: sắp trong bộ nhớ.
- Ngược lại: sắp–trộn. Với mỗi $p$, chọn $b_b$ lớn nhất còn đạt $p$ lượt, rồi so thời gian giữa các $p$.
- Nếu số đoạn chỉ vượt $K^p$ một chút: dùng chọn thay thế để giảm số đoạn khoảng một nửa.

### 2. Đưa lec13-s06-03 lên đầu, đặt tên “Trả lời câu hỏi mở đầu”, chia lượt bấm

- **Bấm 1:** nhắc lại bảng của lec13-s01-05: sinh viên 100 khối, đăng ký học 400 khối, $M=3$ hoặc 25.
- **Bấm 2:** các thanh của phần sắp. Ghi $p$ cạnh mỗi thanh, chẳng hạn “17 = 2·8+1, $p=8$”. Ghi chú cạnh thanh “lô 5, $M=25$”: “thêm 1 lượt nhưng định vị giảm 432 → 272”.
- **Bấm 3–5:** lần lượt từng ô so sánh kết nối.
  - Dùng chung một thang log, hoặc ghi rõ “mỗi ô một thang”.
  - Bổ sung cột trộn ở ô $M=3$ (34 654 ms, kèm chú thích “chưa sắp”).
  - Đổi “quét $s$: 100 lần” thành “quét đăng ký học 100 lần”. Đổi “13 lần” thành “mỗi khối đọc ghi 13 lần”.
- **Bấm 6:** câu kết luận: “Theo khối truyền gấp 6 lần nhưng định vị chỉ 200 so với 6 000, nên thắng. Khi bảng gấp 100 lần, $\ell=26$ làm phần truyền áp đảo, băm thắng 2,5 lần.”

### 3. Viết lại hai bảng (lec13-s06-01, lec13-s06-02) thành “thẻ thuật toán”

Các cột: **Ý tưởng một câu | Giả thiết (bỏ thì hỏng gì) | Truyền | Định vị | Bảng mẫu (ms) | Thắng khi**.

- Ví dụ dòng theo khối: “Mỗi nhóm $M-2$ khối của $r$ quét $s$ một lần | mọi $\theta$, $M\ge3$ | $\ell b_s+b_r$ | $2\ell$ | 4 810 | $\ell$ nhỏ, hoặc khi định vị đắt”.
- Ví dụ dòng phân hoạch băm: giả thiết “so bằng; bỏ thì với $r.A<s.B$ cặp khớp nằm ở hai phân hoạch khác nhau”.
- Định nghĩa $G_s$, $c_s$, $n_h$ ngay trong ô.
- Sửa “$M$ cỡ $\sqrt{b_sb_b}$” thành “không đệ quy khi $M\gtrsim\sqrt{b_s b_b}$”, kèm một dòng suy ra: $n_h\approx b_s/M$ và $(n_h+1)b_b\le M$.

### 4. Thêm hình “cây cải tiến” thay cho các mảnh chữ ở lec13-s06-00

Hai làn ngang.

- **Làn Sắp:**
  - Ô “sắp–trộn” (25 752 ms khi $M=3$).
  - Mũi tên “mỗi lô một lần định vị” tới ô “khối đệm” (1 288 ms khi $M=25$).
  - Mũi tên “đoạn dài gấp đôi” tới ô “chọn thay thế” (khi $M=3$: 7 lượt thay 8, 6 000 thay 6 800 lần truyền).
- **Làn Kết nối:**
  - Ô “vòng lặp lồng” (220 410 ms).
  - Mũi tên “quét $s$ một lần cho cả nhóm” tới ô “theo khối” (4 810 ms).
  - Từ “theo khối” tỏa ba nhánh: “tra thay vì quét” (chỉ mục), “đã sắp: một lượt” (trộn), “chia cùng $h$” (băm).
  - Từ “băm”, mũi tên “giữ $s_0$ trong bộ nhớ” tới ô “băm lai”.

Mỗi mũi tên ghi điểm nghẽn mà bước đó gỡ bỏ. Hình này đồng thời cho sinh viên “ý tưởng một câu” của từng thuật toán.

### 5. Thêm trang ứng dụng thực tế

Lấy dạng bảng như lec13-s01-11, ghi mỗi hệ thống dùng gì và theo tham số nào:

- PostgreSQL: sắp ngoài khi vượt `work_mem`; có cả vòng lặp lồng, trộn và băm (chia lô).
- MySQL: trước 8.0.20 dùng theo khối với `join_buffer_size`; từ 8.0.18 có kết nối băm.
- Spark SQL: mặc định trộn sau khi sắp cho hai bảng lớn; dùng băm phát tán khi một bảng nhỏ.

Câu chốt: bộ tối ưu truy vấn ước lượng đúng các công thức trong bài để chọn thuật toán.

### 6. Bài tập

- Chuyển lec13-s06-04 về mạch 7, hoặc thay bằng một bài *chọn thuật toán* mới, chẳng hạn bảng gấp 10 với $M=50$, để sinh viên đi qua lưu đồ ở đề xuất 1.
- Nếu giữ lec13-s06-04: hiện lời giải theo lượt bấm, dùng lại biểu đồ cột $b_b$ của lec13-s03-04, và thêm bước “so các $p$”.
- lec13-s06-05: thêm đáp án theo lượt bấm.
  - Câu 1: $D=40$, $K=9$, $p=2$.
  - Câu 2: theo khối, $\ell=100$, 101 000 lần truyền; nêu vì sao không dùng băm hay trộn.
  - Câu 3: $3\times24{,}6=73{,}8$ ms so với quét 44 ms, nên chọn theo khối.
- Thêm một ô “đối chiếu mục tiêu học tập” (lec13-s01-03). Mỗi mục tiêu trỏ tới một dòng thẻ hoặc một câu tự kiểm tra.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,0 |
| Hiểu trực quan thuật toán | 4,5 |
| Mạch dẫn dắt | 5,5 |
| Trực quan hóa | 6,0 |
| Liên kết ví dụ–toán | 5,0 |
| Cân bằng trực giác–chứng minh | 5,5 |
| Từ lý thuyết đến thuật toán | 5,0 |

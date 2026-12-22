# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `683b6b9` cộng thay đổi chưa commit; 7 trang (lec13-s06-00, lec13-s06-01, lec13-s06-02, lec13-s06-03, lec13-s06-04, lec13-s06-05, lec13-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 5,0; Mạch dẫn dắt 6,0; Trực quan hóa 6,5; Liên kết ví dụ–toán 5,5; Cân bằng trực giác–chứng minh 5,5; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Phần giảng đang đúng trần 72 trang (NT-DSFA-15): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Cải tiến và thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1. Không `fragment` ngoài ví dụ chạy tay ngay sau listing.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec13-s06-00, lec13-s06-01, lec13-s06-02, lec13-s06-03, lec13-s06-04, lec13-s06-05, lec13-s06-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa: Mạch 6 "Tổng kết" (Bài 13, 7 trang, lec13-s06-00 → lec13-s06-06)

## Kể lại như sinh viên

*(Mình đóng vai sinh viên học phần này lần đầu và chỉ dựa vào ảnh cùng chữ trên 7 trang.)*

### 1. Ý đồ của phần này

Phần này giúp tôi chọn cách sắp một bảng và cách ghép hai bảng, dựa trên kích thước bảng, bộ nhớ, chỉ mục và điều kiện kết nối (lec13-s06-00). Đầu mạch là hai bảng gom kết quả và công thức chi phí (lec13-s06-01, lec13-s06-02). Tiếp theo là câu trả lời bằng ms cho câu hỏi mở đầu trên "bảng mẫu" (lec13-s06-03), bảng "chọn khi" cho bốn thuật toán kết nối (lec13-s06-04), và cuối cùng là ba câu tự kiểm tra.

Có ba chỗ tôi không kể lại được:

- **Vì sao so bằng ms mà không chỉ đếm lần đọc ghi.** Dòng đầu lec13-s06-03 cho thấy theo khối truyền 40 100 lần, băm chỉ 6 500 lần, vậy mà theo khối thắng. Tôi đoán là do định vị (200 lần so với 6 000 lần). Nhưng trang không ghi $t_S=4$ ms, $t_T=0{,}1$ ms, cũng không ghi "định vị đắt gấp 40 lần truyền". **Không rút ra được từ trang chiếu (lec13-s06-03).**
- **Quy tắc chọn mâu thuẫn với ví dụ.** lec13-s06-04 và lec13-s06-00 bảo chọn theo khối khi "θ khác so bằng; r vừa vài nhóm", và chọn băm khi "lớn, chưa sắp, không chỉ mục". Nhưng ngay trang trước (lec13-s06-03), phép ghép theo ID là so bằng, hai bảng chưa sắp, $M=3$ cho 100 nhóm, mà theo khối vẫn thắng băm 5 lần. Tôi không biết nên tin bảng hay tin biểu đồ. **Ranh giới "vài nhóm", "lớn" không rút ra được từ trang chiếu (lec13-s06-00, lec13-s06-04).**
- **Quy tắc chọn cách sắp.** lec13-s06-00 hứa "chọn thuật toán sắp xếp", nhưng không trang nào nói khi nào dùng lô $b_b$, chọn $b_b$ bao nhiêu, khi nào dùng chọn thay thế. Biểu đồ chỉ cho thấy "lô 5, $M=25$" nhanh nhất. **Không rút ra được từ trang chiếu (lec13-s06-00, lec13-s06-04).**

### 2. Từng phương pháp

| Phương pháp | Kể được từ trang | Không rút ra được từ trang chiếu |
|---|---|---|
| **Quy tắc chọn kết nối** (bài toán riêng của mạch) | Bốn câu "nếu … thì …" (lec13-s06-00, lec13-s06-04). | Hỏi theo thứ tự nào: θ trước hay chỉ mục trước? Khi nhiều thuật toán cùng thỏa, ví dụ so bằng, chưa sắp, không chỉ mục, thì so cái gì? "Ít bản ghi" là bao nhiêu (lec13-s06-04)? |
| Sắp xếp–trộn | Có số lượt $p$. Biểu đồ: "$M=3$ mỗi khối 17 lần", "$M=25$ 3 lần". | Ý tưởng (tạo đoạn $M$ khối, trộn $M-1$ đoạn một lúc) và các bước (lec13-s06-01). Trang không nối 17 với $2p+1$, $p=8$ (lec13-s06-03). |
| Khối đệm (lô $b_b$) | "Lô 5" chạy 5 lần mà nhanh hơn bản chạy 3 lần (lec13-s06-03). | Vì sao nhiều lượt hơn lại nhanh hơn: mỗi lô chỉ một lần định vị (lec13-s06-01, lec13-s06-03). |
| Chọn thay thế | Đoạn trừ đoạn cuối dài ít nhất $M$ khối, trung bình $2M$ khối. | Cách làm (heap, để dành bản ghi nhỏ hơn) và lợi ích (ít đoạn hơn, có thể bớt một lượt) (lec13-s06-01). |
| Vòng lặp lồng | $n_r b_s+b_r$: mỗi bản ghi của $r$ quét cả $s$. | Không có chỗ hổng. |
| Theo khối | "Quét s: 100 lần" và $\lceil b_r/(M-2)\rceil b_s$. | Vì sao trừ 2. Kích thước bảng mẫu (100 và 400 khối), nên tôi không tự kiểm được 100 lần và 40 100 (lec13-s06-02, lec13-s06-03). |
| Dùng chỉ mục | Cần chỉ mục trả lời được θ; chọn khi "r còn ít bản ghi". | $c_s$ là gì; ngưỡng "ít" ($n_r\le1$ khi đệm rỗng). Biểu đồ không có cột này (lec13-s06-02, lec13-s06-04). |
| Trộn | So bằng, đã sắp, "$G_s$ vừa". | $G_s$ là gì; ghép từng nhóm ra sao. Biểu đồ không có cột trộn (lec13-s06-02, lec13-s06-03). |
| Băm, băm lai | "Mỗi khối 3 lần" khi $M=25$. | Ba lần là những lần nào. Vì sao khi $M=3$ là 13 lần (phân hoạch đệ quy). "Lai" giữ gì trong bộ nhớ ($r_0$, $s_0$ chưa định nghĩa) (lec13-s06-02, lec13-s06-03). |
| Phân rã theo nhóm khối, phân hoạch băm | Hai đẳng thức tập hợp; một cái đúng với mọi θ, cái kia cần so bằng. | Mỗi đẳng thức là nền của thuật toán nào. Vì sao so bằng là bắt buộc (lec13-s06-01). |

### 3. Từng công thức chính

- **$p=\lceil\log_{M-1}(b_r/M)\rceil$** (lec13-s06-01): trang không gọi tên thành phần nào. Ý "$b_r/M$ là số đoạn, $M-1$ là số đường trộn" **không rút ra được từ trang chiếu**.
- **$b_r(2p+1)$**: trang ghi giả thiết "bỏ lần ghi cuối" (mới thêm, tốt), nhưng không nói $2p$ là $p$ lượt đọc và ghi, $+1$ là lượt tạo đoạn. **Không rút ra được.** Biểu đồ có "17 lần" nhưng không ghi $p=8$.
- **$2\lceil b_r/M\rceil+b_r(2p-1)$**: trang không chỉ số hạng nào thuộc bước tạo đoạn (khối liền), số hạng nào thuộc các lượt trộn (xen kẽ). **Không rút ra được.**
- **$K=\lfloor M/b_b\rfloor-1$; $2\lceil b_r/M\rceil+\lceil b_r/b_b\rceil(2p-1)$**: kể được nửa đầu (chia bộ nhớ thành lô, một lô ra). Nhưng $p$ ở dòng này phải tính với $K$, và lần truyền vẫn là $b_r(2p+1)$. **Không có trên trang (lec13-s06-01).**
- **$\lceil b_r/(M-2)\rceil b_s+b_r$**: kể được "số nhóm × một lần quét $s$ + đọc $r$ một lần". Ý "$-2$ là một khối đệm $s$ và một khối ra" **không rút ra được (lec13-s06-02)**.
- **$b_r(t_T+t_S)+n_r c_s$ (ms)**: $c_s$ chưa định nghĩa, và cột đang ghi đơn vị "truyền". **Không rút ra được (lec13-s06-02).**
- **$\le3(b_r+b_s)+4n_h$; lai bớt $2(b_{r_0}+b_{s_0})$**: số 3 khớp với "3 lần" trên biểu đồ. Còn $n_h$, $r_0$, $s_0$ là gì thì **không rút ra được (lec13-s06-02)**.
- **"Một lượt phân hoạch khi $M$ cỡ $\sqrt{b_s b_b}$"** (lec13-s06-02): đã sửa đúng nghĩa. Nhưng lec13-s06-04 lại ghi nó là "Đòi hỏi" của băm, trong khi biểu đồ có băm chạy ở $M=3$. Lý do có căn bậc hai **không rút ra được**.

**Kết luận mục này.** So với bản trước, sinh viên đã đọc được một *quy tắc* chọn. Nhưng quy tắc mâu thuẫn với chính ví dụ của mạch, thiếu ngưỡng định lượng, và không giải thích được biểu đồ. Ý tưởng và cách chạy của từng thuật toán vẫn không có trên trang.

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Hiện trạng | Đánh giá |
|---|---|---|
| Bỏ bốn mảnh chữ thiếu chủ ngữ ở lec13-s06-00 | Thay bằng bốn quy tắc "điều kiện: thuật toán". | **Làm tốt về hình thức.** Trang bìa đã nói được ý đồ. Nội dung quy tắc thì sai với ví dụ (xem dưới). |
| 1. Lưu đồ chọn thuật toán, kèm số liệu bảng mẫu | Thêm lec13-s06-04 "So sánh: điều kiện chọn bốn thuật toán kết nối" dạng bảng. | **Một phần.** Có cột "Chọn khi", nhưng không có thứ tự câu hỏi, không có số liệu, không có ô chốt "so bằng ms". Nhánh theo khối thu hẹp còn "θ khác so bằng", trái với lec13-s06-03. Lưu đồ cho phép sắp chưa làm. Trang đặt *sau* biểu đồ, nên ví dụ đi trước quy tắc. |
| 2. Biểu đồ lec13-s06-03: thang, nhãn, câu kết luận | Có chữ "thang riêng" ở từng ô; thanh "lô 5, M = 25" đã đủ nhãn; "quét s" tô xanh mòng két để tách khỏi "mỗi khối … lần"; thêm hai dòng chữ: 40 100/200 so với 6 500/6 000, và "băm nhanh 2,5 lần". | **Khá.** Các lỗi nhãn đã sửa. Còn thiếu: lý do ($t_S=40t_T$), $p$ và $\ell$ cạnh số lần, giải thích "gấp 100", cột trộn và chỉ mục, nhắc lại kích thước bảng mẫu. Tác giả không thêm lượt bấm: **đúng** với luật "không `fragment` ngoài ví dụ chạy tay ngay sau listing". Đề xuất bấm 1–6 của lần trước trái luật này. |
| 3. Viết lại hai bảng thành "thẻ thuật toán" | Bỏ "(truyền; định vị)" khỏi tiêu đề cột; thêm "bỏ lần ghi cuối"; thêm "trừ đoạn cuối"; sửa nghĩa của $\sqrt{b_sb_b}$ ở lec13-s06-02. | **Chỉ sửa vụn.** Chưa có cột ý tưởng, cột định vị, cột số liệu bảng mẫu. $G_s$, $c_s$, $n_h$ vẫn chưa định nghĩa. Cột "Bảo đảm" vẫn ghi "đúng" năm lần. Dòng chỉ mục vẫn tính bằng ms. Dòng khối đệm chưa nói $p$ tính theo $K$. Băm lai thiếu giả thiết, băm thiếu "không tràn". |
| 4. Hình "cây cải tiến" | Không làm. | Chuỗi cải tiến vẫn vắng (xem đề xuất 3 bên dưới để làm mà không thêm trang). |
| 5. Trang ứng dụng thực tế | Không làm; đã bỏ danh sách PostgreSQL/MySQL/Spark và mục "Đọc thêm". | **Đúng luật**: ứng dụng chỉ nêu một lần, ở lec13-s01-11. Đề xuất cũ nên bỏ. |
| 6. Bài tập | Đã bỏ trang 13.6 khỏi mạch (đã có ở lec13-s03-10). Dòng bài tập ở lec13-s06-06 đã khớp mạch 7 (13.7–13.9 trên lớp). Câu tự kiểm tra vẫn không có đáp án. | **Tốt.** Đáp án không thể hiện bằng lượt bấm (trái luật), nên chỉ đặt ở ghi chú. Lệch nhỏ còn lại: lec13-s06-06 ghi "13.1–13.5 ở cuối các mục; 13.6–13.15 trong tệp bài tập", nhưng 13.6 lại nằm ở cuối mạch 3 (lec13-s03-10). |

Tác giả gộp trang tài liệu với trang bài tập và bỏ trang 13.6, nên mạch còn 7 trang. Mạch 1–6 có 11 + 13 + 11 + 12 + 18 + 7 = **72 trang, đúng trần**. Mọi đề xuất dưới đây đều giữ nguyên 7 trang.

---

## Đối chiếu trình tự NT-DSFA-14

Bài toán riêng của mạch tổng kết là **chọn thuật toán**. Theo trình tự chuẩn, mạch cần đi: bài toán → ví dụ → tính chất (yêu cầu và chi phí của từng ứng viên) → ý tưởng → quy trình chọn (mã giả) và chạy tay ngay sau → lưu ý cài đặt → đánh giá → bài tập.

| Bước | Hiện trạng | Lệch |
|---|---|---|
| Bài toán | Phụ đề lec13-s06-00; câu hỏi trung tâm đặt ở lec13-s06-03. | Không có trang nào của mạch nhắc lại dữ liệu bài toán (sinh viên 100 khối, đăng ký học 400 khối, $t_S$, $t_T$, "gấp 100" = 10 000 và 40 000 khối). |
| Ví dụ | Biểu đồ lec13-s06-03. | Biểu đồ đứng sau các bảng công thức. Nó đóng vai lời giải nhưng không gắn với quy trình nào. |
| Ứng dụng | Không có. | **Đúng luật** (đã có ở lec13-s01-11). |
| Tính chất | Hai bảng lec13-s06-01 và lec13-s06-02. Hai dòng "phân rã theo nhóm khối" và "phân hoạch băm" nằm lẫn với kết quả thuật toán. | Hai tính chất này chính là lý do của nhánh đầu tiên trong quy tắc chọn (θ có phải so bằng không), nhưng trang không nối chúng với nhau. Thiếu cột định vị, trong khi định vị quyết định thắng thua. |
| Ý tưởng | Không có. | Thiếu câu "đổi mọi chi phí ra ms; trên đĩa từ một lần định vị bằng 40 lần truyền". |
| Mã giả và chạy tay | lec13-s06-04 là bảng điều kiện, không phải quy trình. Biểu đồ đứng *trước* bảng điều kiện. | **Lệch lớn nhất.** Ví dụ chạy tay đứng trước quy tắc. Quy tắc không có bước "so ms". Không có quy trình chọn cách sắp. |
| Cài đặt | Không có. | Thiếu các lưu ý: thử cả hai quan hệ làm quan hệ ngoài; $n_r$ ước lượng sai thì chỉ mục chọn sai; khóa lệch thì băm tràn. |
| Đánh giá | Chi phí truyền có trong bảng. | Thiếu định vị. Thiếu trường hợp xấu: băm tràn, $G_s$ lớn làm trộn suy biến. |
| Cải tiến | Các dòng lec13-s06-02 xếp theo thứ tự cải tiến. | Trang không nói mỗi bước cải tiến bớt được gì. |
| Bài tập | lec13-s06-05 ba câu, khớp nội dung. | Câu 3 cần ngưỡng $n_r\le1$ (lec13-s05-04), nhưng ngưỡng này không có trên trang tổng kết nào. |

---

## Vấn đề còn lại theo trang

**lec13-s06-00**
- Hai quy tắc sai so với dữ liệu của chính bài. "Quan hệ nhỏ hơn vừa vài nhóm: theo khối": ở $M=3$ sinh viên chia thành 100 nhóm, vậy mà theo khối vẫn thắng. "Hai quan hệ lớn, chưa sắp: băm": bảng mẫu ở $M=3$ và $M=25$ đều thỏa điều kiện này, nhưng băm thua.
- Mạch 7 còn kết luận "theo khối nhanh hơn ở mọi $M$" (lec13-s07-12).
- Phụ đề hứa quy tắc chọn cách sắp nhưng không trang nào trình bày.

**lec13-s06-01**
- Dòng khối đệm: chưa nói $p=\lceil\log_K(b_r/M)\rceil$ và lần truyền vẫn là $b_r(2p+1)$.
- Dòng chọn thay thế: "mọi đầu vào; khóa ngẫu nhiên" đang khớp với hai kết quả chỉ qua thứ tự dấu chấm phẩy. Nên ghi tách: "$\ge M$: mọi đầu vào · $2M$: khóa ngẫu nhiên".
- "Bỏ lần ghi cuối" là quy ước đếm, không phải "giả thiết không được bỏ".

**lec13-s06-02**
- Cột "Bảo đảm" có 5 ô, 4 ô chỉ ghi "đúng". Ô duy nhất có thông tin là "sắp theo $A$".
- Đơn vị lẫn lộn: dòng chỉ mục tính bằng ms, các dòng khác bằng lần truyền.
- $G_s$, $c_s$, $n_h$, $r_0$, $s_0$ chưa định nghĩa.
- Thiếu cột định vị.
- Dòng vòng lặp lồng không ghi giả thiết "$M=3$, xấu nhất".

**lec13-s06-03**
- Chưa có câu "vì sao". Hai dòng đầu đặt số liệu cạnh nhau ("40 100 lần truyền, 200 lần định vị; băm 6 500 và 6 000") nhưng không nói định vị đắt gấp 40 lần. "6 500 và 6 000" thiếu đơn vị.
- "Gấp 100" chưa giải thích.
- Băm ở $M=3$ "mỗi khối 13 lần" mà không có chữ "đệ quy".
- Chưa có $p$, $\ell$ cạnh các số lần, nên không nối được với công thức ở lec13-s06-01 và lec13-s06-02.
- Không có trộn (34 654 ms chưa sắp, 2 050 ms đã sắp) và chỉ mục (123 410 ms), dù cả hai đều có tên trong quy tắc chọn.
- Tiêu đề "tốn bao nhiêu lần đọc ghi đĩa", nhưng bài học của trang là chỉ đếm số lần thì chọn sai.

**lec13-s06-04**
- Mâu thuẫn với lec13-s06-03 (đã nêu ở trên).
- Cột "Đòi hỏi" gần trùng cột "Đầu vào" của lec13-s06-02, nên hai trang chép lại nhau.
- Băm có "Đòi hỏi: $M$ cỡ $\sqrt{b_s b_b}$ trở lên", trái với lec13-s06-02 vừa sửa và với chính băm đệ quy ở $M=3$.
- "$r$ còn ít bản ghi" thiếu ngưỡng ($n_r\le1$ khi đệm rỗng, $\le3$ khi nút trong ở bộ đệm, theo lec13-s05-04).

**lec13-s06-05**
- Ba câu tốt, mỗi câu kiểm một nhánh quy tắc.
- Câu 3 không làm được nếu chỉ có trang tổng kết (thiếu ngưỡng $n_r$).
- Đáp án nên đặt ở ghi chú bài giảng, không hiện bằng lượt bấm.

**lec13-s06-06**
- Lệch về chỗ của bài 13.6 (đã nêu ở trên).

---

## Đề xuất (theo thứ tự ưu tiên, giữ 7 trang)

### 1. Sửa nội dung quy tắc chọn kết nối, và nêu rõ ngưỡng giữa theo khối và băm

Làm việc này trước, dù có tổ chức lại trang hay không. Thêm một hệ quả kèm một dòng chứng minh. Mọi số hạng trong đó sinh viên đã học ở lec13-s04-08 và lec13-s05-13:

> **Hệ quả (đĩa từ, $t_S=40\,t_T$).** Theo khối thắng băm khi
> $$\ell\,b_s\ \lesssim\ (b_r+b_s)\Bigl(3+\tfrac{80}{b_b}\Bigr).$$
> *Chứng minh.* Theo khối tốn khoảng $\ell b_s\,t_T$ (bỏ $b_r t_T$ và $2\ell t_S$ vì nhỏ). Băm một lượt tốn khoảng $3(b_r+b_s)t_T+2(b_r+b_s)t_S/b_b$. So hai vế rồi chia cho $t_T$.
>
> **Bằng lời:** phần quét $s$ lặp lại $\ell$ lần phải rẻ hơn ba lượt đọc ghi cộng các lần định vị theo lô của băm.

Hệ quả này kiểm được trên cả ba ô của lec13-s06-03:

| Trường hợp | Vế trái $\ell b_s$ | Vế phải | Kết luận |
|---|---|---|---|
| $M=3$, $b_b=1$ | 40 000 | 41 500 | Theo khối. Băm ở $M=3$ còn phải đệ quy nên càng thua. |
| $M=25$, $b_b=5$ | 2 000 | 9 500 | Theo khối. |
| Gấp 100, $b_b=15$ | 1 040 000 | ≈ 416 700 | Băm, nhanh hơn khoảng 2,5 lần. Khớp với dòng chữ trên trang. |

Sửa cột "Chọn khi" theo đó:

| Thuật toán | Chọn khi (mới) |
|---|---|
| Theo khối | θ khác so bằng; **hoặc** $\ell$ nhỏ theo hệ quả trên |
| Dùng chỉ mục | $n_r\le1$ (đệm rỗng), $n_r\le3$ (nút trong ở bộ đệm) |
| Trộn | Đã sắp theo $A$ (2 050 ms); hoặc cần đầu ra đã sắp |
| Băm, băm lai | So bằng, $\ell$ lớn (gấp 100: $\ell=26$); lai khi còn chỗ giữ $s_0$ |

Ở "Đòi hỏi" của băm: đổi "$M$ cỡ $\sqrt{b_sb_b}$" thành "không tràn". Chuyển điều kiện "$(n_h+1)b_b\le M$" sang chú thích "một lượt, không đệ quy". Sửa lec13-s06-00 cho khớp: "θ khác so bằng hoặc ít lần quét: theo khối · ngoài còn 1–3 bản ghi: chỉ mục · đã sắp: trộn · so bằng, nhiều lần quét: băm".

### 2. Đổi trang lec13-s06-04 thành trang quy trình chọn (mã giả), và biến biểu đồ thành ví dụ chạy tay ngay sau đó

**Cân trang:** gộp nội dung lec13-s06-04 vào lec13-s06-02. Thay cột "Bảo đảm" bằng cột "Chọn khi" và chuyển "sắp theo $A$" vào ô tên thuật toán trộn. Trang lec13-s06-04 được giải phóng để làm trang quy trình. Tổng vẫn 7 trang.

Thứ tự mới:

1. lec13-s06-00: bài toán.
2. lec13-s06-01: tính chất và chi phí của các cách sắp.
3. lec13-s06-02: tính chất, chi phí và điều kiện chọn của các cách kết nối.
4. **Trang quy trình mới.**
5. **Biểu đồ (lec13-s06-03 cũ) làm ví dụ chạy tay.**
6. Câu tự kiểm tra.
7. Tài liệu.

Mạch khi đó đi đúng chiều: tính chất → ý tưởng → mã giả → chạy tay → bài tập. Biểu đồ đứng ngay sau listing nên **được phép** hiện dần.

**Trang quy trình.** Dòng đầu nhắc dữ liệu: "Bảng mẫu: sinh viên 100 khối (ngoài), đăng ký học 400 khối; gấp 100: 10 000 và 40 000 khối; $t_T=0{,}1$ ms, $t_S=4$ ms." Dòng ý tưởng: "Đổi mọi ứng viên ra ms; trên đĩa từ một lần định vị bằng 40 lần truyền." Bên dưới là listing:

```
CHỌN-KẾT-NỐI(r, s, θ, M)
  C ← {THEO-KHỐI(r ngoài), THEO-KHỐI(s ngoài)}   ▷ mọi θ: phân rã theo nhóm khối
  nếu chỉ mục trên s trả lời θ: thêm DÙNG-CHỈ-MỤC
  nếu θ là so bằng:                               ▷ cặp khớp cùng h, cùng thứ tự
    thêm TRỘN (cộng SẮP nếu chưa sắp), BĂM, BĂM-LAI
  với mỗi X ∈ C: T[X] ← MS(truyền(X), định vị(X))   ▷ công thức ở lec13-s06-02
  trả X có T[X] nhỏ nhất
MS(b, S): trả b·t_T + S·t_S
CHỌN-SẮP(r, M)
  nếu b_r ≤ M: sắp trong bộ nhớ
  với mỗi p: b_b ← lớn nhất còn đạt p lượt       ▷ Bài tập 13.6(c)
  thử CHỌN-THAY-THẾ nếu số đoạn giảm một nửa bớt được một lượt
  trả cách có MS nhỏ nhất
```

Thêm một dòng lưu ý cài đặt: "$n_r$ ước lượng sai thì nhánh chỉ mục chọn sai; khóa lệch thì băm tràn."

**Biểu đồ làm ví dụ chạy tay, mỗi lượt bấm mở một ô:**

- **Bấm 1, phần sắp.** Ghi cạnh mỗi thanh: "17 lần = 2·8+1, $p=8$", "3 lần, $p=1$", "5 lần, $p=2$; định vị 432 → 272". Kết luận: chọn lô 5.
- **Bấm 2, ô $M=3$.** Theo khối 4 810 ms (quét đăng ký học $\ell=100$ lần); băm đệ quy 24 650 ms (mỗi khối 13 lần); chú thích chữ dưới ô: "trộn, chưa sắp: 34 654 · chỉ mục: 123 410". Kết luận: theo khối.
- **Bấm 3, ô $M=25$.** Theo khối 250 ms; băm lô 5 1 015,6 ms; băm lai 3 762 ms. Kết luận: theo khối.
- **Bấm 4, ô gấp 100.** Ghi "mỗi bảng gấp 100: 10 000 và 40 000 khối, $\ell=26$". Theo khối 105 208 ms, băm 42 082 ms. Kết luận: băm. Dưới ô ghi phép kiểm hệ quả: 1 040 000 > 416 700.

Đổi tiêu đề trang biểu đồ thành "Trả lời câu hỏi mở đầu: đếm lần, rồi đổi ra ms".

### 3. Làm hai bảng thành thẻ: thêm cột định vị, gắn ý tưởng một câu, định nghĩa ký hiệu ngay trong ô

Không thêm trang.

**lec13-s06-02 (sau khi gộp)** có các cột: *Thuật toán (kèm ý tưởng) | Đòi hỏi | Truyền | Định vị | Chọn khi*.

- **Ý tưởng một câu** in chữ nhỏ dưới tên. Dùng lại đúng tiêu đề đã gặp ở các mạch trước, nên cũng cho thấy chuỗi cải tiến, mỗi dòng bớt được gì so với dòng trên:
  - theo khối: "một lần quét $s$ cho cả nhóm $M-2$ khối" (lec13-s04-03);
  - chỉ mục: "tra thay cho quét lại" (lec13-s05-01);
  - trộn: "ghép từng nhóm cùng giá trị" (lec13-s05-05);
  - băm: "chia hai quan hệ bằng cùng $h$";
  - băm lai: "giữ $s_0$ trong bộ nhớ".
- **Định vị:** vòng lặp lồng $n_r+b_r$; theo khối $2\ell$; trộn $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil$; băm $\le2(\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil)+4n_h$.
- **Dòng chỉ mục** ghi theo số lần, bỏ ms: truyền = định vị = $b_r+n_r(h_i+2)$, kèm "$h_i+2$: số khối mỗi lần tra, đệm rỗng". Cách này hết lẫn đơn vị và bỏ được $c_s$.
- **Định nghĩa tại chỗ:** "$G_s$: các bản ghi của $s$ cùng giá trị $A$"; "$n_h$: số phân hoạch"; "$r_0$, $s_0$: phân hoạch giữ trong bộ nhớ".
- **Vòng lặp lồng** ghi rõ "$M=3$, xấu nhất".

**lec13-s06-01:** chuyển hai dòng "phân rã" và "phân hoạch băm" thành chú thích ▷ trong listing CHỌN-KẾT-NỐI. Ở đó chúng trở thành lý do của nhánh θ. Chỗ trống dùng để:

- tách công thức thành hai cột Truyền và Định vị;
- ghi dưới công thức "$b_r/M$: số đoạn đầu · $M-1$: số đường trộn" và "$p$ ở dòng khối đệm tính với $K$";
- thêm cột "Bảng mẫu": $M=3$: $p=8$, 25 752 ms · lô 5: 1 288 ms · chọn thay thế, $M=3$: 7 lượt thay 8.

### 4. Bài tập và tài liệu

- **lec13-s06-05:** giữ ba câu, không thêm lượt bấm. Đáp án đặt ở ghi chú:
  - Câu 1: $D=40$, $K=9$, $p=2$.
  - Câu 2: theo khối, $\ell=100$, 101 000 lần truyền.
  - Câu 3: $3\times24{,}6=73{,}8$ ms so với quét 44 ms, nên chọn theo khối.
  - Sau đề xuất 3, ngưỡng $n_r$ đã có trên lec13-s06-02, nên câu 3 làm được ngay trong mạch.
- **lec13-s06-06:** sửa dòng bài tập thành "13.1–13.6 ở cuối các mục" cho khớp với lec13-s03-10, hoặc bỏ nhãn 13.6 khỏi lec13-s03-10.

---

## Chấm điểm

Bản sửa có hai tiến bộ thật: đã có quy tắc chọn, và biểu đồ được dán nhãn sạch hơn. Mục Kể lại vẫn hổng ở ý tưởng và cách chạy của từng thuật toán, và quy tắc chọn mâu thuẫn với ví dụ, nên hai tiêu chí đầu và "Liên kết ví dụ–toán" chưa thể lên 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,0 |
| Hiểu trực quan thuật toán | 5,0 |
| Mạch dẫn dắt | 6,0 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 5,5 |
| Cân bằng trực giác–chứng minh | 5,5 |
| Từ lý thuyết đến thuật toán | 6,0 |

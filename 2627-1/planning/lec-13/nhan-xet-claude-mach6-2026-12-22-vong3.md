# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `6c19c1e`; 7 trang (lec13-s06-00, lec13-s06-01, lec13-s06-02, lec13-s06-03, lec13-s06-04, lec13-s06-05, lec13-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 5,0; Mạch dẫn dắt 6,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 6,0; Cân bằng trực giác–chứng minh 5,5; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Tôi đã đọc 7 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Báo cáo đầy đủ ở dưới.

# Nhận xét bản sửa vòng 3: Mạch 6 "Tổng kết" (Bài 13, lec13-s06-00 → lec13-s06-06)

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên vừa học xong mạch 1–5 và chỉ đọc ảnh cùng chữ trên 7 trang này.)*

### 1. Ý đồ của phần này

Phần này dạy tôi chọn cách sắp một bảng và cách ghép hai bảng. Căn cứ để chọn là kích thước bảng, bộ nhớ, chỉ mục và điều kiện kết nối θ (lec13-s06-00). Đầu tiên là hai bảng gom công thức (lec13-s06-01, lec13-s06-02). Sau đó là biểu đồ trả lời câu hỏi mở đầu trên bảng mẫu, tính bằng ms (lec13-s06-03), rồi bảng "Chọn khi" cho bốn thuật toán kết nối (lec13-s06-04) và ba câu tự kiểm tra.

Có ba chỗ tôi chưa kể lại được:

- **Vì sao phải so bằng ms.** Vòng này đã khá hơn. Biểu đồ có nhãn nhỏ "t_S = 40 t_T", và màu cho thấy cột băm ở M = 3 gần như toàn màu xanh (định vị), còn cột theo khối toàn màu gạch (truyền). Từ đó tôi đoán được: định vị đắt, nên băm thua dù truyền ít hơn. Nhưng trang không ghi t_T = 0,1 ms, và cũng không có phép tính nào biến "40 100 truyền, 200 định vị" thành 4 810 ms. **Con số ms không rút ra được từ trang chiếu (lec13-s06-03).**
- **"ℓ nhỏ" và "ℓ lớn" mâu thuẫn với biểu đồ.** Quy tắc nói ℓ nhỏ thì chọn theo khối, ℓ lớn thì chọn băm (lec13-s06-00, lec13-s06-04). Trên biểu đồ, **ℓ = 100 thì theo khối thắng, còn ℓ = 26 thì băm thắng** (lec13-s06-03). Vậy 100 là "nhỏ" còn 26 là "lớn"? Ngưỡng của ℓ, và lý do ngưỡng thay đổi giữa các ô, **không rút ra được từ trang chiếu (lec13-s06-00, lec13-s06-03, lec13-s06-04).** Thêm nữa, ở lec13-s06-04 ô "θ khác so bằng; ℓ nhỏ" dùng dấu chấm phẩy. Ở các ô khác trên cùng bảng, dấu này nghĩa là "và". Đọc như vậy thì theo khối bị loại với phép ghép theo ID (so bằng), trong khi biểu đồ cho nó thắng.
- **Quy tắc chọn cách sắp.** lec13-s06-00 hứa "chọn thuật toán sắp xếp", nhưng không trang nào nói khi nào dùng lô b_b, chọn b_b bao nhiêu, hay khi nào dùng chọn thay thế. **Không rút ra được từ trang chiếu (lec13-s06-00, lec13-s06-01).**

### 2. Từng phương pháp

| Phương pháp | Kể được từ trang | Không rút ra được từ trang chiếu |
|---|---|---|
| **Quy tắc chọn kết nối** (bài toán riêng của mạch) | Bốn câu "điều kiện: thuật toán". Ngưỡng của chỉ mục: n_r ≤ 1 khi đệm rỗng, ≤ 3 khi nút trong (lec13-s06-04, **mới**). | Hỏi theo thứ tự nào. Ngưỡng của ℓ. Vì sao ngưỡng n_r là 1 và 3 (thiếu "mỗi lần tra 24,6 ms, quét s 44 ms") (lec13-s06-04). |
| Sắp xếp–trộn | Biểu đồ: M = 3 mỗi khối 17 lần, M = 25 mỗi khối 3 lần. | Ý tưởng (tạo đoạn M khối, trộn M−1 đường). 17 = 2·8+1 với p = 8 không ghi trên trang (lec13-s06-01, lec13-s06-03). |
| Khối đệm (lô b_b) | "Lô 5" đọc ghi 5 lần nhưng nhanh hơn, vì phần xanh (định vị) ngắn lại. Màu sắc cho thấy điều này (lec13-s06-03). | Một lô là một lần định vị. p phải tính theo K (lec13-s06-01). |
| Chọn thay thế | Đoạn (trừ đoạn cuối) dài ít nhất M khối, trung bình 2M khối. | Cách làm và lợi ích: ít đoạn hơn, có thể bớt một lượt (lec13-s06-01). |
| Vòng lặp lồng | n_r b_s + b_r: mỗi bản ghi của r quét hết s. | Không có chỗ hổng. |
| Theo khối | ℓ = 100 đi cùng "quét s: 100 lần" (**mới**, nối được với ⌈b_r/(M−2)⌉). | Vì sao trừ 2. Kích thước bảng mẫu (100 và 400 khối), nên không kiểm lại được 40 100 (lec13-s06-02, lec13-s06-03). |
| Dùng chỉ mục | Cần chỉ mục trả lời được θ; chọn khi n_r rất nhỏ. | c_s là gì. Biểu đồ kết nối không có cột chỉ mục (lec13-s06-02, lec13-s06-03). |
| Trộn | So bằng, đã sắp, G_s vừa bộ nhớ. | G_s là gì. Không có cột trộn trên biểu đồ (lec13-s06-02, lec13-s06-03). |
| Băm, băm lai | "3 lần" khi chạy một lượt; nhãn "băm đệ quy" ở M = 3 (**mới**). | Ba lần là những lần nào. Vì sao đệ quy lại thành 13 lần. "Lai" giữ gì (r_0, s_0) (lec13-s06-02). Vì sao trang ghi "M ≳ √(b_s b_b)" là *đòi hỏi*, trong khi băm vẫn chạy ở M = 3 (lec13-s06-04). |
| Phân rã theo nhóm khối, phân hoạch băm | Hai đẳng thức: một đẳng thức đúng với mọi θ, đẳng thức kia cần so bằng. | Hai đẳng thức này là nền của thuật toán nào. Vì sao chúng nằm trong bảng về *sắp xếp* (lec13-s06-01). |

### 3. Từng công thức chính

- **p = ⌈log_{M−1}(b_r/M)⌉** (lec13-s06-01): trang không gọi tên thành phần nào. Ý "b_r/M là số đoạn đầu, M−1 là số đường trộn" **không rút ra được từ trang chiếu**.
- **b_r(2p+1)**: biết "bỏ lần ghi cuối", nhưng ý 2p+1 là số lần mỗi khối đi qua, và 17, 3, 5 trên biểu đồ chính là 2p+1, **không rút ra được (lec13-s06-01, lec13-s06-03)**.
- **2⌈b_r/M⌉ + b_r(2p−1)** và bản có lô: không biết số hạng nào thuộc bước tạo đoạn (khối liền), số hạng nào thuộc các lượt trộn (xen kẽ). Trang cũng không nói p ở dòng khối đệm tính theo K. **Không rút ra được (lec13-s06-01).**
- **⌈b_r/(M−2)⌉ b_s + b_r**: kể được "ℓ nhóm × một lần quét s, cộng một lần đọc r", nhờ nhãn ℓ trên biểu đồ. Ý "−2 là một khối đệm s và một khối ra" **không rút ra được (lec13-s06-02)**.
- **b_r(t_T+t_S) + n_r c_s (ms)**: c_s chưa định nghĩa, và cột đang ghi đơn vị "truyền". **Không rút ra được (lec13-s06-02).**
- **≤ 3(b_r+b_s) + 4n_h; lai bớt 2(b_{r_0}+b_{s_0})**: số 3 khớp với "3 lần" trên biểu đồ. n_h, r_0, s_0 **không rút ra được (lec13-s06-02)**.
- **M ≳ √(b_s b_b)**: lec13-s06-02 gọi đây là điều kiện để chỉ cần một lượt, còn lec13-s06-04 lại gọi là "đòi hỏi". Lý do có căn bậc hai **không rút ra được**.
- **t_S = 40 t_T** (lec13-s06-03, **mới**): kể được "một lần định vị bằng 40 lần truyền". Đây là chìa khóa của cả biểu đồ, nhưng chữ nhỏ và chỉ nằm ở một ô.

**Kết luận mục này.** Vòng sửa này giúp sinh viên đọc được phần "vì sao" bằng màu và nhãn. Nhưng có một mâu thuẫn mới, rất dễ thấy: ℓ = 100 bị coi là "nhỏ", ℓ = 26 bị coi là "lớn". Ngoài ra, ý tưởng và cách chạy của từng thuật toán vẫn không có trên trang.

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Hiện trạng | Đánh giá |
|---|---|---|
| 1. Sửa quy tắc chọn; thêm hệ quả có ngưỡng giữa theo khối và băm | lec13-s06-00 đổi thành "θ khác so bằng hay ℓ nhỏ: theo khối · … · so bằng, ℓ lớn, đủ bộ nhớ: băm". lec13-s06-04 thêm "ℓ nhỏ / ℓ lớn", ngưỡng n_r ≤ 1 và ≤ 3, và "phân hoạch không lệch". | **Một nửa.** Đúng hướng: bỏ "vài nhóm", đưa ℓ vào. Nhưng **thiếu ngưỡng ℓ\* và một dòng chứng minh**, nên mâu thuẫn chỉ đổi hình (ℓ = 100 thắng, ℓ = 26 thua). lec13-s06-04 vẫn ghi theo khối "θ khác so bằng; ℓ nhỏ" bằng dấu chấm phẩy, trong khi lec13-s06-00 ghi "hay". Ngưỡng n_r làm **tốt**: câu 3 ở lec13-s06-05 giờ làm được ngay trong mạch. "Đòi hỏi M ≳ √(b_s b_b)" **chưa sửa**. |
| 2. Đổi lec13-s06-04 thành trang quy trình (mã giả), đặt biểu đồ ngay sau làm ví dụ chạy tay | Không làm. Biểu đồ vẫn đứng trước bảng điều kiện. | **Chưa làm.** Đây vẫn là chỗ lệch trình tự lớn nhất. |
| Biểu đồ lec13-s06-03: lý do, ℓ, p, "đệ quy" | Thêm ℓ = 100, 5, 26 màu xanh mòng két; thêm "t_S = 40 t_T" ở ô M = 3; thêm nhãn "băm đệ quy". | **Khá.** Còn thiếu: p cạnh "17 lần", phép đổi ra ms, kích thước "gấp 100", cột trộn và chỉ mục. Dòng chữ vẫn ghi "6 500, 6 000" không có đơn vị. Tiêu đề vẫn là "tốn bao nhiêu lần đọc ghi". |
| 3. Biến hai bảng thành thẻ: cột định vị, ý tưởng một câu, định nghĩa ký hiệu tại chỗ | lec13-s06-01 và lec13-s06-02 không đổi. | **Chưa làm.** Cột "Bảo đảm" vẫn ghi "đúng" bốn lần. G_s, c_s, n_h, r_0, s_0 vẫn chưa định nghĩa. Dòng chỉ mục vẫn tính bằng ms. |
| 4. Đáp án câu tự kiểm tra để ở ghi chú; sửa chỗ của bài 13.6 | lec13-s06-05 không thêm lượt bấm (**đúng luật**). lec13-s06-06 vẫn ghi "13.1–13.5 ở cuối các mục; 13.6–13.15 trong tệp bài tập". | **Một phần.** 13.6 vẫn nằm ở lec13-s03-10, chưa khớp với dòng này. |
| Không `fragment`, không ứng dụng, giữ 7 trang | Mạch không có lượt bấm, không có trang ứng dụng; vẫn 7 trang (tổng mạch 1–6 là 11 + 13 + 11 + 12 + 18 + 7 = 72). | **Đúng luật.** |

---

## Đối chiếu trình tự NT-DSFA-14

Bài toán riêng của mạch tổng kết là **chọn thuật toán**. Thuật toán chính của mạch là quy trình chọn. Các thuật toán sắp và kết nối chỉ được nhắc lại ở dạng rút gọn: ý tưởng, chi phí, điều kiện.

| Bước | Hiện trạng | Lệch |
|---|---|---|
| Bài toán | lec13-s06-00 (phụ đề) | Trang bìa nêu luôn đáp án (quy tắc) trước khi có dữ liệu. Không trang nào nhắc lại dữ liệu bảng mẫu: 100 và 400 khối, t_T, t_S, "gấp 100" là 10 000 và 40 000 khối. |
| Ví dụ | lec13-s06-03 | Đứng sau hai bảng công thức và **trước** quy tắc. Ví dụ đóng vai lời giải nhưng không gắn với quy trình nào. |
| Ứng dụng | Không có | **Đúng luật** (đã có ở lec13-s01-11). |
| Tính chất (có chứng minh) | Hai đẳng thức phân rã ở lec13-s06-01 | Hai đẳng thức này chính là lý do cho nhánh "θ có phải so bằng", nhưng lại nằm trong bảng sắp xếp. **Thiếu tính chất then chốt** (ngưỡng ℓ\* giữa theo khối và băm) và một dòng chứng minh của nó. |
| Ý tưởng | Không có | Thiếu câu "đổi mọi ứng viên ra ms; định vị bằng 40 lần truyền". |
| Mã giả và chạy tay ngay sau | lec13-s06-04 là bảng, không phải quy trình. Biểu đồ đứng trước nó. | **Lệch lớn nhất.** Không có thứ tự các câu hỏi, không có quy trình chọn cách sắp. |
| Cài đặt | Không có | Thiếu: ước lượng n_r sai thì chọn nhầm chỉ mục; khóa lệch thì băm tràn; quan hệ nhỏ làm quan hệ ngoài hoặc quan hệ dựng. Một dòng là đủ. |
| Đánh giá | Chi phí truyền ở lec13-s06-02 | Thiếu cột định vị, trong khi định vị quyết định thắng thua. Thiếu trường hợp xấu (băm tràn, đệ quy; G_s lớn). |
| Cải tiến | Các dòng lec13-s06-01 và lec13-s06-02 xếp theo thứ tự cải tiến | Không nói mỗi bước cải tiến bớt được gì so với bước trước. |
| Bài tập | lec13-s06-05 | Tốt. Mỗi câu kiểm một nhánh, và cả ba giờ đều làm được chỉ với trang của mạch. |

---

## Vấn đề còn lại theo trang

**lec13-s06-00**
- "ℓ nhỏ" và "ℓ lớn" không có ngưỡng. Ví dụ ngay trong mạch cho thấy đọc theo nghĩa thường là sai.
- "đủ bộ nhớ: băm" không khớp với nhãn "băm đệ quy" ở M = 3.
- Phụ đề hứa quy tắc chọn cách sắp nhưng không có.

**lec13-s06-01**
- Hai dòng "phân rã theo nhóm khối" và "phân hoạch băm" là tính chất của kết nối, nhưng nằm trong bảng sắp xếp.
- Dòng khối đệm không nói p tính theo K = ⌊M/b_b⌋ − 1.
- Dòng chọn thay thế: hai giả thiết chỉ khớp với hai kết quả qua thứ tự dấu chấm phẩy.
- "Bỏ lần ghi cuối" là quy ước đếm, không phải "giả thiết không được bỏ".

**lec13-s06-02**
- Cột "Bảo đảm" gần như không mang thông tin.
- Đơn vị lẫn lộn: dòng chỉ mục tính bằng ms.
- G_s, c_s, n_h, r_0, s_0 chưa định nghĩa.
- Thiếu cột định vị.
- Vai r và s đảo nhau giữa các dòng: ở theo khối, s là đăng ký học; ở băm, s là sinh viên (quan hệ dựng). Trang không nói điều này, nên sinh viên dễ thế nhầm số.

**lec13-s06-03**
- Dòng 1: "6 500, 6 000" thiếu đơn vị. Không có phép đổi ra ms.
- "t_S = 40 t_T" quá nhỏ và chỉ nằm ở một ô.
- Thiếu p cạnh 17, 3, 5 lần.
- "Gấp 100" chưa nói kích thước.
- Nhãn không đồng nhất: "mỗi khối 13 lần" so với "3 lần · lô 5".
- "ℓ = 100" và "quét s: 100 lần" lặp nhau.
- Tiêu đề không nói bài học (đếm lần thì chọn sai).

**lec13-s06-04**
- Ô theo khối dùng dấu chấm phẩy (nghĩa là "và"), trái với "hay" ở lec13-s06-00 và trái với biểu đồ.
- "Đòi hỏi: M ≳ √(b_s b_b)" mâu thuẫn với băm đệ quy ở M = 3 và với lec13-s06-02.
- Ngưỡng n_r thiếu vế so sánh (một lần quét s: 44 ms).
- Cột "Đòi hỏi" chép lại cột "Đầu vào" của lec13-s06-02.

**lec13-s06-06**
- Chỗ của bài 13.6 lệch với lec13-s03-10.

---

## Đề xuất (theo thứ tự ưu tiên, giữ đúng 7 trang)

### 1. Đặt ngưỡng ℓ\* lên trang, kèm một dòng chứng minh (sửa trước tiên)

Ở lec13-s06-04, thay ô "Chọn khi" của theo khối và của băm bằng một hệ quả. Sinh viên đã học mọi số hạng trong hệ quả này ở lec13-s04-08 và lec13-s05-13:

> **Hệ quả (đĩa từ, t_S = 40 t_T, băm một lượt).** Theo khối thắng băm khi
> ℓ ≤ ℓ\* ≈ (1 + b_r/b_s)·(3 + 80/b_b), với r là quan hệ ngoài (nhỏ).
> *Chứng minh.* Đổi mọi thứ ra lần truyền. Theo khối tốn ≈ ℓ·b_s. Băm tốn ≈ 3(b_r+b_s), cộng 2(b_r+b_s)/b_b lần định vị, mỗi lần bằng 40 lần truyền. So hai vế rồi chia cho b_s.
> *Bằng lời:* 3 là đọc, ghi, đọc lại; 80/b_b là hai lần định vị mỗi lô; băm đệ quy còn đắt hơn nữa.

Rồi kiểm ngay trên ba ô của biểu đồ. Ghi thành nhãn dưới mỗi ô của lec13-s06-03:

| Ô | ℓ | ℓ\* = 1,25·(3 + 80/b_b) | Chọn |
|---|---|---|---|
| M = 3, b_b = 1 | 100 | ≈ 104 (băm còn đệ quy nên ngưỡng thực cao hơn) | theo khối |
| M = 25, b_b = 5 | 5 | ≈ 24 | theo khối |
| Gấp 100, M = 400, b_b = 15 | 26 | ≈ 10 | băm |

Vậy "ℓ nhỏ" không phải một con số cố định. Lô của băm càng lớn thì ngưỡng càng thấp. Điều này lý giải vì sao 100 là "nhỏ" còn 26 là "lớn". Đồng thời:
- đổi ô theo khối thành "θ khác so bằng, **hoặc** ℓ ≤ ℓ\*";
- đổi "Đòi hỏi" của băm thành "so bằng; không tràn", và chuyển "M ≳ √(b_s b_b)" sang chú thích "một lượt, không đệ quy";
- ở ô chỉ mục thêm vế so sánh: "mỗi lần tra 24,6 ms (đệm rỗng) / 12,3 ms (nút trong), so với quét s 44 ms";
- sửa lec13-s06-00 cho khớp: "θ khác so bằng hay ℓ ≤ ℓ\*: theo khối · có chỉ mục, ngoài 1–3 bản ghi: chỉ mục · đã sắp: trộn · so bằng, ℓ > ℓ\*: băm".

### 2. Đảo thứ tự lec13-s06-03 và lec13-s06-04, viết quy trình thành listing ngắn, rồi để biểu đồ làm ví dụ chạy tay

**Cân trang:** chỉ đổi chỗ hai trang. Không thêm, không bỏ trang nào. Trang lec13-s06-04 mới (đứng thứ 4) gồm: một dòng dữ liệu bảng mẫu ("sinh viên 100 khối, đăng ký học 400 khối; gấp 100: 10 000 và 40 000; t_T = 0,1 ms, t_S = 4 ms"), một dòng ý tưởng ("đổi ra ms; định vị bằng 40 lần truyền"), rồi listing khoảng 8 dòng thay cho bảng:

```
CHỌN-KẾT-NỐI(r, s, θ, M)        ▷ r: quan hệ nhỏ
  nếu có chỉ mục trên s trả lời θ và n_r ≤ n*:   ▷ n* = 1 đệm rỗng, 3 nút trong
    trả DÙNG-CHỈ-MỤC
  nếu θ không là so bằng: trả THEO-KHỐI          ▷ phân rã theo nhóm khối: mọi θ
  nếu r, s đã sắp theo A: trả TRỘN
  ℓ ← ⌈b_r/(M−2)⌉;  ℓ* ← (1 + b_r/b_s)(3 + 2(t_S/t_T)/b_b)
  nếu ℓ ≤ ℓ*: trả THEO-KHỐI
  trả BĂM (BĂM-LAI nếu còn chỗ giữ s₀)            ▷ phân hoạch băm: cần so bằng
```

Hai chú thích ▷ cuối thay cho hai dòng "phân rã" và "phân hoạch băm" đang nằm ở lec13-s06-01. Thêm một dòng lưu ý cài đặt dưới listing: "ước lượng n_r sai thì chọn nhầm chỉ mục; khóa lệch thì băm tràn, phải đệ quy".

Biểu đồ đứng ngay sau listing, nên theo luật **được phép** hiện dần:
- **Bấm 1, ô M = 3:** "40 100 × 0,1 + 200 × 4 = 4 810 ms; 6 500 × 0,1 + 6 000 × 4 = 24 650 ms"; "ℓ = 100 ≤ ℓ\* ≈ 104: theo khối".
- **Bấm 2, ô M = 25:** "ℓ = 5 ≤ 24: theo khối".
- **Bấm 3, ô gấp 100:** ghi "10 000 và 40 000 khối"; "ℓ = 26 > 10: băm, nhanh 2,5 lần".

Phần sắp ở trên giữ tĩnh. Thêm "p = 8", "p = 1", "p = 2" cạnh 17, 3, 5 lần. Đổi tiêu đề thành "Trả lời vấn đề trung tâm: đếm lần, rồi đổi ra ms". Bỏ dòng "quét s: … lần" vì đã trùng với ℓ, thay bằng "ℓ·b_s = 40 000 truyền" để nối với công thức.

### 3. Làm hai bảng thành thẻ ngắn (không thêm trang)

- **lec13-s06-01 (sắp):** sau khi chuyển hai dòng phân rã sang listing, còn ba dòng. Thêm cột "Chọn khi · bảng mẫu":
  - sắp xếp–trộn: "b_r/M: số đoạn đầu · M−1: số đường; M = 3: p = 8, 25 752 ms";
  - khối đệm: "p tính với K; chọn b_b lớn nhất chưa thêm lượt: M = 25 → b_b = 5, 1 288 ms";
  - chọn thay thế: "khi số đoạn giảm một nửa bớt được một lượt: M = 3, 8 → 7 lượt".

  Như vậy lời hứa "chọn thuật toán sắp xếp" ở lec13-s06-00 được thực hiện.
- **lec13-s06-02 (kết nối):** thay cột "Bảo đảm" bằng cột **Định vị**:
  - vòng lặp lồng: n_r + b_r;
  - theo khối: 2ℓ;
  - trộn: ⌈b_r/b_b⌉ + ⌈b_s/b_b⌉;
  - băm: ≤ 2(⌈b_r/b_b⌉ + ⌈b_s/b_b⌉) + 4n_h.

  Chuyển "sắp theo A" vào ô tên thuật toán trộn. Dưới mỗi tên in một dòng ý tưởng chữ nhỏ, dùng lại đúng tiêu đề các mạch trước, để thấy chuỗi cải tiến: "một lần quét s cho cả M−2 khối", "tra thay cho quét lại", "ghép từng nhóm cùng giá trị", "chia hai quan hệ bằng cùng h", "giữ s₀ trong bộ nhớ".
  - Định nghĩa tại chỗ: "G_s: bản ghi của s cùng A", "n_h: số phân hoạch", "r₀, s₀: phân hoạch giữ trong bộ nhớ".
  - Dòng chỉ mục ghi theo lần đếm: "truyền = định vị = b_r + n_r(h_i+2)". Thế là bỏ được c_s và hết lẫn đơn vị.
  - Thêm một dòng chú thích: "theo khối: r ngoài, s trong · băm: s dựng (quan hệ nhỏ)".

### 4. Bài tập và tài liệu

- **lec13-s06-05:** giữ nguyên, không thêm lượt bấm. Đáp án để ở ghi chú:
  - câu 1: D = 40, K = 9, p = 2;
  - câu 2: theo khối, ℓ = 100, 101 000 lần truyền;
  - câu 3: 3 × 24,6 = 73,8 ms > 44 ms, nên chọn theo khối.
- **lec13-s06-06:** sửa thành "13.1–13.6 ở cuối các mục; 13.7–13.15 trong tệp bài tập", hoặc bỏ nhãn 13.6 khỏi lec13-s03-10.

---

## Chấm điểm

Vòng này có tiến bộ thật nhưng nhỏ: ℓ và t_S = 40 t_T đã lên biểu đồ, có ngưỡng n_r, và câu 3 làm được. Nhưng quy tắc "ℓ nhỏ / ℓ lớn" mâu thuẫn trực tiếp với các số ℓ trên chính biểu đồ. Quy trình chọn vẫn chưa có. Hai bảng thẻ vẫn chưa đổi. Mục Kể lại vẫn hổng ở ý tưởng, cách chạy và ngưỡng, nên ba tiêu chí có điều kiện chưa thể lên 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,0 |
| Hiểu trực quan thuật toán | 5,0 |
| Mạch dẫn dắt | 6,0 |
| Trực quan hóa | 7,0 |
| Liên kết ví dụ–toán | 6,0 |
| Cân bằng trực giác–chứng minh | 5,5 |
| Từ lý thuyết đến thuật toán | 6,0 |

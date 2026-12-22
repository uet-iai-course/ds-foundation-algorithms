# Nhận xét của Claude CLI (thay Codex): mạch 5 "Kết nối dùng chỉ mục, trộn, băm và băm lai", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `683b6b9` cộng thay đổi chưa commit; 18 trang (lec13-s05-00, lec13-s05-01, lec13-s05-02, lec13-s05-03, lec13-s05-04, lec13-s05-05, lec13-s05-06, lec13-s05-07, lec13-s05-08, lec13-s05-09, lec13-s05-10, lec13-s05-11, lec13-s05-12, lec13-s05-13, lec13-s05-14, lec13-s05-15, lec13-s05-16, lec13-s05-17).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Kết nối dùng chỉ mục, trộn, băm và băm lai" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Phần giảng đang đúng trần 72 trang (NT-DSFA-15): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Cải tiến và thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1. Không `fragment` ngoài ví dụ chạy tay ngay sau listing.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 18 trang của phần này, đúng thứ tự trình chiếu (lec13-s05-00, lec13-s05-01, lec13-s05-02, lec13-s05-03, lec13-s05-04, lec13-s05-05, lec13-s05-06, lec13-s05-07, lec13-s05-08, lec13-s05-09, lec13-s05-10, lec13-s05-11, lec13-s05-12, lec13-s05-13, lec13-s05-14, lec13-s05-15, lec13-s05-16, lec13-s05-17), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 5: Kết nối dùng chỉ mục, trộn, băm và băm lai (lec13-s05-00 → lec13-s05-17)

Bản này đã lấp được nhiều chỗ mà lần trước sinh viên không kể lại được: số "+2", việc chọn n_h, lý do h′ ≠ h, định nghĩa v_k, nhãn hàm h. Vẫn còn ba nhóm vấn đề:

- **Lời hứa của mạch không khớp với số liệu.** Trên bảng ở trang cuối, băm lai không thắng cách nào.
- **Thuật toán chính (kết nối băm) chưa đi đủ vòng.** Thiếu trang cài đặt và trang tính đúng, trong khi thuật toán phụ (trộn) lại có trang tính đúng.
- **Mô hình chi phí của băm mâu thuẫn với chính lời giải ở s05-12.**

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 18 trang, cộng với những gì mạch 1–4 đã dạy.)*

### 1. Ý đồ của phần này

Mạch 4 đã cho kết nối theo khối, dùng được với mọi θ, nhưng quét lại `s` nhiều lần. Mạch 5 đưa ra bốn cách ghép, mỗi cách tận dụng một đặc điểm của dữ liệu:
- có chỉ mục trên `s` và `r` còn ít bản ghi;
- hai bảng đã sắp;
- điều kiện là so bằng, nên chia được cả hai bảng bằng một hàm băm;
- còn thừa bộ nhớ trong lúc phân hoạch.

Phần này đi theo thứ tự: tra chỉ mục → trộn → băm → băm lai.

Trang s05-00 hứa "mỗi cách thắng kết nối theo khối trong một trường hợp". Từ mặt trang, sinh viên chỉ kiểm được một phần lời hứa này:
- **Chỉ mục:** thắng khi n_r ≤ 3 (s05-04). Kiểm được.
- **Trộn:** đã sắp thì 2 050 ms. Nhưng mốc 4 810 ms của kết nối theo khối không có trên s05-05 hay s05-09; năm trang sau, ở s05-14, mới xuất hiện.
- **Băm:** chỉ thắng ở dòng "gấp 100" (s05-14).
- **Băm lai:** thua cả băm với lô 5 lẫn kết nối theo khối ở s05-17.

→ Băm lai có lợi trong trường hợp nào: **không rút ra được từ trang chiếu** (lec13-s05-00, lec13-s05-17).

### 2. Từng phương pháp

**a) Kết nối dùng chỉ mục (s05-01 → s05-04)**
- *Ý tưởng:* mỗi bản ghi của `r` tra chỉ mục trên `s` để lấy đúng các bản ghi khớp, thay vì quét lại cả `s`.
- *Từng bước:*
  - Đọc `r` theo khối.
  - Với mỗi bản ghi, đi từ gốc B+-Tree xuống lá. Ba tầng trong đã ở bộ đệm, nên chỉ tốn một lần đọc lá.
  - Theo con trỏ ở lá tới các khối rải rác của bảng đăng ký học. Mỗi sinh viên có 2 lượt đăng ký, nằm ở 2 khối khác nhau.
  - Ghép rồi xuất.
- *Vì sao giải được vấn đề:* sau phép chọn chỉ còn 2 sinh viên. Hai lần tra tốn 6 lần đọc, 24,6 ms, so với quét 400 khối mất 44 ms.
- *Khác kết nối theo khối:* không quét `s`. Chi phí tăng theo số bản ghi n_r, không theo b_s.
- *Kể được nhờ bản sửa:* số "+2" (ngoặc "2 lượt đăng ký"); "2 sinh viên" đến từ đâu (nhãn "sau phép chọn"); dòng "2 sinh viên ở bộ nhớ" không có phần (1); hai ngưỡng n_r ≤ 3 (44/12,3) và n_r ≤ 1 (44/24,6).
- *Chỗ hổng:*
  - Dòng 5 000 sinh viên (123 410 ms) không được đặt cạnh con số nào. Kết luận "r lớn thì chỉ mục thua theo khối 25 lần" **không rút ra được từ trang chiếu** (lec13-s05-04).
  - Bảng chạy tay ở s05-03 chỉ ra kết quả ghép, giống hệt hình s01-09. Không thấy mỗi lần tra đọc bao nhiêu khối. f7 và q6 ghi "—", sinh viên dễ hiểu nhầm là không tốn gì, trong khi mỗi lần vẫn tốn một lần tra (lec13-s05-03).

**b) Kết nối trộn (s05-05 → s05-09)**
- *Ý tưởng:* hai bảng đã sắp theo A thì bản ghi cùng giá trị nằm liền nhau, nên đi song song một lượt như TRỘN và ghép theo từng nhóm.
- *Từng bước:*
  - Ở `s`, lấy nhóm các bản ghi liên tiếp cùng giá trị v.
  - Ở `r`, dời con trỏ qua các bản ghi nhỏ hơn v.
  - Ghép mọi bản ghi của `r` có giá trị v với cả nhóm.
  - Lặp lại tới khi `s` hết.
- *Vì sao giải được vấn đề:* mỗi khối chỉ đọc một lần: 500 lần truyền, 2 050 ms, thay vì quét bảng đăng ký học 100 lần.
- *Khác chỉ mục:* không cần chỉ mục, cần thứ tự. Đọc tuần tự và ghép theo nhóm, không tra từng bản ghi.
- *Kể được:* bất biến ở s05-08, vì v_k nay đã có chú thích ở s05-06. Bảng chạy tay ở s05-07 cũng rõ.
- *Chỗ hổng:*
  - Vì sao mỗi nhóm G_s phải vừa bộ nhớ: **không rút ra được từ trang chiếu** (lec13-s05-06). Mã giả không nói rằng G_s được duyệt lại cho mỗi t_r cùng giá trị.
  - "Chưa sắp thì trộn (34 654 ms) thua theo khối (4 810 ms) khoảng 7 lần": **không rút ra được từ trang chiếu** (lec13-s05-09).
  - 7 200 = 6 800 + 400: nhãn "sắp, ghi r" có gợi ý, nhưng sinh viên phải nhớ con số 6 800 ở s02-11. Hai số 1 400 / 1 268 của `s` phải tự tính (D = 34, p = 6).

**c) Kết nối băm (s05-10 → s05-14)**
- *Ý tưởng:* chia hai bảng bằng cùng hàm băm h. Bản ghi khớp có cùng A nên rơi vào cùng số phân hoạch. Chỉ cần ghép từng cặp nhỏ r_i, s_i.
- *Từng bước:*
  - Đọc `s`, bỏ mỗi bản ghi vào lô ra theo h; lô đầy thì ghi ra đĩa. Làm như vậy với `r`.
  - Với mỗi i, nạp s_i vào một bảng băm theo h′. Phải dùng h′ khác h, vì mọi bản ghi của s_i có cùng giá trị h.
  - Đọc r_i từng khối. Mỗi bản ghi tra thùng h′, so A, khớp thì xuất.
- *Vì sao giải được vấn đề:* mỗi khối chỉ đọc, ghi, đọc lại (3 lần) và không phải sắp. Phần chia chỉ tốn 1 000 lần truyền, so với 8 600 lần của việc sắp.
- *Khác trộn:* thay "sắp" bằng "chia theo h"; chỉ ghép trong cùng một cặp.
- *Kể được nhờ bản sửa:*
  - Chọn n_h = 5 khi M = 20: n_h ≥ ⌈100/20⌉ và (5+1)·3 = 18 ≤ 20.
  - Lý do h′ ≠ h.
  - Nhãn h có "a = 1, d = 4".
  - Phân hoạch đệ quy là gì; tràn bảng băm là gì.
- *Chỗ hổng:*
  - **Mâu thuẫn bộ nhớ.** Lời giải ở s05-12 nói s_i phải vừa bộ nhớ và DÒ đọc r_i từng khối, tức là cần thêm ít nhất một khối đệm dò. Nhưng mô hình n_h ≥ ⌈b_s/M⌉ ở s05-13 lại cho phép s_i = M. Thực tế: M = 20 thì s_i = 20; "gấp 100" thì s_i = 400 = M; ở s05-17 thì s_i = 25 = M. Không còn chỗ cho đệm dò (lec13-s05-12, s05-13, s05-14, s05-17).
  - Lý do của các số hạng 2n_h trong bảng chi phí: **không rút ra được từ trang chiếu** (lec13-s05-13).
  - "M cỡ √(b_s b_b)" chỉ có kết luận, không có một dòng suy ra (lec13-s05-13).
  - Cách ra 6 500 / 6 000 của dòng "băm, đệ quy": trang có số phần mỗi lượt nhưng không có điều kiện dừng và số lượt. **Không rút ra được từ trang chiếu** (lec13-s05-14).
  - Vì sao kết nối băm không sót, không trùng cặp: chỉ có câu "Bảo đảm: cặp khớp cùng h" (s05-11). **Không rút ra được từ trang chiếu**.
  - s05-17 ghi băm b_b = 1 là 1 500 / 1 010, nhưng công thức ở s05-13 cho ≤ 1 520 / ≤ 1 020. Trang không nói rằng chia hết thì bỏ được 2n_h.

**d) Kết nối băm lai (s05-15 → s05-17)**
- *Ý tưởng:* lúc phân hoạch còn trống 19 khối, dùng chúng để giữ s_0 trong bộ nhớ. Bản ghi của `r` thuộc phân hoạch 0 dò ngay, không ra đĩa.
- *Từng bước:*
  - Phân hoạch `s`: bản ghi có h = 0 chèn vào W_0, phần còn lại ghi ra đĩa.
  - Phân hoạch `r`: bản ghi có h = 0 tra W_0 và xuất ngay.
  - Dựng và dò các phân hoạch 1 … n_h−1 như kết nối băm.
- *Vì sao giải được vấn đề:* bớt 2(80 + 20) = 200 lần truyền.
- *Khác kết nối băm:* bộ nhớ trống chứa dữ liệu thay vì bỏ phí; chỉ còn n_h − 1 lô ra.
- *Kể được nhờ bản sửa:* hai nhãn "lô lớn: bớt định vị" và "giữ s₀: bớt truyền" ở s05-15.
- *Chỗ hổng:*
  - Số 908 lần định vị: **không rút ra được từ trang chiếu** (lec13-s05-17).
  - Dải giữa của hình s05-15 có 1 lô vào và 4 lô ra, tức n_h = 4, trong khi tiêu đề trang ghi n_h = 5. Không có nhãn nào giải thích (lec13-s05-15).
  - Vì sao chọn n_h = 5 trong khi ⌈100/25⌉ = 4: sinh viên tự kiểm được (n_h = 4 thì s_0 = 25 > 21), nhưng trang không nói.
  - Băm lai có lợi khi nào: **không rút ra được từ trang chiếu** (lec13-s05-17).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ không kể được |
|---|---|---|
| b_r(t_S+t_T) + n_r·c_s, c_s = (h_i+2)(t_S+t_T) (s05-04) | (1) Đọc từng khối của `r`. (2) Mỗi bản ghi của `r` tra một lần: h_i nút của cây cộng 2 khối dữ liệu (2 lượt đăng ký), mỗi khối một lần định vị và một lần truyền. Nút trong đã ở bộ đệm thì chỉ còn 3 khối. So với 44 ms để biết khi nào chỉ mục thắng. | Vì sao mỗi khối của `r` cần một lần định vị riêng (vì xen với các lần tra) không ghi trên trang. Dòng 5 000 sinh viên không có mốc để so. |
| b_r+b_s; ⌈b_r/b_b⌉+⌈b_s/b_b⌉ (s05-09) | Mỗi khối đọc một lần. Đọc xen kẽ hai bảng nên mỗi lô một lần định vị. | Chữ "xen kẽ" không có trên trang; sinh viên phải suy ra từ s02-10. |
| r⋈s = ∪ r_i⋈s_i (s05-10) | Ghép cả hai bảng bằng cách gộp các phép ghép từng cặp cùng chỉ số. | Chứng minh một dòng (A bằng nhau ⇒ h bằng nhau) chỉ có dưới dạng nhãn "cùng A, cùng h" trên hình. Chấp nhận được, nhưng chưa thành mệnh đề. |
| (n_h+1)b_b ≤ M (s05-11) | Một lô vào cộng n_h lô ra phải vừa bộ nhớ (theo PHÂN-HOẠCH). | — |
| n_h ≥ ⌈b_s/M⌉ ⇒ M cỡ √(b_s b_b) (s05-13) | Mỗi s_i khoảng b_s/n_h khối, phải vừa M. | Không có bước suy ra √. Mâu thuẫn với khối đệm dò (xem 2c). |
| Bảng chi phí băm, tổng ≤ 3(b_r+b_s)+4n_h (s05-13) | Mỗi khối đọc, ghi, đọc lại. | 2n_h ở (2) là khối ghi dở của mỗi phân hoạch; 2n_h định vị ở (3) giả thiết mỗi phân hoạch nằm liền. Cả hai **không có trên trang**. |
| ⌊M/b_b⌋−1 phần mỗi lượt (s05-14) | Phân hoạch đệ quy chia mỗi phần thành ngần ấy phần. | Điều kiện dừng và số lượt (6 lượt khi M = 3) không có, nên không ra được 6 500 / 6 000. |
| s_0 vừa M − n_h·b_b (s05-16) | Phần bộ nhớ còn lại sau 1 lô vào và n_h−1 lô ra. Đối chiếu được với dải 20 + 1 + 4 ở s05-15. | — |
| 3(b_r+b_s) − 2(b_r0+b_s0) (s05-16) | Phân hoạch 0 không ghi ra, không đọc lại. | Không có công thức số lần định vị tương ứng (908). |

**Tóm lại:** sinh viên kể lại được ý tưởng và cách chạy của cả bốn thuật toán. Còn ba chỗ phải sửa trước:
1. Băm lai có lợi khi nào, và lời hứa ở s05-00.
2. Mâu thuẫn s_i = M với khối đệm dò.
3. Các số hạng 2n_h, 908, 6 500 / 6 000 chưa có nguồn gốc trên trang.

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| # | Đề xuất trước | Hiện trạng | Đánh giá |
|---|---|---|---|
| 1 | Thêm trang "Chọn n_h" (s05-13) | Một phần | Hai điều kiện và "M cỡ √(b_s b_b)" đã vào dòng *Mô hình* ở s05-13. Không thêm trang, hợp lý với trần trang. Còn thiếu một dòng suy ra √. |
| 2 | Số liệu s_i = M trái với "không tràn" | Chưa | Nay còn lộ rõ hơn, vì n_h ≥ ⌈b_s/M⌉ đã viết ra trên trang. |
| 3 | Lý do h′ ≠ h (s05-11, s05-12) | Đã làm phần chữ | Chú thích trong DỰNG rõ và gọn. Hình s05-12 chưa chia W_i thành thùng theo h′. |
| 4 | Phân hoạch đệ quy, tràn (s05-14) | Một phần | Có hai dòng định nghĩa. Chưa có cách ra 6 500 / 6 000. Định nghĩa lại đặt sau bảng đã dùng "băm, đệ quy". |
| 5 | "+2", "2 sinh viên", phần (1) (s05-01, s05-04) | Đã làm, tốt | Ngoặc "2 lượt đăng ký", nhãn "sau phép chọn", dòng "2 sinh viên ở bộ nhớ". |
| 6 | Nhãn h, a = 1 (s05-10) | Đã làm | s05-12 vẫn ghi "chữ cái mod 3"; chấp nhận được vì cách đó một trang. |
| 7 | Định nghĩa v_k (s05-08) | Đã làm, chưa chính xác | Chú thích "v_k: nhóm thứ k" nên là "giá trị A của nhóm thứ k". |
| 8 | Giải thích 7 200 (s05-09) | Một phần | Có nhãn "sắp, ghi r", chưa có "6 800 + 400". |
| 9 | Mốc theo khối trên các trang chi phí | Một phần | s05-14 và s05-17 có dòng "theo khối"; s05-04 và s05-09 vẫn thiếu. |
| 10 | Câu chuyển tiếp chỉ mục → trộn (s05-05) | Chưa | — |
| 11 | Băm lai: hai cách dùng bộ nhớ trống, kết luận | Một phần | Nhãn trên hình s05-15 tốt. "Diễn giải" ở s05-17 mới nêu hiện tượng (định vị chiếm 3 632 ms), chưa kết luận. s05-00 chưa sửa. |
| 12 | Tách cột bảng s05-14 | Đã làm | Đọc dễ hơn hẳn. |
| 13 | Bộ đếm lần đọc ở s05-03 | Chưa | Xem đề xuất bỏ trang này ở dưới. |
| 14 | Con trỏ chạy trên hình ở s05-07 | Chưa | Bảng hiện dần đã đủ dùng. |
| 15 | Bộ đếm 3 × 12 = 36 ở s05-12; ghi tên kết quả a3A | Một phần | Tên kết quả đã sửa; bộ đếm chưa có. |
| 16 | Chạy tay băm lai; đổi tên thủ tục | Chạy tay không làm: **đúng** với quy tắc mới (cải tiến đi vòng rút gọn). Đổi tên: chưa | Mã giả vẫn chưa đầy đủ (xem mục dưới). |
| 17 | Trang tính đúng kết nối băm | Chưa | Lệch trình tự lớn nhất còn lại. |
| 18 | Trang cài đặt | Chưa | Các ý cài đặt nằm rải rác ở s05-11, s05-13, s05-14. |
| 19 | Trang ứng dụng | Không làm: **đúng** | Ứng dụng của bài toán kết nối đã nêu một lần ở s01-11. |
| 20 | Bài tập ra trang riêng | Chưa | Vẫn chỉ một dòng dưới bảng ở s05-17. |
| — | Hiện dần cho hình và bảng chi phí | Không làm: **đúng** | Quy tắc chỉ cho fragment ở ví dụ chạy tay ngay sau mã giả. |

Tổng kết: 5 đề xuất làm tốt, 8 làm một phần, 6 chưa làm, 3 không làm và đúng là không nên làm (16a, 19, hiện dần). Phần đã làm tập trung đúng vào các chỗ "không rút ra được" ở mức một dòng chữ. Phần chưa làm là các thay đổi về cấu trúc: tính đúng và cài đặt của băm, bài tập, kết luận cho băm lai.

---

## Đối chiếu trình tự NT-DSFA-14

Cách phân vai đề nghị:
- **Kết nối băm là thuật toán chính:** có tính chất phân rã và là cách thắng khi bảng lớn.
- **Chỉ mục và trộn là thuật toán phụ.**
- **Băm lai là cải tiến của băm.**

| Bước | Chỉ mục (phụ) | Trộn (phụ) | Băm (chính) | Băm lai (cải tiến) |
|---|---|---|---|---|
| Bài toán | s01-09 ✓ | s01-09 ✓ | s01-09 ✓ | — |
| Ví dụ / động cơ | s05-01 ✓ | s05-05 ✓ | s05-10 ✓ | s05-15 ✓ |
| Ứng dụng | s01-11 ✓ (đúng quy tắc) | ✓ | ✓ | ✓ |
| Tính chất + chứng minh | — | — | s05-10: có mệnh đề, **thiếu chứng minh một dòng** và không gọi lại s04-01 | — |
| Ý tưởng | s05-01 ✓ | s05-05 ✓ | s05-10 ✓ | s05-15 ✓ |
| Mã giả có hàm con | s05-02 ✓ | s05-06 ✓ | s05-11 ✓ | s05-16 **chưa đầy đủ** |
| Chạy tay ngay sau mã giả | s05-03 (thừa so với vòng rút gọn) | s05-07 (thừa) | s05-12 ✓ | không cần |
| Cài đặt | — | — | **thiếu** | — |
| Bất biến | — | s05-08 (thừa) | **thiếu** | — |
| Thời gian, bộ nhớ | s05-04 ✓ | s05-09 ✓ | s05-13 ✓ (√ chỉ có kết luận) | s05-16: chỉ lần truyền, **thiếu định vị** |
| Tốt / xấu / trung bình | s05-04 (đệm rỗng / nút trong) | s05-09 (đã sắp / chưa sắp) | **chưa gọi tên** | — |
| Cải tiến | — | — | s05-15 → s05-17 ✓ | — |
| Bài tập cuối mạch | — | — | **thiếu** | một dòng ở s05-17 |

### Các chỗ lệch trình tự

1. **Ngược vai giữa thuật toán chính và phụ.** Trộn (phụ) có chạy tay và trang tính đúng (s05-07, s05-08). Băm (chính) không có bất biến, không có trang cài đặt.
2. **Băm thiếu bước cài đặt.** Các ý cài đặt nằm rải rác: h′ ≠ h ở chú thích s05-11, cách chọn n_h ở dòng *Mô hình* s05-13, đệ quy và tràn ở hai dòng cuối s05-14. Không có ý nào về chọn quan hệ nhỏ làm quan hệ dựng, hay về việc ghi mỗi phân hoạch thành vùng liền (lý do của 2n_h).
3. **Dùng trước, định nghĩa sau.** "không tràn" xuất hiện ở s05-11 nhưng tới s05-14 mới định nghĩa. Dòng "băm, đệ quy" trong bảng s05-14 đứng trước dòng định nghĩa phân hoạch đệ quy.
4. **Tốt / xấu / trung bình của băm chưa được gọi tên.**
   - Tốt nhất: `s` vừa bộ nhớ, chi phí b_r + b_s.
   - Trung bình: băm đều, 3(b_r+b_s).
   - Xấu nhất: khóa lệch, dẫn đến tràn hoặc phải đệ quy.
5. **Tính chất ở s05-10 chưa có chứng minh một dòng.** Tính chất "chỉ cặp cùng g(A) khớp" đã nêu ở s04-01 nhưng không được gọi lại.
6. **Mã giả của cải tiến chưa đầy đủ** (s05-16):
   - hai thủ tục cùng tên PHÂN-HOẠCH-LAI nhưng khác tham số;
   - "KẾT-NỐI-BĂM với PHÂN-HOẠCH-LAI" không phải một thủ tục có tên và tham số;
   - độ phức tạp chỉ có số lần truyền.
7. **Bài tập cuối mạch** chỉ là một dòng ở s05-17 và chỉ hỏi về băm lai, không có câu nào cho thuật toán chính. Mạch 2, 3, 4 đều có trang bài tập riêng (s02-12, s03-10, s04-11).
8. **Thuật toán phụ đi quá vòng rút gọn:** s05-03 với chỉ mục; s05-07 và s05-08 với trộn. Các trang này chiếm chỗ của phần còn thiếu ở thuật toán chính.
9. **Đúng quy tắc:** ứng dụng không lặp lại; fragment chỉ có ở ba trang chạy tay (s05-03, s05-07, s05-12). Ở s05-12, theo `mach.md`, "Lời giải" hiện ở lượt bấm 2, trong khi hình còn lớp hiện sau đó. Nên kiểm lại và để lời giải ở lượt bấm cuối.

---

## Còn cần sửa (xếp theo ưu tiên)

### A. Ý đồ: khi nào dùng cách nào (không thêm trang)

1. **s05-00, sửa lời hứa** cho khớp số liệu. Ví dụ: "Ba cách ghép thắng kết nối theo khối trong một trường hợp: `r` còn vài bản ghi và có chỉ mục; hai bảng đã sắp; hai bảng lớn hơn nhiều so với bộ nhớ. Băm lai bớt thêm lần truyền."
2. **s05-04, đặt mốc so sánh.** Sửa dòng *Trực quan*: "5 000 sinh viên: 123 410 ms, chậm hơn theo khối (4 810 ms, M = 3) khoảng 25 lần. Chỉ thắng quét khi n_r ≤ 3 (nút trong ở bộ đệm), n_r ≤ 1 (bộ đệm rỗng)."
3. **s05-05, dòng động cơ:** "5 000 sinh viên: tra chỉ mục 123 410 ms; theo khối, M = 3: quét bảng đăng ký học 100 lần, 4 810 ms. Nếu hai bảng đã sắp theo ID thì sao?"
4. **s05-09, dòng *Trực quan*:** "đã sắp 2 050 ms < theo khối 4 810 ms < chưa sắp 34 654 ms; phần sắp chiếm 8 600 trong 9 100 lần truyền."
5. **s05-17, kết luận cho băm lai.** Sửa "Diễn giải": "Cùng 19 khối trống: dùng làm lô 5 bớt 794 lần định vị (4 190 → 1 015,6 ms); giữ s_0 chỉ bớt 200 lần truyền và 102 lần định vị (4 190 → 3 762 ms). Tính theo số lần truyền thì băm lai ít nhất (1 300); tính theo thời gian trên đĩa từ thì lô lớn lợi hơn. Bảng mẫu nhỏ so với M = 25 nên theo khối thắng (250 ms)." Thêm dòng định vị: "1 010 − (80 + 20) − 2 = 908", nhờ đó số 908 có nguồn gốc.
6. **s05-15, sửa hình:** ghi "n_h = 4" cạnh dải giữa; đặt tiêu đề hình "Hai cách dùng 19 khối trống".

### B. Mâu thuẫn và số liệu chưa có nguồn gốc (không thêm trang)

7. **s05-13, khối đệm dò.** Thêm vào dòng *Mô hình*: "bỏ qua khối đệm dò và khối ra: s_i ≤ M". Như vậy khớp với s07-09 và giữ nguyên mọi số liệu. Ở lời giải s05-12, thêm "(mô hình chi phí bỏ qua 2 khối này)". Cách khác là chọn n_h ≥ ⌈b_s/(M−2)⌉, nhưng như vậy phải tính lại s05-14, s05-17, s06-03.
8. **s05-13, thay dòng *Trực quan* bằng hai dòng:**
   - "(⌈b_s/M⌉+1)·b_b ≤ M ⇒ M² ≳ b_s·b_b; b_s = 100, b_b = 3: √300 ≈ 17,3 ≤ 20 ✓."
   - "2n_h ở (2): mỗi phân hoạch của `r`, `s` có tối đa 1 khối ghi dở; 2n_h ở (3): mỗi r_i, s_i nằm liền, một lần định vị; chia hết thì không có khối ghi dở (s05-17: 1 500, 1 010)."
9. **s05-14, dòng "băm, đệ quy".** Ở cột n_h ghi "2 × 6 lượt". Thay hai dòng định nghĩa (chuyển sang trang cài đặt, mục 12) bằng phép tính: "M = 3: mỗi lượt chia đôi, 100 → 50 → 25 → 13 → 7 → 4 → 2 ≤ M sau 6 lượt; truyền 6·(500 + 500) + 500 = 6 500; định vị mỗi khối mỗi lần đọc, ghi: 6 000."
10. **s05-06, hai chú thích:** sửa "v_k: giá trị A của nhóm thứ k"; thêm "▷ G_s được duyệt lại cho mỗi t_r cùng giá trị, nên phải vừa bộ nhớ".

### C. Hoàn thiện vòng của thuật toán chính

11. **s05-10, thêm chứng minh một dòng.** Thay "(1) chỉ cặp cùng i" bằng "(1) chỉ cặp cùng i: t_r.A = t_s.A ⇒ h(t_r.A) = h(t_s.A) (lec13-s04-01); các phân hoạch rời nhau nên không cặp nào xuất hai lần." Không thêm trang.
12. **Trang mới "Cài đặt và tính đúng: kết nối băm"**, đặt ngay sau s05-12, trước s05-13.
    - *Cài đặt:*
      - lấy quan hệ nhỏ làm quan hệ dựng;
      - h′ ≠ h;
      - n_h = ⌈b_s/M⌉, dự trù thêm khi khóa lệch;
      - ghi mỗi phân hoạch thành vùng liền, nên dựng và dò mỗi phân hoạch chỉ một lần định vị;
      - tràn: chia riêng s_i quá lớn bằng một hàm băm khác; (n_h+1)·b_b > M thì phải phân hoạch đệ quy (chuyển hai dòng từ s05-14 sang đây).
    - *Tính đúng:* bất biến "sau cặp i đã xuất (r_0⋈s_0) ∪ … ∪ (r_i⋈s_i)". Khởi tạo: rỗng. Duy trì: DÒ tra thùng h′ rồi so A, nên xuất đúng r_i⋈s_i. Kết thúc: i = n_h − 1, theo phân rã ở s05-10.
    - *Trường hợp:* tốt nhất `s` vừa bộ nhớ (b_r + b_s); trung bình băm đều (3(b_r+b_s)); xấu nhất khóa lệch (tràn, đệ quy).
    - **Trang được bỏ: s05-03** (chạy tay kết nối dùng chỉ mục). Chỉ mục là thuật toán phụ, chỉ cần vòng rút gọn, và bảng ở s05-03 lặp lại kết quả của s01-09. Thêm vào s05-04 một dòng: "Ví dụ nhỏ (s01-09): 7 lần tra, f7 và q6 vẫn tốn một lần tra; cL không được đọc."
    - *Phương án thay thế*, nếu muốn giữ s05-03: bỏ s05-08 và rút bất biến của trộn thành một dòng "Bảo đảm" ở s05-06, giống cách s05-02 làm với chỉ mục.
13. **s05-16, mã giả đầy đủ:**
    ```
    KẾT-NỐI-BĂM-LAI(r, s)
      W₀, s₁, …, s[nₕ−1] ← PHÂN-HOẠCH-GIỮ(s)        ▷ giữ s₀
      r₁, …, r[nₕ−1] ← PHÂN-HOẠCH-DÒ(r, W₀)         ▷ dò r₀ ngay
      với i ← 1..nₕ − 1: Wᵢ ← DỰNG(sᵢ); DÒ(rᵢ, Wᵢ)
    ```
    Hai hàm con PHÂN-HOẠCH-GIỮ và PHÂN-HOẠCH-DÒ giữ nguyên dòng mô tả "như PHÂN-HOẠCH, nhưng …".

### D. Trực quan hóa ở trang chạy tay (fragment được phép)

14. **s05-12:**
    - Chia ngăn W_1 thành thùng theo h′ = (thứ tự chữ cái) mod 5: aA ở thùng 1, mB ở thùng 3, dN ở thùng 4. Khi a3 dò, tô thùng 1 để thấy a3 chỉ so với aA. Đặt cạnh một ô nhỏ "nếu dùng h: cả ba vào thùng 1". Đây là hình minh họa trực tiếp cho lý do h′ ≠ h.
    - Thêm bộ đếm theo lượt bấm "đọc 12 · ghi 12 · đọc lại 12 = 36 = 3 × (7 + 5)". Đây là phiên bản thu nhỏ của 3(b_r+b_s) ở s05-13.
    - Đưa "Lời giải" ra lượt bấm cuối.
15. **s05-07:** thêm vào dòng cuối (đã ở lượt bấm 6) "mỗi bản ghi của `r`, `s` đọc một lần: 7 + 5, tức b_r + b_s".

### E. Bài tập cuối mạch (không thêm trang)

16. **s05-17:** đổi tiêu đề thành "Ví dụ và bài tập: kết nối băm, băm lai, M = 25". Ngoài 13.5, thêm một câu cho thuật toán chính: "b_s = 100, M = 12: cần mấy phân hoạch? b_b = 1 hay 2 thì một lượt phân hoạch là đủ?" Đáp án: n_h ≥ 9; (9+1)·1 = 10 ≤ 12 nên b_b = 1 được; (9+1)·2 = 20 > 12 nên b_b = 2 không được.

### Ngân sách trang

| Thay đổi | Trang |
|---|---|
| Thêm "Cài đặt và tính đúng: kết nối băm" (sau s05-12) | +1 |
| Bỏ s05-03, gộp một dòng vào s05-04 | −1 |
| Các mục còn lại (1–11, 13–16): sửa trên trang có sẵn | 0 |
| **Tổng** | **0** (mạch vẫn 18 trang; bài giảng vẫn 72 trang) |

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

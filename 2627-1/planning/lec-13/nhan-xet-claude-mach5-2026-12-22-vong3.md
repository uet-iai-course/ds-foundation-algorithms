# Nhận xét của Claude CLI (thay Codex): mạch 5 "Kết nối dùng chỉ mục, trộn, băm và băm lai", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `6c19c1e`; 18 trang (lec13-s05-00, lec13-s05-01, lec13-s05-02, lec13-s05-03, lec13-s05-04, lec13-s05-05, lec13-s05-06, lec13-s05-07, lec13-s05-08, lec13-s05-09, lec13-s05-10, lec13-s05-11, lec13-s05-12, lec13-s05-13, lec13-s05-14, lec13-s05-15, lec13-s05-16, lec13-s05-17).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

**Tóm tắt.** Lần này tác giả sửa chủ yếu công thức và số liệu trên các trang có sẵn, và làm khá tốt:
- lời hứa ở s05-00 đã khớp với số liệu;
- mô hình chi phí của băm hết mâu thuẫn với khối đệm dò;
- 908, 6 500 và điều kiện $M^2 \ge b_s b_b + M b_b$ đã có phép tính trên trang;
- chú thích "$G_s$ duyệt lại" đã có.

Ba nhóm việc vẫn gần như chưa làm:
1. **Các câu đặt mốc so sánh** với kết nối theo khối ở s05-04, s05-05, s05-09.
2. **Hình** ở s05-12 và s05-15.
3. **Cấu trúc**: kết nối băm chưa có trang cài đặt và tính đúng; mã giả băm lai chưa đầy đủ; mạch chưa có trang bài tập.

Lần này còn lộ thêm hai vấn đề mới:
- **Đổi vai $r$/$s$ mà trang không báo.** Ở phần chỉ mục, $r$ là sinh viên; từ s05-09 trở đi, $r$ là đăng ký học.
- **Hình s05-12 vẽ cả $r_1$ nằm trong đệm dò**, trái với lời giải ngay bên dưới.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 18 trang, cộng với những gì mạch 1–4 đã dạy.)*

### 1. Ý đồ của phần này

Mạch 4 dừng ở kết nối theo khối: dùng được với mọi θ, nhưng phải quét lại quan hệ trong nhiều lần (M = 3 thì quét bảng đăng ký học 100 lần). Mạch 5 đưa ra ba cách tìm cặp khớp mà không quét lại quan hệ trong, mỗi cách cần một điều kiện (s05-00):
- tra chỉ mục khi $r$ chỉ còn vài bản ghi;
- trộn khi hai bảng đã sắp;
- chia hai bảng bằng cùng một hàm băm.

Cuối mạch là băm lai, dùng phần bộ nhớ còn trống khi phân hoạch.

Lời hứa ở s05-00 nay đã khớp với số liệu, vì nó không còn hứa "thắng". Tuy vậy, "mỗi cách cần một điều kiện" lại không nói điều kiện đó là gì. Với băm, sinh viên chỉ đoán được điều kiện "chỉ dùng cho so bằng" qua dòng $t_r.A=t_s.A \Rightarrow h(t_r.A)=h(t_s.A)$ (s05-10); không trang nào nói thẳng.

Sinh viên kiểm được trên trang khi nào mỗi cách thắng kết nối theo khối:
- **Chỉ mục:** thắng khi $n_r\le3$ (s05-04).
- **Băm:** thua khi M = 20, nhanh hơn 2,5 lần ở dòng "gấp 100" (s05-14).
- **Trộn:** mốc 4 810 ms của kết nối theo khối không có trên s05-05 hay s05-09.

Hai câu sau **không rút ra được từ trang chiếu**:
- "Trộn đã sắp (2 050 ms) thắng theo khối, chưa sắp (34 654 ms) thua khoảng 7 lần" (lec13-s05-09).
- "Băm lai đáng dùng khi nào" (lec13-s05-17). Trang cuối chỉ nói "lô 5 lợi hơn giữ $s_0$", nên sinh viên sẽ hỏi học băm lai để làm gì.

### 2. Từng phương pháp

**a) Kết nối dùng chỉ mục (s05-01 → s05-04)**
- *Ý tưởng:* mỗi $t_r$ đi theo chỉ mục trên $s$ xuống đúng các $t_s$ khớp, thay vì quét cả $s$.
- *Từng bước:*
  - Đọc $r$ theo khối.
  - Với mỗi $t_r$, tra cây (TÌM, TÌM-KHOẢNG hay TRA-BĂM-TĨNH) để lấy tập $T$.
  - Ghép $t_r$ với từng $t_s$ trong $T$ rồi xuất.
  - Ở hình s05-01: ba tầng trong đã ở bộ đệm, nên mỗi lần tra chỉ đọc 1 lá và 2 khối "lượt đăng ký" rải rác.
- *Vì sao giải được vấn đề:* còn 2 sinh viên thì tốn 6 lần đọc (24,6 ms), so với quét 400 khối (44 ms).
- *Khác kết nối theo khối:* chi phí tăng theo số bản ghi $n_r$, không theo $b_s$; dùng được cả với so khoảng.
- *Kể được:* dòng "7 lần tra, $n_r=7$" ở s05-03 cho thấy f7 và q6 vẫn tốn một lần tra.
- *Chỗ hổng:* dòng 5 000 sinh viên (123 410 ms) không có mốc để so. Câu "$r$ lớn thì chỉ mục chậm hơn theo khối gần 26 lần" **không rút ra được từ trang chiếu** (lec13-s05-04).

**b) Kết nối trộn (s05-05 → s05-09)**
- *Ý tưởng:* hai bảng đã sắp theo A thì các bản ghi cùng giá trị nằm liền nhau. Chỉ cần đi một lượt song song như TRỘN và ghép theo từng nhóm.
- *Từng bước:*
  - Lấy nhóm $G_s$: các bản ghi liên tiếp của $s$ có cùng giá trị v.
  - Dời $u_r$ qua các bản ghi có A < v.
  - Ghép mọi $t_r$ có A = v với cả nhóm.
  - Lặp lại tới khi $s$ hết.
- *Vì sao giải được vấn đề:* mỗi khối chỉ đọc một lần, 500 lần truyền, 2 050 ms.
- *Khác chỉ mục:* cần thứ tự thay vì chỉ mục; đọc tuần tự, không tra từng bản ghi.
- *Kể được nhờ bản sửa:* chú thích "▷ $G_s$ duyệt lại cho mỗi $t_r$" (s05-06) giải thích vì sao có giả thiết "mỗi nhóm $G_s$ vừa bộ nhớ". Bất biến ở s05-08 kể lại được.
- *Chỗ hổng:*
  - **Đổi vai $r$/$s$.** Ở s05-05, "bảng đăng ký học bị quét 100 lần", tức đăng ký học là quan hệ trong $s$. Bốn trang sau, ở s05-09, $b_r=400$ và $b_s=100$, tức $r$ là đăng ký học và $s$ là sinh viên. Phần chỉ mục cũng dùng $r$ = sinh viên. Việc đổi vai này **không rút ra được từ trang chiếu** (lec13-s05-05, s05-09). Hệ quả có lợi của nó cũng không được nói ra: ID là khóa của sinh viên, nên mỗi $G_s$ chỉ có một bản ghi.
  - So với theo khối 4 810 ms: **không rút ra được từ trang chiếu** (lec13-s05-09).
  - 7 200 = 6 800 + 400 và 1 400 = 100·13 + 100: sinh viên phải tự nhớ s02-11 và tự tính D = 34, p = 6.

**c) Kết nối băm (s05-10 → s05-14)**
- *Ý tưởng:* chia hai bảng bằng cùng một hàm băm h. Bản ghi cùng A thì cùng h, nên chỉ cần ghép từng cặp nhỏ $r_i$, $s_i$.
- *Từng bước:*
  - PHÂN-HOẠCH: đọc $s$ theo lô, bỏ mỗi bản ghi vào lô ra $h(t.A)$; lô đầy thì ghi nối vào phân hoạch. Làm như vậy với $r$.
  - Với mỗi i: DỰNG bảng băm $W_i$ từ $s_i$ theo một hàm $h'$ khác h (vì mọi bản ghi của $s_i$ cùng giá trị h).
  - DÒ: mỗi $t_r$ của $r_i$ tra thùng $h'(t_r.A)$, so A, khớp thì xuất.
- *Vì sao giải được vấn đề:* không phải sắp. Mỗi khối chỉ đọc, ghi, đọc lại (s05-13). Khi M = 3, phân hoạch đệ quy tốn 6 500 lần truyền, so với 9 100 của trộn chưa sắp.
- *Khác trộn:* thay "sắp" bằng "chia theo h"; chỉ ghép trong cùng một cặp.
- *Kể được nhờ bản sửa:*
  - Dòng kéo theo ở s05-10.
  - Điều kiện một lượt $M^2\ge b_sb_b+Mb_b$ (s05-13).
  - Mô hình "bỏ qua khối đệm dò" (s05-13).
  - 6 500 = 2·500·6 + 500 (s05-14).
  - Định nghĩa phân hoạch đệ quy nay đứng trước bảng.
- *Chỗ hổng:*
  - **Hình mâu thuẫn với lời giải** (lec13-s05-12). Ô "đệm dò" của cặp 1 chứa cả bốn bản ghi a3, d8, d13, m5, nghĩa là cả $r_1$ nằm trong bộ nhớ. Lời giải ngay dưới lại nói "DÒ đọc $r_i$ từng khối". Nhìn hình, sinh viên sẽ trả lời câu hỏi là "cả hai".
  - Vì sao lấy $s$ (bảng nhỏ) làm quan hệ dựng: **không rút ra được từ trang chiếu** (lec13-s05-11).
  - Các số hạng $2n_h$ trong bảng chi phí: **không rút ra được từ trang chiếu** (lec13-s05-13).
  - 6 000 lần định vị của dòng "băm, đệ quy": **không rút ra được từ trang chiếu** (lec13-s05-14). Theo mô hình s05-13, bước dựng và dò cuối còn thêm $2n_h = 2\cdot64 = 128$ lần định vị mà bảng không tính.
  - "Không trùng cặp" chỉ suy ngầm được: trang không nói các $r_i$ rời nhau, các $s_i$ rời nhau.

**d) Kết nối băm lai (s05-15 → s05-17)**
- *Ý tưởng:* trong lúc phân hoạch còn trống 19 khối; dùng chúng giữ $s_0$, để các bản ghi của $r$ thuộc phân hoạch 0 dò ngay, không ra đĩa.
- *Từng bước:*
  - Phân hoạch $s$: bản ghi có h = 0 chèn vào $W_0$, phần còn lại ghi ra đĩa.
  - Phân hoạch $r$: bản ghi có h = 0 tra $W_0$ và xuất ngay.
  - Dựng và dò các cặp 1 … $n_h-1$ như kết nối băm.
- *Vì sao giải được vấn đề:* bớt $2(80+20)=200$ lần truyền; 908 lần định vị nay có phép tính.
- *Khác kết nối băm:* bộ nhớ trống chứa dữ liệu thay vì bỏ phí.
- *Chỗ hổng:*
  - Dải giữa của hình s05-15 có 1 lô vào và 4 lô ra, tức $n_h=4$, trong khi dòng đầu trang ghi $n_h=5$. Trang cũng không nói vì sao chọn $n_h=5$ chứ không phải $\lceil100/25\rceil=4$ (đáp án: để $s_0=20$ vừa $25-5$).
  - Băm lai có lợi khi nào: **không rút ra được từ trang chiếu** (lec13-s05-16, s05-17).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ chưa kể được |
|---|---|---|
| $b_r(t_S+t_T)+n_rc_s$, $c_s=(h_i+2)(t_S+t_T)$ (s05-04) | (1) Đọc từng khối của $r$. (2) Mỗi bản ghi tra một lần: $h_i$ nút cây cộng 2 khối đăng ký, mỗi khối một lần định vị và một lần truyền. Nút trong ở bộ đệm thì còn 3 khối. Đem tổng so với 44 ms. | Mỗi khối của $r$ cần một lần định vị riêng: trang không nói. Dòng 5 000 sinh viên không có mốc để so. |
| $b_r+b_s$; $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil$ (s05-09) | Mỗi khối đọc một lần; đọc xen kẽ hai bảng nên mỗi lô một lần định vị. | Ba số của bảng "chưa sắp" không có nguồn; không có mốc theo khối. |
| $r\bowtie s=\bigcup_i r_i\bowtie s_i$; $t_r.A=t_s.A\Rightarrow h(t_r.A)=h(t_s.A)$ (s05-10) | Cặp khớp luôn nằm trong cùng một chỉ số i, nên ghép từng cặp rồi gộp lại là đủ. | Vì sao không trùng (phân hoạch rời nhau) và mối nối với tính chất ở s04-01 chưa có trên trang. |
| $(n_h+1)b_b\le M$ (s05-11) | Một lô vào cộng $n_h$ lô ra phải vừa bộ nhớ. | "Không tràn" đứng cạnh nhưng tới s05-14 mới được định nghĩa. |
| $n_h\ge\lceil b_s/M\rceil$, … $\Rightarrow M^2\ge b_sb_b+Mb_b$ (s05-13) | Mỗi $s_i$ phải vừa M, nên cần ít nhất $b_s/M$ phần. Cộng một lô vào, mọi lô phải vừa M; nhân hai vế với M. | Trang chưa nói kết luận "M cỡ $\sqrt{b_sb_b}$" và chưa kiểm số ($\sqrt{300}\approx17{,}3\le20$). |
| Bảng chi phí, $\le3(b_r+b_s)+4n_h$ (s05-13) | Mỗi khối: đọc, ghi, đọc lại. | Hai số hạng $2n_h$ (lô ghi dở; mỗi phân hoạch một vùng liền) không có trên trang. Lý do 1 500 và 1 010 ở s05-15, s05-17 không còn "≤" và $2n_h$ cũng không có. |
| $\lfloor M/b_b\rfloor-1$; $q=\lceil\log_2(100/3)\rceil=6$; $2\cdot500\cdot6+500$ (s05-14) | M = 3 thì mỗi lượt chia đôi; chia tới khi phần của $s$ ≤ 3 khối thì hết 6 lượt; mỗi lượt đọc và ghi 500 khối, cộng một lần đọc cuối. | q chưa được gọi tên ("số lượt"). 6 000 lần định vị không có phép tính. |
| $M-n_hb_b$ (s05-16) | Phần bộ nhớ còn lại sau 1 lô vào và $n_h-1$ lô ra; khớp với dải 20 + 1 + 4 ở s05-15. | — |
| $3(b_r+b_s)-2(b_{r_0}+b_{s_0})$ (s05-16) | Phân hoạch 0 không ghi ra, không đọc lại. | Không nói phần bớt bằng tỉ lệ $s$ giữ được nhân với $2(b_r+b_s)$. |
| $908=(400+100)+(320+80)+2\cdot4$ (s05-17) | Đọc hai bảng; ghi 4 phân hoạch còn lại của mỗi bảng; dựng và dò 4 cặp. | Không có ngoặc nhãn (1)(2)(3) nối với ba dòng ở s05-13. Sinh viên phải tự nhận ra 320 = 400 − 80. |

**Tóm lại:** sinh viên kể được ý tưởng và cách chạy của cả bốn thuật toán. Các chỗ "không rút ra được", xếp theo mức cần sửa:
1. Băm lai lợi khi nào; trộn đặt cạnh theo khối ra sao (s05-17, s05-09).
2. Đổi vai $r$/$s$ (s05-05, s05-09) và vì sao lấy bảng nhỏ làm quan hệ dựng (s05-11).
3. Hình đệm dò ở s05-12.
4. Các số $2n_h$, 6 000, $n_h=5$ chưa có nguồn gốc.

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| # | Đề xuất trước | Hiện trạng | Đánh giá |
|---|---|---|---|
| 1 | Sửa lời hứa ở s05-00 | Đã làm | "Ba cách … mỗi cách cần một điều kiện" hết mâu thuẫn với số liệu. Nhưng các điều kiện chưa được nêu ra (xem mục A1 bên dưới). |
| 2 | Mốc theo khối ở s05-04 | Chưa | Dòng *Trực quan* giữ nguyên. |
| 3 | Câu chuyển chỉ mục → trộn (s05-05) | Chưa | Dòng đầu vẫn là "bị quét 100 lần", không có ms, không nối với 123 410 ms. |
| 4 | So 2 050 / 4 810 / 34 654 ở s05-09 | Chưa | — |
| 5 | Kết luận băm lai và số 908 (s05-17) | Một phần, tốt ở 908 | 908 có phép tính. "Lô 5 lợi hơn giữ $s_0$" là kết luận đúng nhưng cụt: không nói vì sao (định vị đắt), không nhắc theo khối 250 ms thắng cả ba, không nói băm lai lợi khi nào. |
| 6 | Ghi $n_h=4$ cạnh dải giữa (s05-15) | Chưa | — |
| 7 | Khối đệm dò, $s_i=M$ (s05-13) | Đã làm phần mô hình | "Bỏ qua khối đệm dò" xóa được mâu thuẫn về số liệu. Hình s05-12 lại lộ một mâu thuẫn khác (cả $r_1$ trong đệm dò). |
| 8 | Suy ra √ và giải thích $2n_h$ (s05-13) | Một phần | $M^2\ge b_sb_b+Mb_b$ tốt và chặt hơn đề xuất cũ. $2n_h$ chưa giải thích. |
| 9 | Phép tính "băm, đệ quy" (s05-14) | Một phần | 6 500 đã có. 6 000 chưa có; cột $n_h$ vẫn "—". Định nghĩa nay đứng trước bảng: tốt. |
| 10 | Chú thích $v_k$, $G_s$ (s05-06) | Đã làm | "$G_s$ duyệt lại cho mỗi $t_r$" đặt đúng chỗ. "$v_k$: A của nhóm thứ k" đủ hiểu vì dòng trên đã có "v ← giá trị A của $G_s$". |
| 11 | Chứng minh một dòng (s05-10) | Một phần | Có dòng kéo theo. Thiếu "rời nhau nên không trùng" và chưa gọi lại s04-01, s04-02. |
| 12 | Trang "Cài đặt và tính đúng: kết nối băm", bỏ s05-03 | Chưa | Đây vẫn là lệch trình tự lớn nhất. |
| 13 | Mã giả băm lai đầy đủ (s05-16) | Chưa | Vẫn hai thủ tục trùng tên PHÂN-HOẠCH-LAI; "KẾT-NỐI-BĂM với PHÂN-HOẠCH-LAI" chưa phải thủ tục có tên. |
| 14 | Thùng $h'$, bộ đếm, lời giải ở lượt cuối (s05-12) | Chưa | Theo `mach.md`, lời giải vẫn ở lượt bấm 2 trong khi hình có 4 lớp. |
| 15 | Dòng "7 + 5 = $b_r+b_s$" ở s05-07 | Chưa | — |
| 16 | Bài tập cuối mạch | Chưa | Vẫn một dòng 13.5 ở s05-17. |

**Tổng kết:** 3 đề xuất đã làm (1, 7, 10), 4 làm một phần (5, 8, 9, 11), 9 chưa làm. Tác giả ưu tiên đúng các chỗ "số không có nguồn" và "mâu thuẫn mô hình", tức các sửa đổi nằm trong một công thức. Những gì cần thêm câu so sánh, sửa hình hay đổi cấu trúc gần như còn nguyên.

---

## Đối chiếu trình tự NT-DSFA-14

Cách phân vai giữ như lần trước:
- **Kết nối băm là thuật toán chính:** có tính chất phân rã và thắng khi bảng lớn.
- **Chỉ mục và trộn là thuật toán phụ.**
- **Băm lai là cải tiến của băm.**

| Bước | Chỉ mục (phụ) | Trộn (phụ) | Băm (chính) | Băm lai (cải tiến) |
|---|---|---|---|---|
| Bài toán | s01-09 ✓ | s01-09 ✓ | s01-09 ✓ | — |
| Ví dụ / động cơ | s05-01 ✓ | s05-05 ✓ (chưa có ms) | s05-10 ✓ | s05-15 ✓ |
| Ứng dụng | s01-11 ✓ | ✓ | ✓ | ✓ |
| Tính chất + chứng minh | — | — | s05-10: mệnh đề và dòng kéo theo; **thiếu "rời nhau"** | — |
| Ý tưởng | s05-01 ✓ | s05-05 ✓ | s05-10 ✓ | s05-15 ✓ |
| Mã giả, hàm con có tên | s05-02 ✓ | s05-06 ✓ | s05-11 ✓ | s05-16 **chưa đủ** |
| Chạy tay ngay sau mã giả | s05-03 (**thừa**) | s05-07 (**thừa**) | s05-12 ✓, hình có lỗi | không cần ✓ |
| Cài đặt | — | — | **thiếu**, rải ở s05-11, s05-13, s05-14 | — |
| Bất biến | — | s05-08 (**thừa**) | **thiếu** | — |
| Thời gian, bộ nhớ | s05-04 ✓ | s05-09 ✓ | s05-13 ✓ | s05-16 + s05-17 ✓ |
| Tốt / xấu / trung bình | đệm rỗng / nút trong | đã sắp / chưa sắp | **chưa gọi tên** (chỉ có "băm đều") | — |
| Cải tiến | — | — | s05-15 → s05-17 ✓ | — |
| Bài tập cuối mạch | — | — | **thiếu** | một dòng ở s05-17 |

**Các chỗ lệch trình tự:**
1. **Ngược vai chính/phụ.** Trộn (phụ) có cả chạy tay lẫn trang bất biến (s05-07, s05-08); chỉ mục (phụ) có chạy tay (s05-03). Băm (chính) lại không có bất biến và không có trang cài đặt.
2. **Băm thiếu bước cài đặt.** Các ý cài đặt nằm rải rác:
   - $h'\ne h$ ở chú thích s05-11;
   - cách chọn $n_h$ ở dòng *Mô hình* s05-13;
   - đệ quy và tràn ở đầu s05-14, trang so sánh.

   Chưa có ý nào về việc chọn bảng nhỏ làm quan hệ dựng, hay ghi mỗi phân hoạch thành vùng liền (nguồn gốc của $2n_h$).
3. **Dùng trước, định nghĩa sau.** "Không tràn" xuất hiện ở s05-11 nhưng tới s05-14 mới được định nghĩa.
4. **Tốt / xấu / trung bình của băm chưa được gọi tên:**
   - tốt nhất: $s$ vừa bộ nhớ, $b_r+b_s$;
   - trung bình: băm đều, $3(b_r+b_s)$;
   - xấu nhất: khóa lệch, dẫn tới tràn hoặc phải đệ quy (M = 3: mỗi khối 13 lần).
5. **Mã giả của cải tiến chưa đầy đủ** (s05-16): hai thủ tục trùng tên, phần chính không có tên và tham số.
6. **Bài tập cuối mạch** chỉ là một dòng ở s05-17 và chỉ hỏi băm lai. Mạch 2, 3, 4 đều có trang bài tập riêng (s02-12, s03-10, s04-11).
7. **Đúng quy tắc:**
   - ứng dụng không lặp lại;
   - fragment chỉ có ở ba trang chạy tay đứng ngay sau listing (s05-03, s05-07, s05-12);
   - băm lai đi vòng rút gọn: ý tưởng s05-15, mã giả và độ phức tạp s05-16, số liệu s05-17.

---

## Còn cần sửa (xếp theo ưu tiên)

### A. Ý đồ: khi nào dùng cách nào (không thêm trang)

1. **s05-00, nêu rõ điều kiện.** Sửa dòng phụ: "Ba cách tìm cặp khớp không quét lại quan hệ trong: có chỉ mục trả lời θ · hai bảng đã sắp, so bằng · so bằng, chia bằng hàm băm; băm lai dùng bộ nhớ còn trống."
2. **s05-04, đặt mốc so sánh.** Sửa dòng *Trực quan*: "5 000 sinh viên: 123 410 ms, chậm gần 26 lần so với theo khối (M = 3: 4 810 ms). Chỉ thắng quét khi $n_r\le3$ (đệm nút trong), $n_r\le1$ (đệm rỗng)."
3. **s05-05, câu chuyển tiếp.** Thay dòng đầu: "5 000 sinh viên: tra chỉ mục 123 410 ms; theo khối, M = 3, quét đăng ký học 100 lần: 4 810 ms. Hai bảng đã sắp theo ID thì sao?"
4. **s05-09, nói rõ vai và đặt mốc.**
   - Dòng *Mô hình*: "$b_b=1$; từ đây $r$: đăng ký học (400 khối), $s$: sinh viên (100 khối). ID là khóa của $s$, nên mỗi $G_s$ một bản ghi."
   - Dòng *Trực quan*: "đã sắp 2 050 ms < theo khối 4 810 ms < chưa sắp 34 654 ms; sắp chiếm 8 600 trong 9 100 lần truyền."
   - Thêm cột "cách tính" vào bảng: "6 800 (s02-11) + 400 ghi"; "100·13 + 100 (D = 34, p = 6)".
5. **s05-16 và s05-17, băm lai lợi khi nào.**
   - s05-16: thay "Trực quan. Phân hoạch 0 không ra đĩa." bằng: "**Trực quan.** Giữ được phần $b_{s_0}/b_s$ của $s$ thì bớt đúng phần ấy của lượt ghi và đọc lại: 20% · 1 000 = 200. M đủ chứa cả $s$ thì $n_h=1$: chỉ còn $b_r+b_s$, là trường hợp tốt nhất của băm." Câu này cho sinh viên thấy băm lai nối hai đầu, từ $3(b_r+b_s)$ tới $b_r+b_s$.
   - s05-17, sửa "Diễn giải": "Cùng 19 khối trống: làm lô 5 bớt 794 lần định vị (4 190 → 1 015,6 ms); giữ $s_0$ bớt 200 lần truyền và 102 lần định vị (→ 3 762 ms). Đĩa từ có $t_S=40\,t_T$, nên dùng làm lô lợi hơn. Bảng mẫu nhỏ: theo khối ($\ell=5$) thắng cả ba."

### B. Số liệu chưa có nguồn gốc, hình sai (không thêm trang)

6. **s05-12, sửa hình đệm dò** (trang chạy tay, được dùng fragment):
   - Ô "đệm dò" chỉ là **một khối hai bản ghi**. Cặp 1 chạy qua hai lượt bấm: [a3, d8] rồi [d13, m5]. Nhãn: "đệm dò: 1 khối, $r_1$ chảy qua".
   - Chia $W_1$ thành 5 thùng theo $h'$ = (thứ tự chữ cái) mod 5: aA ở thùng 1, mB ở thùng 3, dN ở thùng 4. Khi a3 dò, tô thùng 1. Đặt cạnh một ô nhỏ: "nếu dùng h (mod 3): cả ba vào thùng 1". Đây là hình minh họa trực tiếp cho lý do $h'\ne h$.
   - Thêm bộ đếm: "mỗi bản ghi đọc, ghi, đọc lại: 3·(7 + 5) = 36", bản thu nhỏ của $3(b_r+b_s)$.
   - Đưa "Lời giải" ra lượt bấm cuối.
7. **s05-13, giải thích $2n_h$ và kết luận √.** Thay dòng *Trực quan* bằng:
   - "$2n_h$ ở (2): mỗi $r_i$, $s_i$ có tối đa một lô ghi dở. $2n_h$ ở (3): mỗi $r_i$, $s_i$ nằm liền, đọc lại với một lần định vị. Chia hết và $b_b=1$ thì không có lô dở (s05-15: 1 500, 1 010)."
   - Nối thêm vào dòng điều kiện: "$\Rightarrow M\gtrsim\sqrt{b_sb_b}=\sqrt{300}\approx17{,}3\le20$ ✓".
8. **s05-14, dòng "băm, đệ quy":**
   - Cột $n_h$ ghi "$2^6=64$".
   - Dưới công thức 6 500 thêm: "định vị: mỗi lượt đọc, ghi mỗi khối một lần: $6\cdot1\,000=6\,000$".
   - Ghi rõ là bỏ qua $2n_h=128$ của bước dựng–dò cuối, hoặc sửa thành 6 128 lần định vị và 25 162 ms (khi đó sửa cả s06-03).
9. **s05-15, sửa nhãn hình:**
   - Ghi "$n_h=4$: 1 lô vào, 4 lô ra" cạnh dải giữa.
   - Dòng đầu trang: "$M=25$, $n_h=5$ (để $s_0=20$ vừa $25-5$): băm 4 190 ms, trống 19 khối."
10. **s05-11, ba chỗ nhỏ:**
    - "không tràn (mỗi $s_i$ vừa bộ nhớ)";
    - "quan hệ dựng $s$ (bảng nhỏ hơn)";
    - trong DÒ, viết "đọc $r_i$ từng khối".
11. **s05-17, nhãn cho 908.** Đặt ngoặc dưới ba số hạng: (1) đọc · (2) ghi $r_{1..4}$, $s_{1..4}$ · (3) dựng, dò; khớp với ba dòng ở s05-13.

### C. Hoàn thiện vòng của thuật toán chính (đổi trang)

12. **Trang mới "Cài đặt và tính đúng: kết nối băm"**, đặt sau s05-12, trước s05-13.
    - *Cài đặt (nửa trái):*
      - Lấy bảng nhỏ làm quan hệ dựng. Ví dụ: M = 20, nếu dựng bằng đăng ký học thì $n_h\ge20$ và $(20+1)\cdot1>20$, phải đệ quy; dựng bằng sinh viên thì $n_h=5$ là đủ.
      - $h'\ne h$.
      - $n_h=\lceil b_s/M\rceil$, dự trù thêm khi khóa lệch.
      - Ghi mỗi phân hoạch thành vùng liền.
      - Tràn và phân hoạch đệ quy: chuyển hai dòng định nghĩa từ s05-14 sang đây; s05-14 dùng chỗ trống đó cho phép tính ở mục 8.
    - *Tính đúng (nửa phải):*
      - Bất biến: "sau cặp i, đã xuất $(r_0\bowtie s_0)\cup\dots\cup(r_i\bowtie s_i)$".
      - Khởi tạo: rỗng.
      - Duy trì: DÒ tra thùng $h'$ rồi so A, nên xuất đúng $r_i\bowtie s_i$.
      - Kết thúc: i = $n_h-1$, theo phân rã ở s05-10. Các $r_i$ rời nhau và các $s_i$ rời nhau, nên không cặp nào xuất hai lần.
    - *Hình nhỏ:* lưới cặp 7 × 5 như s04-02, nhưng xếp hàng và cột theo h:
      - Hàng: f7 | a3, d8, d13, m5 | b1, q6.
      - Cột: cL | aA, dN, mB | bG.
      - Ba khối chéo tô nền, ghi số cặp xét 1, 12, 2; các khối ngoài chéo xám nhạt, nhãn "không xét".
      - Năm chấm đậm (cặp khớp) đều nằm trong khối chéo. Chú thích: "xét 15 thay cho 35 cặp".

      Hình này nối thẳng với phân rã theo nhóm khối ở mạch 4.
    - *Trường hợp:* tốt nhất $s$ vừa bộ nhớ, $b_r+b_s$; trung bình băm đều, $3(b_r+b_s)$; xấu nhất khóa lệch, tràn hoặc đệ quy.
    - **Trang được bỏ: s05-03** (chạy tay kết nối dùng chỉ mục). Chỉ mục là thuật toán phụ, chỉ cần vòng rút gọn, và bảng ở s05-03 lặp lại kết quả của s01-09. Gộp vào s05-04 một dòng: "Ví dụ nhỏ (s01-09): 7 lần tra, f7 và q6 vẫn tốn một lần tra; cL không được đọc."
13. **s05-16, mã giả đầy đủ:**
    ```
    KẾT-NỐI-BĂM-LAI(r, s)
      W₀, s₁, …, s[nₕ−1] ← PHÂN-HOẠCH-GIỮ(s)       ▷ giữ s₀
      r₁, …, r[nₕ−1] ← PHÂN-HOẠCH-DÒ(r, W₀)        ▷ dò r₀ ngay
      với i ← 1..nₕ − 1: Wᵢ ← DỰNG(sᵢ); DÒ(rᵢ, Wᵢ)
    ```
    Hai hàm con giữ dòng mô tả "như PHÂN-HOẠCH, nhưng …".

### D. Bài tập cuối mạch (đổi trang)

14. **Trang mới "Bài tập: kết nối băm và băm lai"**, đặt cuối mạch, sau s05-17.
    - Bài tập 13.5 (chuyển từ s05-17 sang).
    - "M = 20, $b_b=1$: lấy bảng nào làm quan hệ dựng để một lượt phân hoạch là đủ?" (đăng ký học: 21 > 20, không đủ; sinh viên: 6 ≤ 20, đủ).
    - "M = 25, $b_b=1$: chọn $n_h=4$ thì $s_0$ có vừa bộ nhớ không?" (25 > 21, không vừa). Câu này cho sinh viên tự tìm ra lý do của $n_h=5$.

    **Trang được bỏ: s05-08** (tính đúng của trộn, thuật toán phụ). Rút thành dòng "**Bảo đảm:** $v_k$ tăng; mọi $t_r$ đứng trước $u_r$ có A < $v_k$ và đã ghép đủ" ở khoảng trống dưới listing trái của s05-06, giống cách s05-02 làm với chỉ mục.
15. **s05-07:** nối vào dòng cuối (đã hiện ở lượt bấm 6): "mỗi bản ghi của $r$, $s$ đọc một lần: 7 + 5, tức $b_r+b_s$."

### Ngân sách trang

| Thay đổi | Trang |
|---|---|
| Thêm "Cài đặt và tính đúng: kết nối băm" (sau s05-12) | +1 |
| Bỏ s05-03, gộp một dòng vào s05-04 | −1 |
| Thêm "Bài tập: kết nối băm và băm lai" (cuối mạch) | +1 |
| Bỏ s05-08, rút thành dòng "Bảo đảm" ở s05-06 | −1 |
| Các mục còn lại: sửa trên trang có sẵn | 0 |
| **Tổng** | **0** (mạch vẫn 18 trang; bài giảng vẫn 72 trang) |

Nếu chỉ làm được một cặp đổi trang, nên ưu tiên cặp đầu (cài đặt và tính đúng của băm); khi đó bài tập thêm vào s05-17, đổi tiêu đề trang thành "Ví dụ và bài tập: kết nối băm lai, M = 25".

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |

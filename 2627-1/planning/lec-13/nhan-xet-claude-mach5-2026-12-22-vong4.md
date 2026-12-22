# Nhận xét của Claude CLI (thay Codex): mạch 5 "Kết nối dùng chỉ mục, trộn, băm và băm lai", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `7f41a9d` cộng thay đổi chưa commit; 18 trang (lec13-s05-00, lec13-s05-01, lec13-s05-02, lec13-s05-03, lec13-s05-04, lec13-s05-05, lec13-s05-06, lec13-s05-07, lec13-s05-08, lec13-s05-09, lec13-s05-10, lec13-s05-11, lec13-s05-12, lec13-s05-13, lec13-s05-14, lec13-s05-15, lec13-s05-16, lec13-s05-17).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-22-vong3.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Tôi đã đọc xong 18 trang, `mach.md`, `cac-mach-khac.md` và nhận xét trước. Báo cáo ở dưới.

# Nhận xét bản chỉnh sửa mạch 5: Kết nối dùng chỉ mục, trộn, băm và băm lai (lec13-s05-00 → lec13-s05-17)

**Tóm tắt.** Bản này sửa đúng những chỗ sai hoặc thiếu chữ trên trang có sẵn, và sửa tốt:
- Hình s05-12 hết mâu thuẫn: ô đệm dò chỉ còn một khối. Lời giải đã chuyển ra lượt bấm cuối.
- s05-11 đã ghi "bảng nhỏ hơn", "không tràn: mỗi $s_i$ vừa bộ nhớ" và "đọc $r_i$ từng khối".
- s05-10 có thêm dòng "các $r_i$ rời nhau, các $s_i$ rời nhau".
- s05-13 có kết luận $M\gtrsim\sqrt{b_sb_b}=\sqrt{300}\approx17{,}3\le20$.
- s05-14 có phép tính cho 6 000 lần định vị.
- s05-05 có mốc 4 810 ms.
- s05-09 ghi "$r$: đăng ký học".

Ba nhóm việc vẫn chưa làm:
1. **Câu kết luận so sánh.** s05-04, s05-09, s05-17 chưa nói rõ cách nào thắng, và băm lai dùng vào lúc nào.
2. **Nhãn và nguồn gốc số liệu.** Chưa có: lý do của các số hạng $2n_h$; nhãn $n_h=4$ ở hình s05-15; ngoặc nhãn cho 908; nguồn của 1 400 và 1 268.
3. **Cấu trúc.** Kết nối băm vẫn thiếu trang cài đặt và tính đúng. Mã giả băm lai chưa đủ. Mạch chưa có trang bài tập.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 18 trang, cộng với những gì mạch 1–4 đã dạy.)*

### 1. Ý đồ của phần này

Mạch 4 dừng ở kết nối theo khối. Cách này dùng được với mọi θ, nhưng phải quét lại quan hệ trong: M = 3 thì quét bảng đăng ký học 100 lần, mất 4 810 ms. Mạch 5 đưa ra ba cách tìm cặp khớp mà không quét lại, mỗi cách dựa vào một điều kiện mà dòng từ khóa ở s05-00 nay đã ghi ra:
- có chỉ mục trả lời θ;
- hai bảng đã sắp;
- điều kiện là so bằng, nên chia được hai bảng bằng một hàm băm.

Mạch đi từ "còn 2 sinh viên" (chỉ mục), sang "hai bảng đã sắp" (trộn), rồi "chưa sắp, không chỉ mục" (băm). Cuối mạch là băm lai, dùng bộ nhớ còn trống trong lúc phân hoạch.

Khi nào mỗi cách thắng kết nối theo khối:
- **Chỉ mục:** rút ra được. Thắng khi $n_r\le3$ (s05-04).
- **Trộn:** chỉ rút ra được nếu sinh viên tự nối mốc 4 810 ms ở s05-05 với 2 050 ms và 34 654 ms ở s05-09, cách nhau bốn trang. Trang không tự kết luận.
- **Băm:** rút ra được. M = 20 thì thua; bảng gấp 100 thì nhanh hơn 2,5 lần (s05-14).
- **Băm lai:** "nên dùng khi nào" **không rút ra được từ trang chiếu** (lec13-s05-17). Trên trang, theo khối (250 ms) thắng cả băm, băm lai và băm lô 5, nên sinh viên sẽ hỏi học băm lai để làm gì.

### 2. Từng phương pháp

**a) Kết nối dùng chỉ mục (s05-01 → s05-04)**
- *Ý tưởng:* mỗi $t_r$ theo chỉ mục trên $s$ xuống thẳng các $t_s$ khớp, không quét cả $s$.
- *Từng bước:*
  - Đọc $r$ theo khối.
  - Với mỗi $t_r$, tra chỉ mục (TÌM, TÌM-KHOẢNG hay TRA-BĂM-TĨNH) để lấy tập $T$.
  - Ghép $t_r$ với từng $t_s$ trong $T$.
  - Ở hình s05-01, ba tầng trong đã nằm ở bộ đệm, nên mỗi lần tra chỉ đọc 1 lá và 2 khối đăng ký rải rác.
- *Vì sao giải được vấn đề:* 2 sinh viên tốn 6 lần đọc (24,6 ms), so với quét 400 khối (44 ms).
- *Khác theo khối:* chi phí tăng theo số bản ghi $n_r$, không theo $b_s$.
- *Chỗ hổng:* s05-04 không nói dòng 5 000 sinh viên (123 410 ms) chậm hơn theo khối gần 26 lần. Mốc 4 810 ms chỉ xuất hiện ở trang sau (s05-05), và không có câu nào nối hai số.

**b) Kết nối trộn (s05-05 → s05-09)**
- *Ý tưởng:* hai bảng đã sắp theo A thì bản ghi cùng giá trị nằm liền nhau. Đi một lượt song song như TRỘN và ghép theo từng nhóm.
- *Từng bước:*
  - Lấy nhóm $G_s$ (các bản ghi liền nhau của $s$ cùng một giá trị v).
  - Dời $u_r$ qua các bản ghi có A < v.
  - Ghép mọi $t_r$ có A = v với cả nhóm.
  - Lặp lại tới khi $s$ hết.
  - Bất biến ở s05-08 kể lại được nhờ chú thích "$v_k$: A của nhóm thứ k".
- *Vì sao giải được vấn đề:* mỗi khối chỉ đọc một lần, tổng 2 050 ms.
- *Khác chỉ mục:* dựa vào thứ tự thay vì chỉ mục; đọc tuần tự, không tra từng bản ghi.
- *Chỗ hổng:*
  - **Đổi vai chưa rõ.** Dòng "Mô hình: $r$: đăng ký học" ở s05-09 là cải thiện. Nhưng trang không nói $s$ là sinh viên, không báo rằng vai đã đổi so với s05-01 → s05-05 (ở đó đăng ký học là quan hệ trong), và không nói hệ quả: ID là khóa của sinh viên, nên mỗi $G_s$ chỉ có một bản ghi.
  - **Nguồn của 7 200, 6 668, 1 400, 1 268 không rút ra được từ trang chiếu** (lec13-s05-09). 7 200 = 6 800 + 400 cần nhớ s02-11. Với 1 400 và 1 268, sinh viên phải tự tính D = 34, p = 6 cho bảng sinh viên; trang nào cũng chưa có phép tính này.

**c) Kết nối băm (s05-10 → s05-14)**
- *Ý tưởng:* chia hai bảng bằng cùng một hàm băm h. Bản ghi cùng A thì cùng h, nên chỉ cần ghép từng cặp $r_i$, $s_i$. Các phần rời nhau nên không cặp nào xuất hai lần.
- *Từng bước:*
  - PHÂN-HOẠCH $s$ rồi $r$: đọc theo lô, bỏ mỗi bản ghi vào lô ra $h(t.A)$, lô đầy thì ghi nối.
  - Với mỗi i: DỰNG bảng băm $W_i$ từ $s_i$ theo một hàm $h'$ khác h.
  - DÒ: đọc $r_i$ từng khối; mỗi $t_r$ tra thùng $h'(t_r.A)$, so A, khớp thì xuất.
  - Hình s05-12 nay đúng: bộ nhớ giữ trọn $W_i$ cộng một khối đệm dò.
- *Vì sao giải được vấn đề:* không phải sắp. Mỗi khối chỉ đọc, ghi, đọc lại. Khi M = 3, phân hoạch đệ quy tốn 6 500 lần truyền, ít hơn 9 100 của trộn chưa sắp.
- *Khác trộn:* thay "sắp" bằng "chia theo h"; chỉ ghép trong cùng một cặp.
- *Chỗ hổng:*
  - **Vì sao lấy bảng nhỏ làm quan hệ dựng:** chỉ suy gián tiếp được từ $M^2\ge b_sb_b+Mb_b$ (s05-13). Trang không nói thẳng (lec13-s05-11).
  - **Các số hạng $2n_h$ không rút ra được từ trang chiếu** (lec13-s05-13): vì sao truyền có "≤ … + $2n_h$", và vì sao bước dựng, dò chỉ tốn $2n_h$ lần định vị.
  - **Lý do của $h'\ne h$ chỉ có trong chú thích mã giả.** $W_1$ ở hình s05-12 không vẽ thùng nào, nên sinh viên không thấy được chuyện "dùng h thì cả ba bản ghi rơi vào một thùng".
  - **Hình s05-12 và mô hình s05-13 không khớp nhau.** Hình nhấn mạnh một khối đệm dò trong bộ nhớ, nhưng ví dụ ở s05-13 có $s_i=100/5=20=M$, tức không còn chỗ cho khối đệm dò. Dòng "bỏ qua khối đệm dò" có ghi, nhưng không nói rằng ví dụ đang đúng sát giới hạn đó.

**d) Kết nối băm lai (s05-15 → s05-17)**
- *Ý tưởng:* trong lúc phân hoạch, bộ nhớ còn trống 19 khối. Dùng chúng giữ $s_0$, để bản ghi của $r$ thuộc phân hoạch 0 dò ngay, không phải ghi ra đĩa rồi đọc lại.
- *Từng bước:*
  - Phân hoạch $s$: bản ghi có h = 0 chèn vào $W_0$.
  - Phân hoạch $r$: bản ghi có h = 0 tra $W_0$ và xuất ngay.
  - Các cặp 1 … $n_h-1$ chạy như kết nối băm.
- *Vì sao giải được vấn đề:* bớt $2(80+20)=200$ lần truyền và 102 lần định vị.
- *Khác kết nối băm:* bộ nhớ trống được dùng để chứa dữ liệu thay vì bỏ không.
- *Chỗ hổng:*
  - **Hai giá trị $n_h$ trên cùng trang s05-15.** Dòng đầu ghi $n_h=5$, nhưng dải giữa vẽ 1 lô vào và 4 lô ra ($n_h=4$) mà không ghi nhãn. Phải tới bảng ở s05-17 mới thấy "$n_h=4$".
  - **Vì sao chọn $n_h=5$ chứ không phải $\lceil100/25\rceil=4$** chỉ suy được nếu sinh viên tự đặt $M-n_hb_b=25-5=20=b_{s_0}$ (s05-16). Trang không nói.
  - **Băm lai có lợi khi nào: không rút ra được từ trang chiếu** (lec13-s05-16, s05-17).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ chưa kể được |
|---|---|---|
| $b_r(t_S+t_T)+n_rc_s$, $c_s=(h_i+2)(t_S+t_T)$ (s05-04) | (1) Đọc từng khối của $r$. (2) Mỗi $t_r$ tra một lần: $h_i$ nút cây cộng 2 khối đăng ký, mỗi khối một lần định vị và một lần truyền. Đem tổng so với 44 ms. | Vì sao mỗi khối của $r$ cần một lần định vị riêng (vì xen với các lần tra) thì trang không nói. Số "2" chỉ hiểu được nhờ nhãn "2 lượt đăng ký" ở hình s05-01. |
| $b_r+b_s$; $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil$ (s05-09) | Mỗi khối đọc một lần; mỗi lô một lần định vị. | Bảng "chưa sắp" không có cách tính (xem mục b). |
| $r\bowtie s=\bigcup_i r_i\bowtie s_i$; $t_r.A=t_s.A\Rightarrow h(\cdot)$ bằng nhau; $r_i\cap r_j=\varnothing$ (s05-10) | Cặp khớp luôn nằm trong cùng một chỉ số i. Các phần rời nhau, nên ghép từng cặp rồi gộp lại là đủ và không trùng. | Kể được đầy đủ. |
| $(n_h+1)b_b\le M$ (s05-11) | Một lô vào cộng $n_h$ lô ra phải vừa bộ nhớ. | — |
| $n_h\ge\lceil b_s/M\rceil$ … $\Rightarrow M^2\ge b_sb_b+Mb_b$, $M\gtrsim\sqrt{b_sb_b}$ (s05-13) | Mỗi $s_i$ phải vừa M, nên cần ít nhất $b_s/M$ phần. Cộng một lô vào, mọi lô phải vừa M. Nhân hai vế với M, ta được M cỡ căn của $b_sb_b$; 17,3 ≤ 20 nên đủ. | — |
| Bảng chi phí, $\le3(b_r+b_s)+4n_h$ (s05-13) | Mỗi khối: đọc, ghi, đọc lại. | Không kể được hai số hạng $2n_h$ và dấu "≤". |
| $q=\lceil\log_2(100/3)\rceil=6$; $2\cdot500\cdot6+500$; $2\cdot500\cdot6$ (s05-14) | M = 3 thì mỗi lượt chia đôi; chia tới khi phần của $s$ còn ≤ 3 khối thì hết 6 lượt; mỗi lượt đọc và ghi 500 khối, mỗi khối một lần định vị. | q chưa được gọi tên ("số lượt"). Cột $n_h$ ghi "—" thay vì $2^6=64$. Lượt dựng, dò cuối được tính 500 lần truyền nhưng 0 lần định vị; theo mô hình s05-13 phải là $2n_h=128$. |
| $M-n_hb_b$; $3(b_r+b_s)-2(b_{r_0}+b_{s_0})$ (s05-16) | Phần bộ nhớ còn lại sau 1 lô vào và các lô ra. Phân hoạch 0 không ghi ra, không đọc lại. $b_{r_0}=400/5$ theo giả thiết băm đều. | — |
| $908=(400+100)+(320+80)+2\cdot4$ (s05-17) | Đọc hai bảng; ghi 4 phân hoạch còn lại của mỗi bảng; dựng và dò 4 cặp. | Không có ngoặc nhãn nối với các dòng (1)(2)(3) ở s05-13. Sinh viên phải tự nhận ra 320 = 400 − 80. |

**Tóm lại:** sinh viên kể được ý tưởng và cách chạy của cả bốn thuật toán, và kể được phép phân rã băm đầy đủ. Các chỗ "không rút ra được", xếp theo mức cần sửa:
1. Băm lai lợi khi nào (s05-17).
2. Nguồn gốc các số hạng $2n_h$ (s05-13) và của bảng "chưa sắp" (s05-09).
3. Hai giá trị $n_h$ trên cùng trang (s05-15).
4. Các câu so sánh trộn và chỉ mục với theo khối chưa được viết ra (s05-04, s05-09).

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| # | Đề xuất trước | Hiện trạng | Đánh giá |
|---|---|---|---|
| 1 | s05-00: nêu điều kiện của mỗi cách | Một phần, tốt | Dòng từ khóa nay ghi "chỉ mục trả lời θ · hai bảng đã sắp · so bằng, hàm băm". Còn mơ hồ: "so bằng" đứng cạnh "hàm băm", trong khi trộn cũng cần so bằng. |
| 2 | s05-04: mốc theo khối | Chưa | Dòng *Trực quan* giữ nguyên. |
| 3 | s05-05: câu chuyển tiếp | Một phần | Đã có 4 810 ms. Chưa nối với 123 410 ms của chỉ mục, nên chuyển từ chỉ mục sang trộn vẫn là một bước nhảy. |
| 4 | s05-09: nói rõ vai, đặt mốc, thêm cột cách tính | Một phần | Có "$r$: đăng ký học". Chưa nói $s$ là sinh viên, chưa nói $G_s$ một bản ghi, chưa có câu so 2 050 / 4 810 / 34 654, chưa có cột cách tính. |
| 5 | s05-16, s05-17: băm lai lợi khi nào | Một phần | s05-16 có "bớt phần $b_{s_0}/b_s$ của lượt ghi, đọc lại". s05-17 nay ghi số cụ thể (794 và 102). Vẫn thiếu: vì sao bớt định vị lợi hơn ($t_S=40t_T$), việc theo khối thắng cả ba, và khi nào băm lai đáng dùng. |
| 6 | s05-12: sửa hình đệm dò, thêm thùng $h'$, bộ đếm, lời giải ở lượt cuối | Phần chính đã làm, tốt | Đệm dò còn một khối; lời giải ở lượt bấm 4. Chưa có thùng $h'$ và bộ đếm 36. |
| 7 | s05-13: giải thích $2n_h$, kết luận √ | Một phần | Đã có √ và phép kiểm 17,3 ≤ 20. $2n_h$ vẫn chưa có lời giải thích. |
| 8 | s05-14: dòng đệ quy | Một phần, tốt | Có $2\cdot500\cdot6=6\,000$. Cột $n_h$ vẫn "—"; chưa ghi rõ là bỏ qua 128 lần định vị của bước dựng, dò cuối. |
| 9 | s05-15: nhãn $n_h=4$, lý do của $n_h=5$ | Chưa | — |
| 10 | s05-11: ba chỗ nhỏ | Đã làm đủ | Cả ba câu đúng như đề xuất. |
| 11 | s05-17: ngoặc nhãn cho 908 | Chưa | — |
| 12 | Trang "Cài đặt và tính đúng: kết nối băm", bỏ s05-03 | Chưa | Vẫn là chỗ lệch trình tự lớn nhất. |
| 13 | s05-16: mã giả băm lai đầy đủ | Chưa | Vẫn hai thủ tục trùng tên PHÂN-HOẠCH-LAI; phần chính chưa phải thủ tục có tên; $W_0$ không được truyền vào PHÂN-HOẠCH-LAI(r). |
| 14 | Trang bài tập, bỏ s05-08 | Chưa | — |
| 15 | s05-07: dòng "7 + 5 = $b_r+b_s$" | Chưa | — |
| (cũ) | s05-10: thêm "rời nhau" | Đã làm | Mệnh đề nay đủ hai nửa: không sót và không trùng. |

**Tổng kết:** 2 đề xuất làm đủ (10 và "rời nhau"), 7 làm một phần (1, 3, 4, 5, 6, 7, 8), 7 chưa làm (2, 9, 11, 12, 13, 14, 15). Lỗi nặng nhất của bản trước, hình s05-12 trái với lời giải, đã được sửa. Mọi thay đổi vẫn nằm trong trang có sẵn; chưa có thay đổi cấu trúc nào.

---

## Đối chiếu trình tự NT-DSFA-14

Phân vai giữ như lần trước:
- **Kết nối băm là thuật toán chính:** có tính chất phân rã và thắng khi bảng lớn.
- **Chỉ mục và trộn là thuật toán phụ.**
- **Băm lai là cải tiến của băm.**

| Bước | Chỉ mục (phụ) | Trộn (phụ) | Băm (chính) | Băm lai (cải tiến) |
|---|---|---|---|---|
| Bài toán | s01-09 ✓ | s01-09 ✓ | s01-09 ✓ | — |
| Ví dụ, động cơ | s05-01 ✓ | s05-05 ✓ (nay có ms) | s05-10 ✓ | s05-15 ✓ |
| Ứng dụng | s01-11 ✓ | ✓ | ✓ | ✓ |
| Tính chất và chứng minh | — | — | s05-10 ✓, nay đủ "rời nhau" | — |
| Ý tưởng | s05-01 ✓ | s05-05 ✓ | s05-10 ✓ | s05-15 ✓ |
| Mã giả, hàm con có tên | s05-02 ✓ | s05-06 ✓ | s05-11 ✓ | s05-16 **chưa đủ** |
| Chạy tay ngay sau mã giả | s05-03 (**thừa**) | s05-07 (**thừa**) | s05-12 ✓, hình đã đúng | không cần |
| Cài đặt | — | — | **thiếu**, ý rải ở s05-11 và s05-14 | — |
| Bất biến | — | s05-08 (**thừa**) | **thiếu** | — |
| Thời gian, bộ nhớ | s05-04 ✓ | s05-09 ✓ | s05-13 ✓ | s05-16, s05-17 ✓ |
| Tốt, xấu, trung bình | đệm rỗng / nút trong | đã sắp / chưa sắp | **chưa gọi tên** | — |
| Cải tiến | — | — | s05-15 → s05-17 ✓ | — |
| Bài tập cuối mạch | — | — | **thiếu trang** | một dòng ở s05-17 |

**Các chỗ lệch trình tự:**
1. **Ngược vai chính và phụ.** Hai thuật toán phụ được đi gần đủ vòng: chỉ mục có chạy tay (s05-03); trộn có cả chạy tay lẫn trang bất biến (s05-07, s05-08). Thuật toán chính (băm) lại không có bất biến và không có trang cài đặt.
2. **Băm thiếu bước cài đặt.** Các ý cài đặt nằm rải rác:
   - $h'\ne h$ ở chú thích s05-11;
   - "bảng nhỏ hơn" ở đầu s05-11;
   - phân hoạch đệ quy và tràn ở đầu s05-14, vốn là trang so sánh.

   Chưa trang nào nói về cách chọn $n_h$, hay việc ghi mỗi phân hoạch thành vùng liền (nguồn gốc của $2n_h$).
3. **Phân hoạch đệ quy là một biến thể nhưng không đi vòng rút gọn.** Có ý tưởng (một dòng) và chi phí, nhưng không có mã giả, dù chỉ một dòng "PHÂN-HOẠCH lại $s_i$, $r_i$ bằng hàm băm khác khi $s_i>M$".
4. **Tốt, xấu, trung bình của băm chưa được gọi tên:**
   - tốt nhất: $s$ vừa bộ nhớ, $b_r+b_s$;
   - trung bình: băm đều, $3(b_r+b_s)$;
   - xấu nhất: khóa lệch, dẫn tới tràn hoặc phải đệ quy (M = 3: 6 500 lần truyền).
5. **Mã giả của cải tiến chưa đầy đủ** (s05-16): hai thủ tục trùng tên, $W_0$ không được truyền vào, phần chính không có tên.
6. **Bài tập cuối mạch** vẫn chỉ là một dòng 13.5 ở s05-17, trong khi mạch 2, 3, 4 đều có trang bài tập riêng (s02-12, s03-10, s04-11).
7. **Những chỗ đúng quy tắc:**
   - ứng dụng không lặp lại trong mạch;
   - fragment chỉ có ở ba trang chạy tay đứng ngay sau listing (s05-03, s05-07, s05-12);
   - băm lai đi vòng rút gọn.

---

## Còn cần sửa (xếp theo ưu tiên)

### A. Ý đồ: khi nào dùng cách nào (không thêm trang)

1. **s05-17, trả lời "băm lai để làm gì".** Thay dòng *Diễn giải* bằng hai câu:
   - "Cùng 19 khối trống: dùng làm lô 5 bớt 794 lần định vị (4 190 → 1 015,6 ms); giữ $s_0$ bớt 200 lần truyền và 102 lần định vị (→ 3 762 ms). $t_S=40\,t_T$ nên bớt định vị lợi hơn."
   - "Bảng mẫu nhỏ: theo khối ($\ell=5$) thắng cả ba. Băm lai lợi khi phần giữ được lớn: M gần $b_s$ thì gần như cả $s$ ở bộ nhớ, chi phí tiến về $b_r+b_s$."

   Bên s05-16, nối vào dòng *Trực quan*: "giữ trọn $s$ ($n_h=1$): còn $b_r+b_s$, là trường hợp tốt nhất của băm". Sinh viên sẽ thấy băm lai nối hai đầu, từ $3(b_r+b_s)$ tới $b_r+b_s$.
2. **s05-04, thêm mốc.** Nối vào dòng *Trực quan*: "5 000 sinh viên: 123 410 ms, chậm gần 26 lần so với theo khối (M = 3: 4 810 ms)." Đổi dòng đầu s05-05 thành: "Chỉ mục, 5 000 sinh viên: 123 410 ms; theo khối, M = 3: quét đăng ký học 100 lần, 4 810 ms." Như vậy hai trang nối nhau bằng cùng hai con số.
3. **s05-09, nói hết về vai và kết luận.**
   - Dòng *Mô hình*: "$b_b=1$; từ đây $r$: đăng ký học (400), $s$: sinh viên (100), đổi vai so với s05-01 → s05-05. ID là khóa của $s$, nên mỗi $G_s$ một bản ghi."
   - Dòng *Trực quan*: "đã sắp 2 050 ms < theo khối 4 810 ms < chưa sắp 34 654 ms; sắp chiếm 8 600 trong 9 100 lần truyền."
   - Thêm cột "cách tính" vào bảng: "6 800 (s02-11) + 400 ghi"; "100·13 + 100, D = 34, p = 6".
4. **s05-00:** sửa dòng từ khóa thành "chỉ mục trả lời θ · đã sắp, so bằng · so bằng, chia bằng hàm băm · giữ phân hoạch 0", để mỗi điều kiện đi kèm đúng một cách.

### B. Nguồn gốc số liệu, nhãn hình (không thêm trang)

5. **s05-13, giải thích $2n_h$.** Thay dòng *Trực quan* bằng:
   - "Mỗi khối: đọc, ghi, đọc lại."
   - "$2n_h$ ở (2): mỗi $r_i$, $s_i$ có tối đa một khối ghi dở. $2n_h$ ở (3): mỗi phân hoạch nằm liền, đọc lại với một lần định vị. Chia hết và $b_b=1$ thì không có khối dở (s05-17: 1 500, 1 010)."
   - Thêm vào dòng *Mô hình*: "ví dụ $s_i=20=M$: đúng sát giới hạn khi bỏ khối đệm dò". Câu này xóa chỗ không khớp với hình s05-12.
6. **s05-15, sửa nhãn.**
   - Ghi "$n_h=4$" cạnh nhãn "lô 5" của dải giữa.
   - Sửa dòng đầu trang: "$M=25$, $n_h=5$ (để $s_0=20$ vừa $25-5$): băm 4 190 ms, trống 19 khối."
7. **s05-17, ngoặc nhãn cho 908:** (1) đọc $r$, $s$ · (2) ghi $r_{1..4}$, $s_{1..4}$, với 320 = 400 − 80 · (3) dựng, dò 4 cặp. Ba nhãn khớp với ba dòng (1)(2)(3) ở s05-13.
8. **s05-12, hoàn thiện hình** (trang chạy tay, được dùng fragment):
   - Vẽ $W_1$ thành 5 thùng theo $h'$ = thứ tự chữ cái mod 5: aA ở thùng 1, mB ở thùng 3, dN ở thùng 4. Khi a3 dò, tô thùng 1.
   - Đặt cạnh một ô nhỏ: "dùng h (mod 3): cả ba rơi vào thùng 1".
   - Thêm bộ đếm: "mỗi bản ghi đọc, ghi, đọc lại: 3·(7 + 5) = 36", bản thu nhỏ của $3(b_r+b_s)$.
9. **s05-14, dòng đệ quy:**
   - Cột $n_h$ ghi "$2^6=64$".
   - Gọi tên q: "q: số lượt chia".
   - Ghi rõ "bỏ qua $2n_h=128$ lần định vị của bước dựng, dò", hoặc sửa thành 6 128 lần định vị và 25 162 ms (khi đó sửa cả s06-03).
10. **s05-07:** nối vào dòng cuối (đã hiện ở lượt bấm 6): "mỗi bản ghi của $r$, $s$ đọc một lần: 7 + 5, tức $b_r+b_s$."

### C. Hoàn thiện vòng của thuật toán chính (đổi trang)

11. **Trang mới "Cài đặt và tính đúng: kết nối băm"**, đặt sau s05-12, trước s05-13.
    - *Cài đặt (nửa trái):*
      - Lấy bảng nhỏ làm quan hệ dựng. Ví dụ M = 20, $b_b=1$: dựng bằng đăng ký học cần $n_h\ge20$ và $21>20$, phải đệ quy; dựng bằng sinh viên thì $n_h=5$ là đủ.
      - $h'\ne h$.
      - $n_h=\lceil b_s/M\rceil$, dự trù thêm khi khóa lệch.
      - Ghi mỗi phân hoạch thành vùng liền.
      - Tràn và phân hoạch đệ quy: chuyển hai dòng định nghĩa từ s05-14 sang đây, kèm một dòng mã giả "nếu $s_i>M$: KẾT-NỐI-BĂM($r_i$, $s_i$) với hàm băm khác". s05-14 dùng chỗ trống đó cho mục 9.
    - *Tính đúng (nửa phải):*
      - Bất biến: "sau cặp i, đã xuất $(r_0\bowtie s_0)\cup\dots\cup(r_i\bowtie s_i)$".
      - Khởi tạo: rỗng.
      - Duy trì: DÒ tra thùng $h'$ rồi so A, nên xuất đúng $r_i\bowtie s_i$.
      - Kết thúc: theo phân rã ở s05-10.
    - *Hình nhỏ:* lưới cặp 7 × 5 như s04-02, nhưng xếp hàng và cột theo h.
      - Hàng: f7 | a3, d8, d13, m5 | b1, q6.
      - Cột: cL | aA, dN, mB | bG.
      - Ba khối chéo tô nền, ghi số cặp xét 1, 12, 2. Các ô ngoài chéo xám nhạt, nhãn "không xét".
      - Năm chấm cặp khớp đều nằm trong khối chéo. Chú thích: "xét 15 thay cho 35 cặp".
    - *Trường hợp:* tốt nhất $s$ vừa bộ nhớ, $b_r+b_s$; trung bình băm đều, $3(b_r+b_s)$; xấu nhất khóa lệch, tràn hoặc phải đệ quy.
    - **Trang được bỏ: s05-03.** Chỉ mục là thuật toán phụ, chỉ cần vòng rút gọn. Gộp vào khoảng trống dưới dòng *Trực quan* của s05-04 một dòng: "Ví dụ nhỏ (s01-09): 7 lần tra, kể cả f7 và q6 không khớp; cL không được đọc."
12. **s05-16, mã giả đầy đủ:**
    ```
    KẾT-NỐI-BĂM-LAI(r, s)
      W₀, s₁, …, s[nₕ−1] ← PHÂN-HOẠCH-GIỮ(s)        ▷ giữ s₀
      r₁, …, r[nₕ−1] ← PHÂN-HOẠCH-DÒ(r, W₀)         ▷ dò r₀ ngay
      với i ← 1..nₕ − 1: Wᵢ ← DỰNG(sᵢ); DÒ(rᵢ, Wᵢ)
    ```
    Hai hàm con giữ dòng mô tả "như PHÂN-HOẠCH, nhưng …". Đổi tên như vậy xóa chỗ trùng tên và truyền $W_0$ tường minh.

### D. Bài tập cuối mạch (đổi trang)

13. **Trang mới "Bài tập: kết nối băm và băm lai"**, đặt cuối mạch, sau s05-17.
    - Bài tập 13.5, chuyển từ s05-17 sang.
    - "M = 20, $b_b=1$: lấy bảng nào làm quan hệ dựng để một lượt phân hoạch là đủ?"
    - "M = 25, $b_b=1$: chọn $n_h=4$ thì $s_0$ có vừa bộ nhớ không?" (25 > 21, không vừa). Câu này để sinh viên tự tìm ra lý do của $n_h=5$.
    - "Bộ nhớ flash, $t_S=2\,t_T$: với 19 khối trống, nên làm lô 5 hay giữ $s_0$?" Câu này nối với mục 1 và với mạch 7.

    **Trang được bỏ: s05-08** (tính đúng của trộn, thuật toán phụ). Rút thành một dòng "**Bảo đảm:** $v_k$ tăng; mọi $t_r$ trước $u_r$ có A < $v_k$ và đã ghép đủ", đặt dưới listing trái của s05-06. Chỗ trống ở đó (khoảng y 710–830 trên ảnh) đủ cho một dòng, giống cách s05-02 làm với chỉ mục.

### Ngân sách trang

| Thay đổi | Trang |
|---|---|
| Thêm "Cài đặt và tính đúng: kết nối băm" (sau s05-12) | +1 |
| Bỏ s05-03, gộp một dòng vào s05-04 | −1 |
| Thêm "Bài tập: kết nối băm và băm lai" (cuối mạch) | +1 |
| Bỏ s05-08, rút thành dòng "Bảo đảm" ở s05-06 | −1 |
| Các mục A, B, mục 12: sửa trên trang có sẵn | 0 |
| **Tổng** | **0** (mạch vẫn 18 trang; bài giảng vẫn 72 trang) |

Nếu chỉ làm được một cặp đổi trang, nên ưu tiên cặp đầu (cài đặt và tính đúng của băm). Khi đó đưa các câu bài tập ở mục 13 vào s05-17 và đổi tiêu đề trang thành "Ví dụ và bài tập: kết nối băm lai, M = 25".

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

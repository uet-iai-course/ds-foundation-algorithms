# Nhận xét của Claude CLI (thay Codex): mạch 5 "Kết nối dùng chỉ mục, trộn, băm và băm lai", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b`; 18 trang (lec13-s05-00, lec13-s05-01, lec13-s05-02, lec13-s05-03, lec13-s05-04, lec13-s05-05, lec13-s05-06, lec13-s05-07, lec13-s05-08, lec13-s05-09, lec13-s05-10, lec13-s05-11, lec13-s05-12, lec13-s05-13, lec13-s05-14, lec13-s05-15, lec13-s05-16, lec13-s05-17).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-22-vong4.md`.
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
# Nhận xét bản chỉnh sửa mạch 5: Kết nối dùng chỉ mục, trộn, băm và băm lai (lec13-s05-00 → lec13-s05-17)

**Tóm tắt.** Vòng này gần như không thay đổi. So với những gì nhận xét trước ghi lại, tôi chỉ thấy hai chỗ khác:

- **lec13-s05-04:** dòng *Trực quan* có thêm "$n_r\le1$ (đệm rỗng)". Thay đổi này có ích vì nhờ nó câu tự kiểm tra ở s06-05 ("3 sinh viên ở bộ nhớ; B+-Tree $h_i=4$, đệm rỗng: chọn cách nào?") trả lời được từ mặt trang.
- **lec13-s05-00:** dòng từ khóa có mục "quan hệ dựng". Mục này không phải là điều kiện, nên đặt trong danh sách điều kiện lại làm phép ghép "mỗi cách một điều kiện" rối hơn.

Ngoài hai chỗ trên, 14 đề xuất của lần trước vẫn chưa làm, kể cả ba thay đổi cấu trúc:
- trang cài đặt và tính đúng cho kết nối băm;
- mã giả băm lai đầy đủ;
- trang bài tập cuối mạch.

Lần đọc này còn ra thêm năm chỗ mà nhận xét trước chưa nêu:
- $n_h$ chưa được định nghĩa;
- con số "2 lượt đăng ký" không rõ từ đâu ra;
- trộn không ghi điều kiện so bằng;
- giả thiết "$G_s$ vừa bộ nhớ" không có ví dụ nào minh họa;
- các tham số của dòng "gấp 100" không có nguồn.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 18 trang, cộng với những gì mạch 1–4 đã dạy.)*

### 1. Ý đồ của phần này

Mạch 4 dừng ở kết nối theo khối. Cách này dùng được với mọi θ nhưng phải quét lại quan hệ trong: với $M=3$, quét bảng đăng ký học 100 lần, mất 4 810 ms. Mạch 5 đưa ra ba cách tìm cặp khớp mà không quét lại, mỗi cách dựa vào một điều kiện:
- **dùng chỉ mục:** có chỉ mục trả lời θ;
- **trộn:** hai bảng đã sắp;
- **băm:** điều kiện là so bằng, nên chia được cả hai bảng bằng cùng một hàm băm.

Cuối mạch là băm lai: dùng bộ nhớ còn trống trong lúc phân hoạch để giữ một phần quan hệ dựng.

Ý "mỗi cách khi nào thắng theo khối" chỉ rút ra được một phần:
- **Chỉ mục:** rút ra được (s05-04): $n_r\le3$ nếu nút trong ở bộ đệm, $n_r=1$ nếu đệm rỗng.
- **Băm:** rút ra được (s05-14): thua khi $M=20$, nhanh hơn 2,5 lần khi bảng gấp 100.
- **Trộn chưa sắp:** 34 654 ms, gấp 7 lần theo khối. Trang không nói ra; sinh viên phải tự nối s05-09 với s05-05.
- **Băm lai:** **không rút ra được từ trang chiếu** (lec13-s05-17). Trên trang, theo khối (250 ms) thắng cả ba biến thể băm.

### 2. Từng phương pháp

**a) Kết nối dùng chỉ mục (s05-01 → s05-04)**
- *Ý tưởng:* mỗi $t_r$ đi theo chỉ mục trên $s$ xuống thẳng các $t_s$ khớp, không quét cả $s$.
- *Từng bước:* đọc $r$ theo khối. Với mỗi $t_r$, tra chỉ mục bằng TÌM, TÌM-KHOẢNG hay TRA-BĂM-TĨNH để lấy tập $T$. Ghép $t_r$ với từng phần tử của $T$.
- *Vì sao giải được vấn đề:* 2 sinh viên tốn 6 lần đọc (24,6 ms), thay cho một lần quét 400 khối (44 ms).
- *Khác theo khối:* chi phí tăng theo số bản ghi $n_r$, không tăng theo $b_s$.
- *Chỗ hổng:*
  - Con số "2 lượt đăng ký" mỗi sinh viên (hình s05-01, số "+2" trong $c_s$ ở s05-04) **không rút ra được từ trang chiếu**. Nó là trung bình 10 000 / 5 000 = 2. Hai lượt nằm ở 2 khối rải rác vì chỉ mục không phân cụm, chính là B+-Tree đã gây 41 000 ms ở s01-07. Trang không nối lại với chi tiết đó, trong khi đây là cặp đối chiếu rất đắt giá: cùng chỉ mục ấy, dùng để sắp thì rất tệ, dùng cho 2 sinh viên thì rất tốt.
  - Trang không nói vì sao (1) $b_r(t_S+t_T)$ có một lần định vị cho mỗi khối của $r$: các lần tra chen vào giữa nên đầu đọc phải quay về.
  - Ngưỡng "$n_r\le3$" cần phép tính $3\cdot12{,}3=36{,}9\le44<49{,}2$. Số 44 nằm ở s05-01, ba trang trước.
  - Trang không kết luận rằng dòng 5 000 sinh viên (123 410 ms) chậm gấp 26 lần theo khối.

**b) Kết nối trộn (s05-05 → s05-09)**
- *Ý tưởng:* hai bảng đã sắp theo A thì các bản ghi cùng giá trị nằm liền nhau. Đi một lượt song song như TRỘN, ghép theo từng nhóm.
- *Từng bước:*
  1. Lấy nhóm $G_s$: các bản ghi liền nhau của $s$ có cùng giá trị v.
  2. Dời $u_r$ qua các bản ghi có A < v.
  3. Ghép mọi $t_r$ có A = v với cả nhóm.
  4. Lặp tới khi $s$ hết.

  Bảng chạy tay ở s05-07 và bất biến ở s05-08 kể lại được.
- *Vì sao giải được vấn đề:* đã sắp thì mỗi khối đọc một lần, tổng 2 050 ms, thay cho 4 810 ms.
- *Khác chỉ mục:* dựa vào thứ tự chứ không dựa vào chỉ mục; đọc tuần tự, không tra từng bản ghi.
- *Chỗ hổng:*
  - **Điều kiện so bằng không có trên trang** (lec13-s05-06). Đầu vào chỉ ghi "$r$, $s$ theo $A$". s05-00 lại gắn "so bằng" với băm, trong khi s06-02 ghi trộn cũng cần so bằng.
  - **Giả thiết "$G_s$ vừa bộ nhớ" chưa có ví dụ nào minh họa** (lec13-s05-05, s05-07). Trong ví dụ, mọi $G_s$ chỉ có một bản ghi, nên dòng "$G_s$ duyệt lại cho mỗi $t_r$" không bao giờ thật sự chạy. Sinh viên không thấy vì sao cần giả thiết này.
  - Đổi vai ở s05-09 ($r$ nay là đăng ký học, $s$ là sinh viên) chưa được nói ra. Hệ quả của nó cũng chưa được nói: ID là khóa của $s$, nên $G_s$ luôn có một bản ghi.
  - **Nguồn của 1 400 và 1 268 không rút ra được từ trang chiếu** (lec13-s05-09). Mạch 2 chỉ sắp bảng đăng ký học. Bảng sinh viên cần thêm $D=34$, $p=6$, cho $100\cdot13+100$ lần truyền và $68+1\,100+100$ lần định vị.

**c) Kết nối băm (s05-10 → s05-14)**
- *Ý tưởng:* chia hai bảng bằng cùng một hàm h. Bản ghi cùng A thì cùng h, nên chỉ cần ghép từng cặp $r_i$, $s_i$. Các phần rời nhau, nên không cặp nào bị xuất hai lần.
- *Từng bước:*
  1. PHÂN-HOẠCH $s$ rồi $r$: đọc theo lô, bỏ mỗi bản ghi vào lô ra $h(t.A)$, lô đầy thì ghi nối.
  2. Với mỗi i: DỰNG bảng băm $W_i$ từ $s_i$ theo một hàm $h'$ khác h.
  3. DÒ: đọc $r_i$ từng khối; mỗi $t_r$ tra thùng $h'$ của nó, so A, khớp thì xuất.

  Hình s05-12 cho thấy bộ nhớ giữ trọn $W_i$ cộng một khối đệm dò. Câu hỏi "phân hoạch nào phải vừa bộ nhớ" được đặt ra rồi trả lời ngay trên hình, cách làm tốt.
- *Vì sao giải được vấn đề:* không cần sắp; mỗi khối chỉ đọc, ghi, rồi đọc lại.
- *Khác trộn:* thay "sắp" bằng "chia theo h"; chỉ ghép trong cùng một cặp.
- *Chỗ hổng:*
  - **$n_h$ chưa được định nghĩa** (lec13-s05-10, s05-11). Ký hiệu xuất hiện ở cận trên của phép hợp và trong giả thiết $(n_h+1)b_b\le M$. Trang không ghi "$n_h$: số phân hoạch, h lấy giá trị 0..$n_h-1$". Sinh viên phải tự đoán từ "mod 3" trên hình.
  - Giả thiết ở s05-11 gộp hai ràng buộc bộ nhớ của hai pha vào một dòng: pha phân hoạch cần một lô vào và $n_h$ lô ra; pha dựng cần $s_i$ vừa bộ nhớ.
  - Nhãn "a3: chỉ khớp aA" (s05-12) không có thùng $h'$ để đối chiếu.
  - **Các số hạng $2n_h$ không rút ra được từ trang chiếu** (lec13-s05-13).
  - Dòng $M\gtrsim\sqrt{b_sb_b}\approx17{,}3\le20$ không nói ra kết luận "một lượt phân hoạch là đủ".
  - Ví dụ s05-13 có $s_i=20=M$, nên không còn chỗ cho khối đệm dò mà hình s05-12 vẽ.
  - **Dòng "gấp 100" không rút ra được từ trang chiếu** (lec13-s05-14). Trang không cho $b_r=40\,000$, $b_s=10\,000$, và không nói vì sao chọn $n_h=25$, $b_b=15$.

**d) Phân hoạch đệ quy và tràn (s05-14)**
- *Ý tưởng:* khi $s_i$ không vừa bộ nhớ thì chia tiếp. Mỗi lượt chia mỗi phần thành $\lfloor M/b_b\rfloor-1$ phần.
- Sinh viên kể được định nghĩa, nhưng chỗ chuyển sang $q=\lceil\log_2(100/3)\rceil$ thì không. Cơ số 2 chính là $\lfloor3/1\rfloor-1$, và cách đếm này giống hệt số lượt $p$ của sắp–trộn ở mạch 2. Trang không nói ra cả hai điều đó.
- Không có mã giả, dù chỉ một dòng.

**e) Kết nối băm lai (s05-15 → s05-17)**
- *Ý tưởng:* trong lúc phân hoạch, bộ nhớ còn trống 19 khối. Dùng chúng giữ $s_0$, để bản ghi của $r$ thuộc phân hoạch 0 dò ngay, không phải ghi ra đĩa rồi đọc lại.
- *Từng bước:*
  1. Phân hoạch $s$: bản ghi có h = 0 chèn vào $W_0$.
  2. Phân hoạch $r$: bản ghi có h = 0 tra $W_0$ và xuất ngay.
  3. Các cặp còn lại chạy như kết nối băm.
- *Khác kết nối băm:* bộ nhớ trống được dùng để chứa dữ liệu. Hình ba dải ở s05-15 rất rõ: cùng 19 khối trống, đem dùng cho lô lớn thì bớt định vị, đem giữ $s_0$ thì bớt truyền.
- *Chỗ hổng:*
  - Dải giữa vẽ $n_h=4$ mà không ghi nhãn, trong khi dòng đầu trang ghi $n_h=5$.
  - Lý do chọn $n_h=5$ chỉ suy được bằng cách tự đặt $25-5=20=b_{s_0}$.
  - Con số 4 190 ms nêu ở s05-15 mà hai trang sau mới có nguồn.
  - **Băm lai lợi khi nào: không rút ra được từ trang chiếu** (lec13-s05-17).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ chưa kể được |
|---|---|---|
| $b_r(t_S+t_T)+n_rc_s$, $c_s=(h_i+2)(t_S+t_T)$ (s05-04) | (1) đọc từng khối của $r$; (2) mỗi $t_r$ tra một lần: $h_i$ nút cộng 2 khối dữ liệu, mỗi khối một lần định vị và một lần truyền. | Nguồn của số "2" (10 000/5 000). Vì sao mỗi khối $r$ có một lần định vị riêng. Phép tính ra ngưỡng $n_r\le3$. |
| $b_r+b_s$; $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil$ (s05-09) | Mỗi khối đọc một lần; mỗi lô một lần định vị. | Các dòng của bảng "chưa sắp" không có cách tính. |
| $r\bowtie s=\bigcup_i r_i\bowtie s_i$; $t_r.A=t_s.A\Rightarrow$ cùng h; phần rời nhau (s05-10) | Cặp khớp luôn cùng chỉ số i (không sót); các phần rời nhau (không trùng). | $n_h$ chưa được định nghĩa. |
| $(n_h+1)b_b\le M$ (s05-11) | Một lô vào cộng $n_h$ lô ra phải vừa bộ nhớ. | Đứng chung một dòng với giả thiết "không tràn" của pha khác. |
| $n_h\ge\lceil b_s/M\rceil$, …, $M^2\ge b_sb_b+Mb_b$, $M\gtrsim\sqrt{b_sb_b}$ (s05-13) | Mỗi $s_i$ phải vừa M, nên cần ít nhất $b_s/M$ phần; mọi lô phải vừa M; nhân hai vế với M. | Thiếu câu kết luận "một lượt là đủ". |
| $\le3(b_r+b_s)+4n_h$ và cột định vị (s05-13) | Mỗi khối được đọc, ghi, đọc lại. | Hai số hạng $2n_h$ và dấu ≤. |
| $q=\lceil\log_2(100/3)\rceil$; $2\cdot500\cdot6+500$ (s05-14) | Mỗi lượt đọc và ghi 500 khối; lượt cuối chỉ đọc. | Cơ số 2 từ đâu. Tên của q. 128 lần định vị của pha dựng, dò bị bỏ. |
| $M-n_hb_b$; $3(b_r+b_s)-2(b_{r_0}+b_{s_0})$ (s05-16) | Phần bộ nhớ còn lại sau các lô; phân hoạch 0 không bị ghi ra rồi đọc lại. | Kể được. |
| $908=(400+100)+(320+80)+2\cdot4$ (s05-17) | Đọc hai bảng; ghi 4 phần còn lại của mỗi bảng; dựng, dò 4 cặp. | Không có nhãn nối với các dòng (1)(2)(3) của s05-13. |

**Tóm lại:** sinh viên kể được ý tưởng và cách chạy của bốn thuật toán chính. Những chỗ "không rút ra được", xếp theo mức cần sửa:
1. Băm lai lợi khi nào (s05-17).
2. Nguồn của $2n_h$, của "gấp 100" và của bảng "chưa sắp" (s05-13, s05-14, s05-09).
3. $n_h$ và "2 lượt đăng ký" chưa được định nghĩa hay giải thích (s05-10, s05-01, s05-04).
4. Trộn thiếu điều kiện so bằng và thiếu ví dụ cho nhóm $G_s$ (s05-06).

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| # | Đề xuất trước | Hiện trạng | Đánh giá |
|---|---|---|---|
| 1 | s05-00: mỗi điều kiện đi kèm đúng một cách | Chưa | Vẫn "hai bảng đã sắp · so bằng, hàm băm". Mục "quan hệ dựng" chen vào giữa danh sách điều kiện. |
| 2 | s05-04: mốc so với theo khối | Một phần | Có thêm "$n_r\le1$ (đệm rỗng)", đúng và khớp với s06-05. Chưa có câu "123 410 ms, chậm 26 lần so với 4 810 ms". |
| 3 | s05-05: câu chuyển tiếp | Như lần trước | Có 4 810 ms, chưa nối với 123 410 ms. |
| 4 | s05-09: vai, mốc, cột cách tính | Chưa thêm gì | — |
| 5 | s05-16, s05-17: băm lai lợi khi nào | Chưa thêm gì | — |
| 6 | s05-12: thùng $h'$, bộ đếm 36 | Chưa | — |
| 7 | s05-13: giải thích $2n_h$ | Chưa | — |
| 8 | s05-14: cột $n_h$ = 64, tên q, 128 lần định vị | Chưa | — |
| 9 | s05-15: nhãn $n_h=4$, lý do của $n_h=5$ | Chưa | — |
| 11 | s05-17: ngoặc nhãn cho 908 | Chưa | — |
| 12 | Trang cài đặt và tính đúng cho băm, bỏ s05-03 | Chưa | Vẫn là chỗ lệch trình tự lớn nhất. |
| 13 | Mã giả băm lai đầy đủ | Chưa | Vẫn có hai thủ tục trùng tên PHÂN-HOẠCH-LAI, và $W_0$ không được truyền vào. |
| 14 | Trang bài tập, bỏ s05-08 | Chưa | — |
| 15 | s05-07: "7 + 5 = $b_r+b_s$" | Chưa | — |

(Đề xuất 10 và "rời nhau" đã làm từ vòng trước.)

**Tổng kết:** vòng này làm một phần đề xuất 2. Còn lại không đổi. Điểm vì vậy giữ nguyên.

---

## Đối chiếu trình tự NT-DSFA-14

Phân vai: **băm là thuật toán chính**; chỉ mục và trộn là thuật toán phụ; băm lai là cải tiến; phân hoạch đệ quy là biến thể.

| Bước | Chỉ mục | Trộn | Băm | Băm lai |
|---|---|---|---|---|
| Bài toán, ví dụ | s01-09 ✓ | s01-09 ✓ | s01-09 ✓ | — |
| Ứng dụng (mạch 1) | s01-11 ✓ | ✓ | ✓ | ✓ |
| Tính chất, chứng minh | — | (nằm trong bất biến) | s05-10 ✓ | — |
| Ý tưởng | s05-01 ✓ | s05-05 ✓ | s05-10 ✓ | s05-15 ✓ |
| Mã giả, hàm con có tên | s05-02 ✓ | s05-06 ✓ | s05-11 ✓ | s05-16 **chưa đủ** |
| Chạy tay ngay sau mã giả | s05-03 **thừa** | s05-07 **thừa** | s05-12 ✓ | — |
| Cài đặt | — | — | **thiếu** (rải ở s05-11, s05-14) | — |
| Bất biến | dòng Bảo đảm ✓ | s05-08 **thừa** | **thiếu** | — |
| Thời gian, bộ nhớ | s05-04 ✓ | s05-09 ✓ | s05-13 ✓ | s05-16, s05-17 ✓ |
| Tốt, xấu, trung bình | đệm rỗng / nút trong | đã sắp / chưa sắp | **chưa gọi tên** | — |
| Bài tập cuối mạch | — | — | **chỉ một dòng ở s05-17** | — |

**Các chỗ lệch trình tự:**
1. **Ngược vai chính và phụ.** Hai thuật toán phụ được đi gần đủ vòng: có chạy tay (s05-03, s05-07) và có trang bất biến (s05-08). Thuật toán chính lại thiếu cả cài đặt lẫn bất biến.
2. **Cài đặt của băm nằm sai chỗ.** Phân hoạch đệ quy và tràn được định nghĩa ở đầu trang *So sánh* (s05-14). Ý $h'\ne h$ và "bảng nhỏ làm quan hệ dựng" nằm trong mã giả s05-11. Cách chọn $n_h$ và việc ghi mỗi phân hoạch thành vùng liền (nguồn gốc của $2n_h$) không có ở trang nào.
3. **Biến thể đệ quy chưa đi vòng rút gọn.** Có ý tưởng và chi phí nhưng không có mã giả.
4. **Tốt, xấu, trung bình của băm chưa được gọi tên:**
   - tốt nhất: $s$ vừa bộ nhớ, chi phí $b_r+b_s$;
   - trung bình: băm đều, $3(b_r+b_s)$;
   - xấu nhất: khóa lệch, dẫn tới tràn hoặc phải đệ quy (6 500 lần truyền).
5. **Mã giả cải tiến** (s05-16) chưa phải một thủ tục có tên và có tham số đầy đủ.
6. **Bài tập cuối mạch** chỉ là một dòng, trong khi mạch 2, 3, 4 đều có trang riêng.
7. **Những chỗ đúng quy tắc:**
   - fragment chỉ có ở ba trang chạy tay đứng ngay sau listing (s05-03, s05-07, s05-12);
   - ứng dụng không lặp lại trong mạch;
   - băm lai đi vòng rút gọn.

---

## Còn cần sửa (xếp theo ưu tiên)

### A. Ý đồ: khi nào dùng cách nào (0 trang)

1. **s05-17, trả lời "học băm lai để làm gì".**
   - Thay bảng bằng bốn thanh ngang xếp chồng cùng tỉ lệ, giống kiểu hình ở s02-11 và s06-03. Phần định vị màu lam, phần truyền màu đỏ gạch:
     - băm: 4 040 + 150 = 4 190;
     - băm lai: 3 632 + 130 = 3 762;
     - lô 5: 864 + 151,6 = 1 015,6;
     - theo khối: 40 + 210 = 250.

     Nhìn hình là thấy ngay định vị chiếm gần hết thời gian, nên lô 5 thắng giữ $s_0$.
   - Thay dòng *Diễn giải* bằng: "Cùng 19 khối trống: lô 5 bớt 794 lần định vị; giữ $s_0$ bớt 200 lần truyền và 102 lần định vị. $t_S=40\,t_T$ nên bớt định vị lợi hơn. Bảng mẫu nhỏ ($\ell=5$): theo khối thắng cả ba. Băm lai lợi khi M gần $b_s$ (giữ gần trọn $s$, chi phí tiến về $b_r+b_s$) hoặc khi định vị rẻ (flash, mạch 7)."
   - Thêm ngoặc nhãn dưới phép tính 908: (1) đọc $r$, $s$; (2) ghi $r_{1..4}$, $s_{1..4}$, với 320 = 400 − 80; (3) dựng, dò.
2. **s05-04.** Viết lại dòng *Trực quan*: "$3\cdot12{,}3=36{,}9\le44<4\cdot12{,}3$: thắng quét khi $n_r\le3$ (đệm nút trong), $n_r=1$ (đệm rỗng). 5 000 sinh viên: 123 410 ms, chậm 26 lần so với theo khối (4 810 ms)." Thêm vào chú thích (1): "mỗi khối $r$ một lần định vị vì các lần tra chen giữa".
3. **s05-09.** Viết lại hai dòng:
   - *Mô hình:* "từ đây $r$: đăng ký học, $s$: sinh viên; ID là khóa của $s$ nên mỗi $G_s$ một bản ghi."
   - *Trực quan:* "đã sắp 2 050 < theo khối 4 810 < chưa sắp 34 654 ms; sắp chiếm 8 600/9 100 lần truyền."

   Thêm cột "cách tính": "6 800 (s02-11) + 400"; "$D=34$, $p=6$: $100\cdot13+100$".
4. **s05-00.** Tách hai dòng:
   - điều kiện: "chỉ mục trả lời θ · so bằng, đã sắp · so bằng, chia bằng hàm băm";
   - từ khóa: "quan hệ dựng, dò · giữ phân hoạch 0".

### B. Định nghĩa, nhãn và nguồn gốc số liệu (0 trang)

5. **s05-01.** Thêm nhãn cạnh ngoặc "2 lượt đăng ký": "trung bình 10 000/5 000; chỉ mục không phân cụm (s01-07): khối rải rác". Sửa dòng đầu thành "Sau phép chọn còn 2 sinh viên ở bộ nhớ: …".
6. **s05-06.** Đầu vào thêm "θ: $r.A=s.A$". Giả thiết thêm "($G_s$ duyệt lại cho mỗi $t_r$ cùng giá trị; nhóm nhiều bản ghi thì phải giữ cả nhóm)".
7. **s05-10.** Thêm vào Định nghĩa: "$h$ lấy giá trị $0..n_h-1$; $n_h$: số phân hoạch (hình: $n_h=3$)".
8. **s05-11.** Tách giả thiết theo pha: "phân hoạch: $(n_h+1)b_b\le M$ · dựng: mỗi $s_i$ (cùng bảng băm) vừa bộ nhớ". Thêm dòng **Bảo đảm** ở chỗ trống dưới khung phải (khoảng y 710–830 trên ảnh): "sau cặp i đã xuất $(r_0\bowtie s_0)\cup\dots\cup(r_i\bowtie s_i)$; DÒ so A nên thùng $h'$ trùng không gây cặp sai".
9. **s05-12** (trang chạy tay, được dùng fragment). Vẽ $W_1$ thành các thùng theo $h'$, tô thùng khi a3 dò. Thêm ô nhỏ "dùng h: cả ba rơi vào một thùng".
10. **s05-13.**
    - Dòng cuối: "$\sqrt{300}\approx17{,}3\le20$: một lượt phân hoạch là đủ".
    - Dòng *Trực quan* thêm: "$2n_h$ ở (2): mỗi phân hoạch tối đa một lô ghi dở; ở (3): mỗi phân hoạch nằm liền, đọc lại với một lần định vị".
    - *Mô hình* thêm: "ví dụ $s_i=20=M$: sát giới hạn khi bỏ qua khối đệm dò".
11. **s05-14.**
    - Viết công thức tổng quát $q=\lceil\log_{\lfloor M/b_b\rfloor-1}(b_s/M)\rceil$, rồi ghi "M = 3: cơ số 2, như $p$ của sắp–trộn".
    - Cột $n_h$ của dòng đệ quy ghi $2^6=64$.
    - Thêm dòng nhỏ dưới bảng: "gấp 100: $b_r=40\,000$, $b_s=10\,000$; $n_h=\lceil10\,000/400\rceil=25$, $b_b=\lfloor400/26\rfloor=15$".
    - *Diễn giải* thêm "M = 3: đệ quy, thua theo khối 5 lần".
12. **s05-15.** Ghi "$n_h=4$" cạnh nhãn "lô 5". Sửa dòng đầu thành: "$M=25$, $n_h=5$ (để $s_0=20$ vừa $25-5$): băm 150 + 4 040 = 4 190 ms, trống 19 khối".
13. **s05-16.** Viết lại mã giả: `KẾT-NỐI-BĂM-LAI(r, s)` gọi `PHÂN-HOẠCH-GIỮ(s)` để lấy $W_0, s_1..$, gọi `PHÂN-HOẠCH-DÒ(r, W₀)`, rồi chạy vòng `DỰNG`/`DÒ` từ i = 1.

### C. Cấu trúc (đổi trang, tổng 0)

14. **Thêm trang "Cài đặt và tính đúng: kết nối băm"** sau s05-12. **Bỏ s05-03**, gộp một dòng vào s05-04: "Ví dụ nhỏ: 7 lần tra, kể cả f7 và q6; cL không được đọc."
    - *Cài đặt:*
      - lấy bảng nhỏ làm quan hệ dựng (dựng bằng đăng ký học thì $M=20$ phải đệ quy);
      - $h'\ne h$;
      - $n_h=\lceil b_s/M\rceil$, cộng dự trù cho khóa lệch;
      - ghi mỗi phân hoạch thành vùng liền;
      - tràn và phân hoạch đệ quy, chuyển từ s05-14 sang, kèm một dòng mã giả;
      - một ghi chú hệ thống cùng kiểu với ghi chú MySQL ở s04-06: "PostgreSQL: work_mem quyết định số lô (batch); lô 0 giữ trong bộ nhớ, tức băm lai".
    - *Tính đúng:* bất biến, khởi tạo, duy trì, kết thúc theo phân rã ở s05-10.
    - *Hình:* lưới 7 × 5 như s04-02, nhưng hàng và cột xếp theo h; ba khối chéo có 1, 12, 2 cặp; chú thích "xét 15 thay cho 35 cặp".
    - *Trường hợp:* tốt nhất, trung bình, xấu nhất như ở mục lệch 4.
15. **Thêm trang "Bài tập: kết nối băm và băm lai"** cuối mạch. **Bỏ s05-08**, rút thành dòng "Bảo đảm" ở chỗ trống dưới listing trái của s05-06.
    - Bài tập 13.5, chuyển từ s05-17 sang.
    - "M = 20, $b_b=1$: lấy bảng nào làm quan hệ dựng để một lượt là đủ?"
    - "M = 25: chọn $n_h=4$ thì $s_0$ có vừa không?" Câu này để sinh viên tự tìm ra lý do của $n_h=5$.
    - "Flash, $t_S=2t_T$: 19 khối trống nên làm lô 5 hay giữ $s_0$?"

**Phương án tối thiểu (0 trang, không đổi cấu trúc)**, nếu chưa muốn đổi trang:
- đổi tiêu đề s05-14 thành "Cài đặt và so sánh: kết nối băm";
- đặt dòng Bảo đảm ở s05-11 (mục 8);
- đưa ba câu bài tập vào s05-17 và đổi tiêu đề thành "Ví dụ và bài tập: kết nối băm lai, M = 25".

Phương án này sửa được ba chỗ lệch (cài đặt, bất biến, bài tập). Nó chưa sửa được chỗ ngược vai chính và phụ.

### Ngân sách trang

| Thay đổi | Trang |
|---|---|
| Thêm trang cài đặt và tính đúng cho băm | +1 |
| Bỏ s05-03, gộp một dòng vào s05-04 | −1 |
| Thêm trang bài tập cuối mạch | +1 |
| Bỏ s05-08, rút thành dòng Bảo đảm ở s05-06 | −1 |
| Mục A, B: sửa trên trang có sẵn | 0 |
| **Tổng** | **0** (mạch vẫn 18 trang, bài vẫn 72 trang) |

---

## Chấm điểm

Hai tiêu chí "Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9 vì mục Kể lại còn chỗ không rút ra được: băm lai lợi khi nào, $n_h$, nguồn gốc số liệu. "Liên kết ví dụ–toán" dưới 9 vì ý 3 còn thiếu $2n_h$, nguồn của "gấp 100" và của bảng "chưa sắp".

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

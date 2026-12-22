# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Kết nối dùng chỉ mục, trộn, băm và băm lai", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 6,5; Liên kết ví dụ–toán 6,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Kết nối dùng chỉ mục, trộn, băm và băm lai", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Phần chung của storyboard (câu hỏi trung tâm, bảng mạch, danh sách trang) ở `storyboard-chung.md`. Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Rà soát storyboard Mạch 5, Bài 13: Kết nối dùng chỉ mục, trộn, băm và băm lai (`s05-00` … `s05-17`)

## 1. Kể lại như sinh viên

Phần này chỉ dùng mục "Mặt trang" và hình dự kiến. Ghi chú diễn giả, ghi chú bài giảng, các trường "Mục đích" và "Dữ kiện kế thừa" đều không được dùng.

### 1.1. Ý đồ của mạch

Ở mạch 4, kết nối theo khối luôn phải quét lại quan hệ trong nhiều lần. Mạch này đưa ra bốn cách để khỏi quét lại: tra chỉ mục, sắp hai quan hệ rồi đi một lượt song song, chia hai quan hệ bằng hàm băm, và giữ một phần trong bộ nhớ. Mỗi cách cần thêm một điều kiện (`s05-00`). Mạch đi từ "chỉ còn vài bản ghi ngoài mà vẫn quét 400 khối" (`s05-01`) tới bảng so bốn thuật toán ở $M=25$ (`s05-17`).

Có ba chỗ sinh viên vấp ngay:
- Trang `s05-00` hứa "bốn cách ghép **nhanh hơn** kết nối theo khối". Nhưng ở mọi ví dụ trên hai bảng mẫu, cách mới đều chậm hơn: 123 410 ms (`s05-04`), 34 654 ms (`s05-09`), 1 576 ms so với 298 ms (`s05-14`), 3 762 ms so với 250 ms (`s05-17`). Sinh viên sẽ hỏi "vậy học để làm gì?". Mặt trang không nói mỗi cách thắng trong trường hợp nào: **không rút ra được từ trang chiếu** (`s05-00`, `s05-09`, `s05-14`).
- "2 sinh viên" ở `s05-01` từ đâu ra? Mạch 4 kết nối toàn bộ 5 000 sinh viên. Mặt trang không có "sau phép chọn theo tên".
- Mặt trang không có câu nào nói vì sao chuyển từ trộn sang băm: **không rút ra được** (`s05-10`).

### 1.2. Từng thuật toán

**a) Kết nối dùng chỉ mục (`s05-01` … `s05-04`)**
- *Ý tưởng:* với mỗi bản ghi ngoài, tra chỉ mục của quan hệ trong để lấy thẳng các bản ghi khớp, thay vì quét cả quan hệ trong.
- *Các bước:* đọc từng khối của $r$. Với mỗi bản ghi trong khối, tra chỉ mục trên $s$ (tìm một giá trị, tìm một khoảng, hoặc tra băm) rồi ghép bản ghi đó với từng kết quả. Ví dụ chạy tay: 7 lần tra, 5 lần có kết quả, cL không bao giờ bị đọc.
- *Vì sao giải được vấn đề:* tra chỉ đụng vài khối (hình `s05-01`: 4 nút cộng 2 khối) thay cho 400 khối.
- *Khác kết nối theo khối:* không quét $s$, nhưng mỗi bản ghi ngoài tốn một lần tra.
- *Khi nào thắng:* chỉ suy được từ dòng "2 sinh viên … 24,6" so với 44 ms. Trang không có ngưỡng nào, cũng không so với 4 810 ms của kết nối theo khối: **không rút ra được** (`s05-04`).

**b) Kết nối trộn (`s05-05` … `s05-09`)**
- *Ý tưởng:* nếu hai quan hệ đã sắp theo $A$ thì đi song song một lượt như TRỘN và ghép từng nhóm cùng giá trị.
- *Các bước:* lấy nhóm các bản ghi liên tiếp cùng giá trị của $s$. Đẩy con trỏ của $r$ qua mọi bản ghi nhỏ hơn giá trị đó. Ghép từng bản ghi bằng giá trị đó với cả nhóm. Lặp lại tới khi một bên hết.
- *Vì sao giải được vấn đề:* con trỏ không lùi, nên mỗi quan hệ chỉ đọc một lần. Sinh viên tự suy được từ listing.
- *Khác cách trước:* không cần chỉ mục mà cần thứ tự, và chỉ dùng được với phép so bằng.
- Chỗ không kể được:
  - Vì sao nhóm $G_s$ phải vừa bộ nhớ. Trong ví dụ nhỏ, mỗi nhóm của $s$ chỉ có một bản ghi, nên sinh viên không bao giờ thấy một bản ghi của $r$ dùng lại cả nhóm nhiều bản ghi (`s05-06`, `s05-07`).
  - Trường hợp đã sắp sẵn (2 050 ms, thắng kết nối theo khối) không có trên mặt trang (`s05-09`).

**c) Kết nối băm (`s05-10` … `s05-14`)**
- *Ý tưởng:* chia cả hai quan hệ bằng cùng một hàm băm $h$. Bản ghi khớp luôn rơi vào cặp phân hoạch cùng chỉ số, nên chỉ cần ghép $r_i$ với $s_i$.
- *Các bước:* phân hoạch $s$ rồi $r$ ra đĩa. Với mỗi $i$, nạp $s_i$ và dựng bảng băm trong bộ nhớ. Sau đó đọc $r_i$, mỗi bản ghi tra bảng băm và xuất các cặp khớp.
- *Khác trộn:* không cần sắp, chỉ cần các bản ghi cùng giá trị gặp nhau.
- Chỗ không kể được:
  - Mục đích của việc phân hoạch là làm $s_i$ đủ nhỏ để vừa bộ nhớ. Ý này chỉ xuất hiện gián tiếp trong "Giả thiết" ở `s05-11`.
  - Hàm $h$ cụ thể (thứ tự chữ cái chia dư cho 3) không có trên mặt trang, nên "Việc của sinh viên: tính $h$ của a, d, m, q" không làm được (`s05-10`).
  - Vì sao bảng băm trong bộ nhớ dùng $h'\ne h$ (`s05-11`).
  - Vì sao vẫn phải so $t_s.A=t_r.A$ dù đã cùng phân hoạch: a, d, m cùng nằm trong $s_1$ (`s05-10`, `s05-12`).
  - Vì sao trên hai bảng mẫu kết nối theo khối vẫn thắng (`s05-14`).

**d) Kết nối băm lai (`s05-15` … `s05-17`)**
- *Ý tưởng:* bước phân hoạch để thừa bộ nhớ, nên giữ luôn $s_0$ trong bộ nhớ. Khi đọc $r$, bản ghi thuộc phân hoạch 0 dò ngay, không ghi ra đĩa.
- *Các bước:* phân hoạch $s$ như cũ, nhưng bản ghi có $h=0$ chèn thẳng vào $W_0$. Phân hoạch $r$ như cũ, nhưng bản ghi có $h=0$ tra $W_0$ và xuất ngay. Vòng dựng và dò chỉ chạy từ phân hoạch 1.
- *Khác kết nối băm:* đỡ một lần ghi và một lần đọc lại cho phân hoạch 0.
- Chỗ không kể được:
  - "Phân hoạch dùng 6 khối, trống 19" ứng với cấu hình nào? `s05-14` vừa cho $M=25$ dùng $n_h=4$, $b_b=5$, tức không thừa khối nào. Mặt trang `s05-15` không ghi $b_b=1$, $n_h=5$.
  - Vì sao lô $b_b=5$ lợi hơn băm lai (`s05-17`).
  - Bài tập 13.5 chỉ có "$M=45$, $s_0$ 40 khối", không có câu hỏi (`s05-17`).

### 1.3. Từng công thức

| Công thức (trang) | Sinh viên kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $b_r(t_T+t_S)+n_r c_s$ (`s05-04`) | (1) đọc $r$; (2) mỗi bản ghi ngoài một lần tra, mỗi lần $c_s$ ms | Vì sao mỗi khối của $r$ tốn một lần định vị (đầu đọc chạy sang chỉ mục giữa hai khối). Vì sao $c_s=6\cdot4{,}1$: số 6 là 4 nút cộng 2 khối bản ghi. $n_r=5\,000$ không có trên mặt trang. Hàng "2 sinh viên" có Tổng 24,6, chỉ là phần (2), lệch với công thức (mục 3). |
| Bảng chi phí trộn (`s05-09`) | Sắp, rồi ghi từng bảng, rồi một lượt trộn; phần sắp chiếm gần hết | Dạng tổng quát $b_r+b_s$ lần truyền, $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil$ lần định vị. Gốc của 7 200 (= 6 800 sắp + 400 ghi). Bảng nào là $r$. |
| $r\bowtie s=\bigcup_i(r_i\bowtie s_i)$ (`s05-10`) | Kết quả bằng hợp các kết quả từng cặp; hình không có mũi tên chéo | **Lý do:** cùng giá trị thì cùng $h$, nên cùng chỉ số. Hình chỉ cho thấy kết quả trên ví dụ. Chiều ngược lại không đúng. |
| $(n_h+1)b_b\le M$ (`s05-11`) | Gần như suy được từ PHÂN-HOẠCH: một lô vào, $n_h$ lô ra | Mặt trang không có lời diễn giải "+1 là lô vào". |
| Bảng chi phí băm (`s05-13`) | (1) đọc, (2) ghi, (3) đọc lại, nên mỗi khối 3 lần | **"+2$n_h$"**: mỗi phân hoạch có thể có một khối chưa đầy, bị ghi rồi đọc. "$2n_h$ lần định vị" ở bước dựng, dò: mỗi phân hoạch nằm liền một vùng. Gốc của $n_h=5$, $b_b=3$. Cách ra 1 576 ms. Vì sao "$M$ cỡ $\sqrt{b_s b_b}$". |
| Phân hoạch đệ quy 6 lượt (`s05-14`) | Bộ nhớ quá nhỏ thì phải chia nhiều lượt | Gốc của 6: $\lceil\log_2(100/3)\rceil$. Gốc của 6 500, 6 000. |
| $3(b_r+b_s)-2(b_{r_0}+b_{s_0})$ (`s05-16`) | (1) $r_0$, $s_0$ không ra đĩa | Vì sao hệ số là 2 (bớt một lần ghi và một lần đọc lại). Vì sao $b_{r_0}=80$, $b_{s_0}=20$ (= 400/5, 100/5). Công thức số lần định vị (908). |
| Bất biến trộn (`s05-08`) | Trước khi xét $v_k$, đầu ra đúng các cặp có $A<v_k$ | Nửa còn lại của bất biến: vị trí $u_r$. Vì sao các bản ghi bị *bỏ qua* không khớp. Vì sao khi một bên hết thì phần còn lại không còn cặp (q6). |

**Kết luận phần kể lại:** ý tưởng và cách chạy của kết nối dùng chỉ mục, kết nối trộn và kết nối băm kể lại được nhờ listing và bảng vết. Những thứ không kể lại được: ý đồ "thắng khi nào", lý do chuyển sang băm, hàm $h$, vai trò bộ nhớ của phân hoạch, và phần lớn số hạng trong các công thức chi phí. Những chỗ này phải sửa trước hết.

---

## 2. Đối chiếu trình tự NT-DSFA-14

Bốn cải tiến đi vòng ngắn: ý tưởng, mã giả, chạy tay, chi phí. Theo yêu cầu, cải tiến "lặp lại từ ý tưởng", gồm cả đánh giá (bất biến; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) và bài tập cuối mạch.

| Bước | Dùng chỉ mục | Trộn | Băm | Băm lai | Chỗ lệch |
|---|---|---|---|---|---|
| Giới hạn có số mở cụm | `s05-01` ✓ | `s05-05`: chỉ có giới hạn của kết nối theo khối, thiếu 123 410 ms của kết nối dùng chỉ mục | `s05-10`: **thiếu hẳn** (9 100 lần truyền nằm ở "Dữ kiện kế thừa", không lên mặt trang) | `s05-15`: có, nhưng thiếu cấu hình $b_b=1$, $n_h=5$ và số gốc 1 500 / 4 190 | Lệch quy ước của chính mạch: "Mỗi cụm mở bằng giới hạn có số" |
| Ứng dụng thực tế | — | — | — | — | Không cải tiến nào nhắc hệ thống thật trên mặt trang, dù ghi chú có PostgreSQL `nodeHashjoin.c` (băm lai, đợt), MySQL 8.0.18 và 8.0.20 (băm thay theo khối), Spark broadcast hash join. Với vòng ngắn thì chấp nhận được, nhưng thêm một dòng ở `s05-15` hoặc `s05-17` sẽ trả lời câu "học để làm gì". |
| Tính chất trước ý tưởng | — | Tính chất "đã sắp thì cùng giá trị nằm liền nhau" chỉ ngầm trong hình | `s05-10` ✓ (HQ 13.30), nhưng thiếu lý do và phi ví dụ | — | Trộn và băm thiếu lời phát biểu tính chất |
| Ý tưởng, mã giả, chạy tay | ✓ (`s05-01`, `-02`, `-03`) | ✓ (`s05-05`, `-06`, `-07`) | ✓ (`s05-10`, `-11`, `-12`) | Mã giả ✓; chạy tay chỉ ở ghi chú diễn giả | Chấp nhận được nếu băm lai là "thuật toán phụ". Nhưng dòng mở đầu mạch ghi "chạy tay trên hai quan hệ nhỏ…" mà mặt trang không có gì. `s05-07` thiếu nội dung "lượt 6 dòng cuối". |
| Cài đặt (điểm cần lưu ý) | — | — | — | — | Bị bỏ cả bốn. Có những lưu ý quan trọng mà sinh viên sẽ mắc: $h'\ne h$; nhóm $G_s$ không vừa bộ nhớ thì chuyển sang kết nối theo khối; mỗi phân hoạch ghi vào một vùng liền; hệ số dự phòng 20%; phải phân hoạch xong $s$ trước khi đọc $r$ (băm lai). Nên có ít nhất một dòng "Lưu ý cài đặt" cho trộn và băm. |
| Đánh giá: bất biến, tính đúng | **Thiếu** (bảng ở `storyboard-chung` mục 4 hứa "một dòng tính đúng" ở `s05-04`, mặt trang không có) | `s05-08` ✓ nhưng bất biến thiếu một nửa | **Thiếu dòng tính đúng** (mục 4 hứa ở `s05-13`) | Thiếu ("một câu ở ghi chú diễn giả") | Lệch với chính bảng "Kết quả chính" |
| Đánh giá: thời gian, bộ nhớ | ✓ thời gian; bộ nhớ không nói | ✓ thời gian, không có công thức tổng quát; bộ nhớ ở "Giả thiết" | ✓ | ✓ một phần | |
| Đánh giá: tốt nhất, xấu nhất, trung bình | Hai hàng (đệm rỗng / đệm nút trong), nhưng không gọi tên tốt/xấu | Tốt nhất (đã sắp, 2 050 ms) **thiếu**; xấu nhất (mọi bản ghi cùng giá trị nên $G_s$ không vừa) thiếu | Xấu nhất: tràn, lệch ✓ (`s05-14`); trung bình: băm đều ✓ | — | |
| Bài tập cuối mạch | — | — | — | `s05-17`: một dòng không có câu hỏi | Bài tập thiếu đề. Không có câu nào cho dùng chỉ mục, trộn, băm, dù ghi chú có ba câu tự kiểm tra rất hợp (kết nối khoảng $r.A\le s.B$; $M$ nhỏ nhất cho băm; trộn với $M=11$). |

Thứ tự trong từng cụm (ý tưởng → mã giả → chạy tay → tính đúng → chi phí → ví dụ bảng mẫu) đúng. Chỗ lệch nằm ở các bước bị **thiếu trên mặt trang**, không nằm ở thứ tự.

---

## 3. Vấn đề và đề xuất theo trang (theo mức ưu tiên)

### Ưu tiên 1: những chỗ chặn việc kể lại

1. **`s05-00`, ý đồ sai lệch.** Thay `p.strand-lead` bằng: "Bốn cách tránh quét lại quan hệ trong; mỗi cách cần thêm một điều kiện và thắng kết nối theo khối trong một trường hợp riêng." Thêm `p.strand-keys` dạng "ít bản ghi ngoài · đã sắp · bộ nhớ cỡ $\sqrt{b_s b_b}$ · bộ nhớ dư".
2. **`s05-10`, thiếu giới hạn và lý do.** Thêm hai dòng:
   - "Trộn, chưa sắp, $M=3$: 9 100 lần truyền, 8 600 cho việc sắp."
   - "So bằng chỉ cần bản ghi cùng giá trị gặp nhau, không cần thứ tự."

   Đưa $h$ lên hình hoặc mặt trang: "$h$ = thứ tự chữ cái chia dư cho 3: c, f → 0; a, d, m → 1; b, q → 2". Thêm câu vì sao: "cùng giá trị thì cùng $h$, nên cùng chỉ số". Câu này là chứng minh của HQ 13.30, chỉ một dòng. Để giữ dưới trần 30, chuyển "Kết nối băm chỉ ghép $r_i$ với $s_i$" vào nhãn hình.
3. **`s05-10` / `s05-11`, mục đích của phân hoạch.** Nói rõ trên mặt trang: "chia để mỗi $s_i$ vừa bộ nhớ". Đây là ý cốt lõi. Hiện nó chỉ là một giả thiết ở `s05-11`.
4. **`s05-09`, thiếu trường hợp thắng.** Thêm hàng "đã sắp sẵn: 500 lần truyền, 500 lần định vị, 2 050 ms" và dòng so sánh "theo khối, $M=3$: 4 810 ms". Thêm cột "Công thức" cho hàng trộn: $b_r+b_s$. Ghi "$r$ = bảng đăng ký học, $s$ = bảng sinh viên (mỗi $G_s$ một bản ghi)".
5. **`s05-14`, thiếu cột so sánh.** "Việc của sinh viên" là giải thích vì sao theo khối nhanh hơn, nhưng 298 ms không có trên mặt trang. Thêm cột "Theo khối (ms)": 298 / 250 / 4 810. Thêm "**Diễn giải:** băm đọc ghi mỗi khối 3 lần; theo khối quét $\ell=\lceil b_r/(M-2)\rceil$ lần; băm thắng khi $\ell\gg3$." Nên thêm một hàng giả định có $\ell$ lớn, cho sinh viên thấy băm thắng thật. Tác giả tính bằng gói mã; tôi không tự tính số này.
6. **`s05-15`, cấu hình mập mờ.** Ghi "$M=25$, $b_b=1$, $n_h=5$: phân hoạch dùng 1 + 5 khối, trống 19; 1 500 lần truyền, 4 190 ms". Đồng thời nói rõ đây là cấu hình khác với hàng $M=25$ của `s05-14` ($b_b=5$).
7. **`s05-17`, bài tập không có đề.** Viết thành: "**Bài tập 13.5:** $M=45$, $b_b=1$, $s_0$ 40 khối, bốn phân hoạch khác 15 khối: (a) kiểm bộ nhớ đủ; (b) số lần truyền so với băm thường; (c) số lần định vị và thời gian." Nếu vượt trần, tách thành trang "Bài tập" riêng (trần 60) và gộp bớt nơi khác. Ngoài ra, mạch không có bài tập nào cho ba cách đầu: đưa câu tự kiểm tra 3 của ghi chú ($r.A\le s.B$, B+-Tree trên $B$: dùng được cách nào?) vào cuối `s05-17` hoặc `s05-04`.

### Ưu tiên 2: công thức và liên kết ví dụ–toán

8. **`s05-04`:**
   - Thêm một dòng nối $c_s$ với hình `s05-01`: "$c_s=(h_i+2)(t_S+t_T)$: 4 nút + 2 khối bản ghi".
   - Thêm "$n_r=5\,000$" vào nhãn hàng ("5 000 sinh viên, bộ đệm rỗng").
   - Thêm "**Diễn giải:** theo khối, $M=3$: 4 810 ms; dùng chỉ mục thắng khi $n_r c_s$ nhỏ hơn một lượt quét". Ngưỡng cụ thể: $44/12{,}3\approx3{,}6$, tức khoảng 3 bản ghi ngoài khi nút trong nằm trong bộ đệm. Đây là con số trực quan nhất cho câu "khi nào thắng" (nên tính lại bằng gói mã).
   - Thêm dòng tính đúng: "Mỗi $t_r$ tra đúng một lần và tra trả đủ các $t_s$ khớp, nên đầu ra là $r\bowtie_\theta s$."
9. **`s05-13`:**
   - Chú giải: "+2$n_h$: mỗi phân hoạch tối đa một khối chưa đầy". Thêm dòng nguồn gốc tham số: "$n_h=\lceil b_s/M\rceil=5$; $b_b=\lfloor M/(n_h+1)\rfloor=3$". Thêm "$152+1\,424=1\,576$ ms".
   - Trang đang ở 39/40, nên chuyển "Một lượt phân hoạch đủ khi $M$ cỡ $\sqrt{b_s b_b}$" sang `s05-14`. Ở đó kèm dẫn giải một dòng: "$n_h\ge b_s/M$ và $(n_h+1)b_b\le M$ ⇒ $M^2\gtrsim b_s b_b$". Hiện mệnh đề này chỉ được tuyên bố, không có lý do.
   - Thêm dòng tính đúng "theo HQ 13.30" như mục 4 của `storyboard-chung` đã hứa.
10. **`s05-16`:** chú giải "(1) $r_0$, $s_0$: bớt 1 lần ghi + 1 lần đọc lại mỗi khối"; "$b_{s_0}=100/5$, $b_{r_0}=400/5$". Thêm một dòng chạy tay trên mặt trang: "Hai quan hệ nhỏ: cL ở lại $W_0$; f7 dò ngay, không khớp; cặp 1, 2 như `s05-12`." Thêm điều kiện: "PHÂN-HOẠCH-LAI($s$) xong trước khi đọc $r$" (đây là lý do tính đúng).
11. **`s05-08`:**
    - Bổ sung nửa thứ hai của bất biến: "mọi bản ghi của $r$ trước $u_r$ có $A\le v_{k-1}$".
    - Ô "duy trì" thêm: "*bỏ qua* vượt bản ghi có $v_{k-1}<A<v_k$, không khớp ai".
    - Ô "kết thúc": "$s$ hết: q6 không còn ai để khớp".
    - Thêm dòng kiểm ở hàng 4 (sản phẩm đã ghi trong storyboard): "trước dN: đầu ra (a,3,A), (b,1,G); $u_r=3$ (d8)".
12. **`s05-11`:** thêm chú thích cuối dòng trong `<pre>` ở DỰNG: `▷ h′ ≠ h: mọi bản ghi của sᵢ cùng h`. Thêm chú thích ở dòng so `tₛ.A = tᵣ.A`: `▷ cùng thùng chưa chắc cùng giá trị`.

### Ưu tiên 3: chạy tay

13. **`s05-07`:**
    - Mặt trang không ghi nội dung "lượt 6 dòng cuối". Thêm "$s$ hết; q6 không được xét; 5 bản ghi".
    - $u_r$ chỉ là số vị trí, sinh viên phải tự dò sang bản ghi. Ghi "3 (d8)" hoặc thêm một hàng đầu đánh số a3=1 … q6=7. Hàng cL cần "— (d8 > c)".
14. **`s05-06` / `s05-07`, nhóm của $s$ chỉ có một bản ghi.** Ví dụ không cho thấy vì sao $G_s$ phải nằm trong bộ nhớ. Đề xuất một câu hỏi phụ hoặc một hàng biến thể: "nếu $s$ có thêm dP: d8 và d13 mỗi bản ghi ghép với cả {dN, dP}, tức 4 bản ghi; $G_s$ phải ở bộ nhớ để dùng lại".
15. **`s05-03`:** tách cột "*tra* rồi *ghép*" thành "*tra* trả | *ghép* xuất" như ghi chú, để mỗi nhãn listing có cột riêng (số đếm tăng khoảng 5, vẫn dưới 40).
16. **`s05-12`:**
    - Lớp chạy tay cần cho thấy **$r_i$ đi qua một khối đệm dò** chứ không nằm trọn trong bộ nhớ. Không có chi tiết này, câu hỏi "phân hoạch nào phải vừa bộ nhớ" bị lớp 1 lộ đáp án mà không lộ lý do.
    - Thêm nhãn ở lớp 2: "a3 so $A$: chỉ khớp aA".
    - Thêm một dòng nối sang bảng mẫu: "$M=20$: $s_i$ 20 khối vừa; $r_i$ 80 khối không vừa, vẫn chạy".
17. **`s05-05`:** nhãn "đã ghép" cho hàng a, b; nên thêm cL tô xám "không ghép". Nói rõ $u_s$ ở mB vì đã đứng *sau* nhóm vừa lấy.

### Ưu tiên 4: mạch dẫn dắt

18. **`s05-01`:** đổi thành "Sau phép chọn theo tên còn 2 sinh viên: theo khối vẫn quét 400 khối, 44 ms."
19. **`s05-02`:** thay dòng "Nhắc lại" bằng bảng nhỏ hai hàng `θ | Lời gọi tra`:
    - "$r.A=s.A$" | "TÌM(gốc, $t_r.A$) hay TRA-BĂM-TĨNH"
    - "$s.A\le t_r.B$" | "TÌM-KHOẢNG(gốc, $-\infty$, $t_r.B$)"

    Bảng này khớp đúng "Việc của sinh viên" và báo trước rằng trộn và băm chỉ dùng được với so bằng.
20. **`s05-17`:** thêm "**Diễn giải:** định vị chiếm 3 632 trong 3 762 ms; giảm định vị (lô) lợi hơn giữ $s_0$; băm lai đáng dùng khi $M\gg\sqrt{b_s b_b}$." Thêm một dòng ứng dụng: "PostgreSQL `nodeHashjoin.c`: đợt đầu giữ trong bộ nhớ như $s_0$".

---

## 4. Hình đề xuất

| Trang | Hình | Thành phần, số liệu, chú thích |
|---|---|---|
| `s05-01` (sửa) | `tra-chi-muc-slide.svg` | Giữ hai nửa cùng tỉ lệ. Thêm đếm dưới mỗi nửa: "2 lần tra × 6 khối = 12 khối" và "400 khối". Nhãn thêm "sau phép chọn". |
| `s05-04` (mới, thay bớt chữ) | Thanh ngang, trục logarit | Bốn thanh, mỗi thanh ghi số ms ở đầu: "dùng chỉ mục, 2 SV" 24,6; "một lượt quét" 44; "theo khối, $M=3$" 4 810; "dùng chỉ mục, 5 000 SV" 123 410. Một vạch dọc đánh dấu chỗ hai cách hòa nhau, nhãn "hòa vốn khoảng 3–4 bản ghi ngoài". Màu: phần định vị `term-b`. |
| `s05-07` ▶ (thay bảng hoặc đi kèm) | `ket-noi-tron-run-0..5.svg` | Hai cột $r$ (đánh số 1–7) và $s$. Mỗi lớp ứng một hàng vết: ngoặc $G_s$ quanh nhóm vừa lấy; mũi tên $u_r$ trước và sau; bản ghi bị *bỏ qua* gạch xám, nhãn "bỏ qua" (f7 ở lớp 5); đường ghép tô đậm. Lớp cuối: q6 xám, nhãn "s hết". Hình `s05-05` trở thành lớp 4. |
| `s05-09` (mới) | Thanh chồng theo ms | Ba thanh cùng tỉ lệ: "trộn, chưa sắp, $M=3$" 34 654 ms, chia "sắp + ghi" / "trộn"; "trộn, đã sắp" 2 050; "theo khối, $M=3$" 4 810. Nhãn: "phần sắp: 8 600 / 9 100 lần truyền". |
| `s05-10` (sửa) | `phan-hoach-bam-slide.svg` | Thêm dải nhỏ phía trên: bảng $h$ (c, f → 0; a, d, m → 1; b, q → 2). Thêm ô phi ví dụ góc dưới: bG vào $s_0$ theo $h_2$, b1 vào $r_2$ theo $h$, mũi tên chéo gãy, nhãn "mất (b,1,G)". |
| `s05-12` ▶ (sửa lớp) | `phan-hoach-bam-run-1..3.svg` | Trong hộp "bộ nhớ" có hai ngăn: "$W_i$ (nằm trọn)" và "đệm dò: 1 khối", bản ghi $r_i$ chảy qua ngăn đệm từng cái. Lớp 2: trong $W_1$ chia ba thùng theo $h'$, nhãn "a3 so A: chỉ aA". |
| `s05-13` (mới, nhỏ) | "Đời một khối" | Một khối của $r$ với ba dấu thời gian: "đọc (phân hoạch)" → "ghi (tệp $r_i$)" → "đọc lại (dò)". Một khối chưa đầy tô viền đứt, nhãn "+1 mỗi phân hoạch". Trực quan cho $3(b_r+b_s)+4n_h$. |
| `s05-15` (sửa) | `bo-nho-bam-lai-slide.svg` | Thêm hàng trên cùng tỉ lệ: bộ nhớ 25 khối của kết nối băm $b_b=1$, gồm 1 "vào", 5 "ra", 19 ô xám "trống". Hàng dưới là băm lai: 20 "$s_0$" + 1 + 4. Sinh viên đếm được "19 khối trống được dùng". |
| `s05-17` (mới) | Thanh chồng truyền/định vị | Bốn thanh (ms): băm $b_b=1$: 150 + 4 040; băm lai: 130 + 3 632; băm $b_b=5$: 151,6 + 864; theo khối: 210 + 40. Màu `term-a` (truyền), `term-b` (định vị), kèm nhãn chữ. Cho thấy định vị là thứ cần cắt. |

Các trang có thêm hình phải chuyển sang trần 30 (ví dụ `s05-04`, `s05-09`, `s05-17`). Cần dời bớt chữ sang nhãn hình hoặc ghi chú diễn giả.

---

## 5. Sai lệch số và nhất quán

- **`s05-04`, hàng "2 sinh viên":** cột "Tổng (ms)" ghi 24,6. Theo công thức trên cùng trang, tổng phải cộng thêm $b_r(t_T+t_S)$ (ít nhất 4,1 ms). Số 24,6 chỉ là phần (2), so với một lượt quét 44 ms. Đổi tên cột thành "$n_r c_s$" hoặc ghi "2 lần tra: 24,6 so với quét 44".
- **`s05-04`:** "Việc của sinh viên: thay số cho ba trường hợp" nhưng bảng chỉ có hai hàng. Sản phẩm 61 910 ms không có trên mặt trang.
- **`s05-15` và `s05-14`:** cùng $M=25$ nhưng hai cấu hình khác nhau ($n_h=5$, $b_b=1$ so với $n_h=4$, $b_b=5$), mặt trang không nói.
- **`storyboard-chung` mục 4** hứa dòng tính đúng ở `s05-04` và `s05-13`, phi ví dụ $h_2$ ở `s05-10`. Mặt trang không có cả ba.
- **Dòng mở đầu mạch** ghi "chạy tay trên hai quan hệ nhỏ… một câu ở ghi chú diễn giả `s05-16`". Câu này không tới được sinh viên chỉ đọc trang.
- Các số kiểm lại khớp ghi chú: 1 520 / 356 / 1 576; 1 516 / 216 / 1 015,6; 1 300 và 13,3%; 908 và 3 762. Phân rã ms ở `s05-17` (150 + 4 040 …) cũng khớp.

---

## 6. Chấm điểm

Vì sao không có tiêu chí nào từ 9 trở lên:
- **Ý đồ của mạch:** phần kể lại có lỗ hổng ở `s05-00` (hứa "nhanh hơn" mà ví dụ toàn chậm hơn) và ở `s05-10` (không có giới hạn, không có lý do chuyển sang băm).
- **Hiểu trực quan thuật toán:** listing và vết tốt, nhưng thiếu $h$, vai trò bộ nhớ của phân hoạch, $h'$, và chạy tay băm lai trên mặt trang.
- **Liên kết ví dụ–toán:** ý 3 nhiều số hạng không kể được ($c_s$, $+2n_h$, $\sqrt{b_s b_b}$, hệ số 2, gốc $n_h$, $b_b$).
- **Cân bằng trực giác–chứng minh:** bất biến của trộn chưa đủ; dùng chỉ mục, băm, băm lai không có dòng tính đúng; $\sqrt{b_s b_b}$ chỉ được tuyên bố, không có lý do.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 6 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

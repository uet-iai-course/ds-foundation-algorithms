# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Kết nối dùng chỉ mục, trộn, băm và băm lai", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Kết nối dùng chỉ mục, trộn, băm và băm lai", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét storyboard mạch 5, Bài 13 (bản đã sửa theo nhận xét trước): Kết nối dùng chỉ mục, trộn, băm và băm lai

Mã trang viết gọn: `s05-xx` là `lec13-s05-xx`. Tôi đọc ba tệp `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md` và §5 của `ghi-chu.md`. Mục 1 chỉ dùng mục "Mặt trang" và phần mô tả hình.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Ở mạch 4, kết nối theo khối luôn quét lại quan hệ trong. Còn 2 sinh viên thì nó vẫn quét 400 khối (`s05-01`). Với $M=3$, nó quét bảng đăng ký học 100 lần (`s05-05`). Mạch này đưa ra bốn cách để khỏi quét lại: tra chỉ mục, trộn hai quan hệ đã sắp, chia hai quan hệ bằng hàm băm rồi ghép từng cặp, và giữ một phân hoạch trong bộ nhớ. Mỗi cách mở bằng một con số cho thấy giới hạn của cách trước. Mạch đi từ "2 sinh viên vẫn quét 400 khối" tới bảng so bốn cách ở `s05-17`.

Những chỗ sinh viên vấp:
- `s05-00` hứa "mỗi cách thắng kết nối theo khối trong một trường hợp: có chỉ mục, đã sắp, hay hai quan hệ lớn". Sinh viên đếm được bốn cách nhưng chỉ ba trường hợp. Băm lai thắng khi nào thì **không rút ra được từ trang chiếu** (`s05-00`, `s05-17`).
- "Có chỉ mục" là điều kiện, không phải trường hợp thắng. Ở `s05-04` có chỉ mục mà vẫn tốn 123 410 ms.
- **Số 4 810 ms của kết nối theo khối với $M=3$ không có trên mặt trang nào của mạch 5.** Vì thế sinh viên không tự biết 123 410 ms (`s05-04`), 2 050 ms và 34 654 ms (`s05-09`), 24 650 ms (`s05-14`) là thắng hay thua. Chỗ này **không rút ra được từ trang chiếu**.
- Trường hợp "hai quan hệ lớn", tức băm thắng, không có trang nào minh họa. Ở `s05-14` và `s05-17`, mọi hàng băm đều thua kết nối theo khối: **không rút ra được** (`s05-14`).
- "Còn 2 sinh viên" ở `s05-01`: mặt trang không nói đây là kết quả sau một phép chọn. Chữ "sau phép chọn" chỉ có trong phần mô tả hình, và không rõ nó có thành nhãn trên hình hay không.

### 1.2. Từng thuật toán

**a) Kết nối dùng chỉ mục (`s05-01` … `s05-04`)**
- *Ý tưởng:* với mỗi bản ghi ngoài, tra chỉ mục trên $s$ để lấy thẳng các bản ghi khớp, thay vì quét cả $s$.
- *Các bước:* đọc từng khối của $r$. Với mỗi bản ghi, *tra* bằng TÌM, TÌM-KHOẢNG hay TRA-BĂM-TĨNH, rồi *ghép* bản ghi đó với từng kết quả. Ví dụ ở `s05-03`: 7 lần tra, 5 lần có kết quả, cL không bao giờ được đọc.
- *Vì sao giải được vấn đề:* mỗi lần tra chỉ đụng vài khối, không đụng 400 khối.
- *Khác kết nối theo khối:* không quét $s$, nhưng mỗi bản ghi ngoài tốn một lần tra.
- **Hình `s05-01` mâu thuẫn với lời khẳng định.** Mỗi lần tra đi qua "4 nút" rồi tới 2 khối, tức 6 lần đọc rời rạc. Hai lần tra là 12 lần đọc rời rạc. Sinh viên đã học ở mạch 1 rằng mỗi lần đọc rời rạc tốn khoảng 4,1 ms, nên ra khoảng 49 ms, chậm hơn 44 ms của một lượt quét. Phải tới `s05-04` mới có "đệm nút trong", và cụm này cũng khó hiểu. Lý do hai lần tra thắng **không rút ra được** từ `s05-01`.
- Lý do 5 000 lần tra thua kết nối theo khối **không rút ra được** (`s05-04`), vì không có số để so.

**b) Kết nối trộn (`s05-05` … `s05-09`)**
- *Ý tưởng:* hai quan hệ đã sắp theo $A$ thì đi song song một lượt như TRỘN, ghép từng nhóm cùng giá trị.
- *Các bước:* *lấy nhóm* $G_s$ các bản ghi liên tiếp cùng giá trị của $s$. *Bỏ qua* các bản ghi của $r$ nhỏ hơn giá trị đó. *Ghép nhóm*: mỗi bản ghi của $r$ bằng giá trị đó ghép với cả $G_s$. Lặp tới khi một bên hết.
- *Vì sao giải được vấn đề:* $u_r$ và $u_s$ không lùi, nên mỗi quan hệ chỉ đọc một lần. Bảng vết `s05-07` cho thấy điều này.
- *Khác cách trước:* cần thứ tự thay cho chỉ mục, và chỉ dùng được với phép so bằng.
- Chỗ không kể được:
  - Vì sao $G_s$ phải vừa bộ nhớ. Mọi nhóm của $s$ trong ví dụ chỉ có một bản ghi (`s05-06`, `s05-07`).
  - Ở hàng mB của `s05-07`, *bỏ qua* đi từ 5 tới 6. Sinh viên phải tự dò ra 5 là f7. Mục đích của trang là "thấy *bỏ qua* vượt f7" nhưng mặt trang không ghi.
  - Vì sao bản ghi bị *bỏ qua* chắc chắn không khớp ai (`s05-08`).
  - Ở `s05-09`, bảng nào là $r$. Ở `s05-04`, $r$ là bảng sinh viên. Ở `s05-09`, số 7 200 = 6 800 + 400 cho thấy $r$ là bảng đăng ký học. Trang không nói vai trò đã đổi.

**c) Kết nối băm (`s05-10` … `s05-14`)**
- *Ý tưởng:* chia cả hai quan hệ bằng cùng một hàm $h$. Cặp khớp luôn rơi vào cặp phân hoạch cùng chỉ số, mỗi $s_i$ đủ nhỏ để vừa bộ nhớ ("vừa bộ nhớ" là nhãn trên hình).
- *Các bước:* *phân hoạch* $s$ rồi $r$ ra đĩa. Với mỗi $i$: *dựng* bảng băm $W_i$ từ $s_i$ bằng $h'\neq h$, rồi *dò*, tức đọc $r_i$ từng khối qua ngăn đệm dò, tra $W_i$, so chính $A$ và xuất.
- *Vì sao giải được vấn đề:* không cần sắp, nên khỏi tốn 8 600 lần truyền (`s05-10`).
- *Khác trộn:* không cần thứ tự, chỉ cần các bản ghi cùng giá trị gặp nhau.
- Chỗ kể được tốt: $h'\ne h$ và "cùng thùng chưa chắc cùng $A$", nhờ chú thích trong listing `s05-11`. Câu hỏi "phân hoạch nào phải vừa bộ nhớ" có hình ngăn "đệm dò" để trả lời (`s05-12`).
- Chỗ không kể được:
  - Hàm $h$ cụ thể. "Việc của sinh viên: tính $h$ của a, d, m, q" không làm được (`s05-10`).
  - Vì sao cặp khớp nằm cùng chỉ số. Lý do "cùng giá trị thì cùng $h$" không có. Phi ví dụ $h_2$ đã bị chuyển hẳn sang ghi chú diễn giả (`s05-10`).
  - Tính đúng của kết nối băm (`s05-11`, `s05-13`).
  - Khi nào băm thắng kết nối theo khối (`s05-14`). Trang chỉ có lý do băm thua khi $M=20$.
  - Vì sao $M=3$ cần đúng 6 lượt đệ quy (`s05-14`).

**d) Kết nối băm lai (`s05-15` … `s05-17`)**
- *Ý tưởng:* bước phân hoạch để thừa 19 khối, nên giữ luôn $s_0$ trong bộ nhớ, và $r_0$ dò ngay khi đọc tới.
- *Các bước:* như kết nối băm, nhưng khi phân hoạch $s$ thì bản ghi có $h=0$ vào thẳng $W_0$. Khi phân hoạch $r$ thì bản ghi có $h=0$ tra $W_0$ và xuất ngay. Vòng dựng, dò chạy từ phân hoạch 1.
- *Khác kết nối băm:* phân hoạch 0 không ra đĩa.
- Chỗ không kể được:
  - `s05-15` ghi "$M=25$, $n_h=5$", không ghi $b_b=1$. Trang ngay trước (`s05-14`) vừa cho $M=25$ chạy với $n_h=4$, $b_b=5$, không thừa khối nào. Sinh viên sẽ hỏi: 19 khối thừa đã được dùng làm lô ở `s05-14` rồi, sao giờ lại thừa?
  - Không có chạy tay trên mặt trang. Câu "cL ở lại $W_0$, f7 dò ngay" chỉ nằm trong ghi chú diễn giả (`s05-16`).
  - Số lần định vị 908 lấy từ đâu (`s05-17`).
  - Bài tập 13.5 thiếu $b_b=1$ và số phân hoạch, nên không kiểm được "bộ nhớ đủ" (`s05-17`).

### 1.3. Từng công thức

| Công thức (trang) | Sinh viên kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $b_r(t_T+t_S)+n_r c_s$ (`s05-04`) | (1) đọc $r$; (2) $n_r$ lần tra, mỗi lần $c_s=(h_i+2)(t_S+t_T)$ | Vì sao mỗi khối của $r$ tốn một lần định vị: giữa hai khối, đầu đọc chạy sang chỉ mục. "+2" là 2 lượt đăng ký mỗi sinh viên. Hệ số 3 ở hàng "đệm nút trong" là lá + 2 khối. Hàng "2 sinh viên" ghi Tổng 24,6 nhưng thiếu số hạng (1), nên lệch với công thức trên cùng trang. |
| $b_r+b_s$; $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil$ (`s05-09`) | Lần truyền, lần định vị khi đã sắp; 2 050 ms | Đã sắp thì thắng hay thua: thiếu 4 810. 7 200 gồm 6 800 sắp + 400 ghi. $r$ là bảng nào. "**Mô hình:** $b_b=1$" đặt cạnh công thức tổng quát theo $b_b$ gây rối. |
| $\bigcup_i(r_i\bowtie s_i)$ (`s05-10`) | Kết quả là hợp kết quả từng cặp; hình không có mũi tên chéo | Lý do (cùng $A$ thì cùng $h$) và hàm $h$. Hình chỉ cho thấy đúng trên ví dụ. |
| $(n_h+1)b_b\le M$ (`s05-11`) | Một lô vào, $n_h$ lô ra; suy được từ PHÂN-HOẠCH | — |
| Bảng chi phí băm (`s05-13`) | (1) đọc, (2) ghi, cộng khối chưa đầy, (3) đọc lại, nên mỗi khối 3 lần. $n_h=\lceil b_s/M\rceil$ để mỗi $s_i$ vừa $M$; $b_b=\lfloor M/(n_h+1)\rfloor$ | Vì sao bước (3) chỉ tốn $2n_h$ lần định vị: mỗi phân hoạch nằm liền một vùng. Tổng 1 576 ms không có trên trang. |
| Đệ quy 6 lượt; 6 500; 6 000 (`s05-14`) | Bộ nhớ nhỏ thì chia nhiều lượt | Gốc của 6 là $\lceil\log_2(100/3)\rceil$. Gốc của 6 500 là $2\cdot500\cdot6+500$. |
| $3(b_r+b_s)-2(b_{r_0}+b_{s_0})$ (`s05-16`) | (1) $r_0$, $s_0$ không ghi ra, không đọc lại, nên bớt 2 lần mỗi khối; $80=400/5$, $20=100/5$ | Vì sao ở đây không có $+4n_h$ (mọi khối đầy). Công thức số lần định vị (908). |
| Bất biến trộn (`s05-08`) | Trước $v_k$: đầu ra đủ các cặp có $A<v_k$; bản ghi trước $u_r$ có $A<v_k$ | Vì sao *bỏ qua* an toàn: $s$ không có giá trị nào giữa $v_{k-1}$ và $v_k$. Vì sao khi một bên hết thì không còn cặp nào (q6). |

**Kết luận phần kể lại.** So với bản trước, sinh viên kể được thêm: $h'$, "cùng thùng chưa chắc cùng $A$", ngăn đệm dò, trường hợp đã sắp (2 050 ms), ngưỡng $n_r\le3$, nguồn gốc $n_h$ và $b_b$, hệ số 2 của băm lai. Còn chặn việc kể lại:
1. Thiếu mốc 4 810 ms.
2. Không có trường hợp băm thắng.
3. Không có hàm $h$ và lý do của Hệ quả 13.30.
4. Hình `s05-01` mâu thuẫn với lời khẳng định.
5. $r$, $s$ đổi vai mà không báo.
6. Băm lai không có chạy tay, cấu hình $b_b=1$ không ghi rõ.

---

## 2. Đề xuất trước đã được thực hiện tới đâu

| # | Đề xuất trước (trang) | Trạng thái | Nhận xét |
|---|---|---|---|
| 1 | Ý đồ `s05-00` | Một phần | Câu dẫn đã nói "thắng trong một trường hợp", nhưng chỉ ba trường hợp cho bốn cách, và "có chỉ mục" là điều kiện chứ không phải trường hợp thắng. `p.strand-keys` vẫn là thuật ngữ, chưa phải điều kiện. |
| 2 | `s05-10`: giới hạn, lý do, $h$ | Một phần | Có "sắp tốn 8 600 lần truyền". Chưa có câu "so bằng không cần thứ tự", chưa có hàm $h$, chưa có "cùng giá trị thì cùng $h$". Phi ví dụ $h_2$ bị chuyển hẳn sang ghi chú diễn giả (`storyboard-chung` mục 4), tức lùi một bước. |
| 3 | Mục đích của phân hoạch | Một phần, khá | Nhãn "vừa bộ nhớ" trên $s_i$ (`s05-10`) cộng dòng $n_h=\lceil b_s/M\rceil$ (`s05-13`) đã đủ để suy ra. |
| 4 | `s05-09`: trường hợp thắng | Một phần, tốt | Có dòng "đã sắp 2 050 ms" và công thức tổng quát. Thiếu mốc 4 810 ms, thiếu tên bảng của $r$, $s$. |
| 5 | `s05-14`: cột so sánh | Tốt | Thêm hàng "theo khối, $M=20$: 2 500 / 12 / 298" và diễn giải "ít truyền, nhiều định vị" (lý do này tốt hơn đề xuất cũ). Chưa có trường hợp băm thắng. |
| 6 | `s05-15`: cấu hình | Một phần | Thêm $n_h=5$ và 4 190 ms. Thiếu $b_b=1$, thiếu 1 500 lần truyền. |
| 7 | `s05-17`: bài tập có đề | Một phần | Đã có câu hỏi (a). Thiếu dữ kiện ($b_b=1$, bốn phân hoạch khác 15 khối). Ba cách đầu vẫn không có bài tập. |
| 8 | `s05-04` | Một phần | Có $n_r=5\,000$ trong nhãn hàng, ngưỡng $n_r\le3$, và dòng tính đúng (đặt ở `s05-02`). Còn thiếu: 4 810 ms, chữ "4 nút + 2 khối", tổng hàng 2, "ba trường hợp" mà bảng chỉ hai hàng (61 910 ms không có). |
| 9 | `s05-13` | Một phần | Có "+2$n_h$: khối chưa đầy" và dòng nguồn gốc $n_h$, $b_b$. Thiếu tính đúng (bảng kết quả chính hứa có), thiếu tổng ms. Ý "$M$ cỡ $\sqrt{b_s b_b}$" bị bỏ hẳn thay vì chuyển sang `s05-14`. |
| 10 | `s05-16` | Một phần | Chú giải hệ số 2 tốt, có $400/5$ và $100/5$. Chưa có dòng chạy tay trên mặt trang. |
| 11 | `s05-08` | Một phần | Có thêm nửa thứ hai ($u_r$). Ô "duy trì" chưa nói vì sao *bỏ qua* an toàn, ô "kết thúc" chưa có lý do, chưa có dòng kiểm ở hàng 4. |
| 12 | `s05-11`: chú thích $h'$, so $A$ | Tốt | Đúng như đề xuất. |
| 13 | `s05-07` | Phần lớn | Có dòng kết, "3 (d8)", "— (d8 > c)". Còn thiếu "(bỏ f7)" ở hàng mB. |
| 14 | Nhóm $G_s$ nhiều bản ghi | Chưa làm | — |
| 15 | `s05-03`: tách cột | Đã làm | Bản ghi xuất ghi "a3A". Ở `s05-12` lại ghi "(b, 1, G)", trái quy ước `storyboard-chung` mục 3. |
| 16 | `s05-12`: đệm dò, nhãn a3 | Tốt | Chưa có cầu nối "$M=20$: $s_i$ 20 khối, $r_i$ 80 khối". |
| 17 | `s05-05`: nhãn hình | Tốt | Đủ "đã ghép", "không ghép", "sau nhóm". |
| 18 | `s05-01`: "sau phép chọn" | Chưa làm trên mặt trang | Chỉ có trong mô tả hình. |
| 19 | `s05-02`: bảng `θ \| lời gọi tra` | Chưa làm | Dòng "Đầu vào" nói "so bằng hay so khoảng", nhưng sinh viên không biết truyền gì cho TÌM-KHOẢNG. |
| 20 | `s05-17`: lý do, ứng dụng | Một phần | Có "13,3%; lô $b_b=5$ lợi hơn". Chưa có lý do (định vị chiếm 3 632 trong 3 762 ms). Không nhắc PostgreSQL. |
| Hình | 9 đề xuất hình | 2 làm, 1 một phần | `s05-05` và `s05-12` đã sửa; `s05-10` sửa nhãn nhưng chưa có $h$. Chưa làm: `s05-01`, `s05-04`, `s05-07`, `s05-09`, `s05-13`, `s05-15`, `s05-17`. |

**Đánh giá chung.** Các sửa đổi ở listing và chạy tay (`s05-03`, `s05-05`, `s05-07`, `s05-11`, `s05-12`) làm tốt, đúng ý đề xuất. Các sửa đổi về **ý đồ** (thắng khi nào) và **liên kết số** chỉ làm nửa vời. Phần trực quan hóa gần như không đổi.

---

## 3. Đối chiếu trình tự NT-DSFA-14

Bốn cải tiến là thuật toán phụ (vòng rút gọn). Ba cách đầu còn làm nhiều hơn yêu cầu (có chạy tay), đây là điểm cộng. Các chỗ lệch:

| Bước | Dùng chỉ mục | Trộn | Băm | Băm lai |
|---|---|---|---|---|
| Giới hạn có số mở cụm | ✓ `s05-01` | `s05-05` chỉ nhắc giới hạn của kết nối theo khối, bỏ qua 123 410 ms của cách vừa học | ✓ `s05-10` (mới thêm) | Có ở `s05-15`, nhưng cấu hình mập mờ: thiếu $b_b=1$ |
| Tính chất (có chứng minh) | — | "Đã sắp thì cùng giá trị liền nhau" chỉ ngầm trong hình `s05-05` | HQ 13.30 có phát biểu, **thiếu lý do một dòng** | — |
| Ý tưởng → mã giả | ✓ | ✓ | ✓ | `s05-16` không đủ thủ tục có tên: hai đầu thủ tục cùng tên PHÂN-HOẠCH-LAI($s$) và PHÂN-HOẠCH-LAI($r$) nhưng làm hai việc khác nhau, dòng cuối là câu văn chứ không phải mã giả. KẾT-NỐI-BĂM-LAI không được viết ra, dù gói có `ket_noi_bam_lai`. |
| Chạy tay ngay sau mã giả | ✓ `s05-03` | ✓ `s05-07` | ✓ `s05-12` | **Không có trên mặt trang**. Dòng mở mạch ghi "mỗi cái một vòng ngắn … chạy tay", lệch với chính nó. |
| Cài đặt | Bỏ (theo `storyboard-chung` §0.6, chấp nhận được với vòng rút gọn) | Bỏ. Listing thiếu điều kiện "còn bản ghi" trong vòng của BỎ-QUA-NHỎ-HƠN và GHÉP-NHÓM | Một phần đưa vào chú thích listing ($h'$) | Bỏ |
| Tính đúng, bất biến | Đặt ở `s05-02`, tức trước chạy tay (lệch nhẹ thứ tự, chấp nhận vì trần chữ) | `s05-08` chưa đủ lý do duy trì, kết thúc | **Thiếu**. `storyboard-chung` mục 4 hứa "một dòng tính đúng" ở `s05-13` | Chỉ ở ghi chú diễn giả |
| Thời gian, bộ nhớ | Thời gian ✓; bộ nhớ không nói | ✓; bộ nhớ ở "Giả thiết" | ✓ | Thời gian truyền ✓; định vị chỉ có số 908, không có công thức |
| Tốt nhất, xấu nhất, trung bình | Hai hàng bộ đệm, không gọi tên tốt/xấu | Tốt nhất (đã sắp) ✓; xấu nhất (một giá trị chiếm cả $s$) thiếu | Xấu nhất (tràn, lệch) ✓; trung bình (băm đều) ✓ | — |
| Cải tiến (lặp lại từ ý tưởng) | — | — | `s05-14`: $M=25$ dùng bộ nhớ dư cho lô | `s05-15` không nói 19 khối dư **có hai cách dùng** (lô lớn ở `s05-14`, giữ $s_0$). Sinh viên thấy hai trang mâu thuẫn. |
| Bài tập cuối mạch | — | — | — | Một dòng, thiếu dữ kiện |

---

## 4. Việc cần sửa, theo mức ưu tiên

### Ưu tiên 1: những chỗ chặn việc kể lại

1. **`s05-00`, ý đồ.** Đổi `p.strand-lead` thành: "Bốn cách ghép khỏi quét lại quan hệ trong; mỗi cách cần thêm một điều kiện và chỉ thắng kết nối theo khối trong một trường hợp." Đổi `p.strand-keys` thành bốn trường hợp thắng: "vài bản ghi ngoài · đã sắp sẵn · quét lại nhiều lần · bộ nhớ dư nhiều". Sinh viên mang bốn chìa khóa này qua cả mạch.

2. **Đặt mốc 4 810 ms lên mặt trang** ở hai chỗ.
   - `s05-04`: thêm hàng thứ ba "theo khối, $M=3$ | — | 4 810". Rút dòng "Trực quan." còn "Thắng khi còn vài bản ghi ngoài: $n_r\le3$" để giữ dưới trần 40. Hàng "2 sinh viên" đổi tên cột thành "$n_r c_s$ (ms)" hoặc ghi "2 lần tra: 24,6 so với quét 44".
   - `s05-09`: "**Trực quan.** Đã sắp: 2 050 < 4 810 ms của theo khối; chưa sắp: sắp chiếm 8 600 trong 9 100 lần truyền." Bỏ "**Mô hình:** $b_b=1$", đưa "$b_b=1$" vào dòng thay số.

3. **`s05-01`, sửa hình cho khớp lời khẳng định.** Mô tả hình đề xuất cho `tra-chi-muc-slide.svg`:
   - Nửa trái: hai bản ghi sinh viên, có nhãn "sau phép chọn". B+-Tree vẽ bốn tầng; ba tầng trên tô xám, nhãn "ở bộ đệm"; tầng lá viền đậm. Mỗi lần tra có mũi tên qua lá tới 2 khối. Bộ đếm dưới nửa trái: "2 × 3 = 6 lần đọc ≈ 24,6 ms".
   - Nửa phải, cùng tỉ lệ: dải 400 khối liền, bộ đếm "1 lượt quét: 44 ms".
   - Ở `s05-04`, đổi "đệm nút trong" thành "nút trong ở bộ đệm".

4. **`s05-10`, hàm $h$ và lý do.**
   - Thêm dải nhỏ trên hình: "$h$: c, f → 0 · a, d, m → 1 · b, q → 2" (nhãn ngắn, không vượt trần 30).
   - Nhãn trên mũi tên phân hoạch đổi từ "cùng h" thành "cùng A ⇒ cùng h". Đây là chứng minh một dòng của HQ 13.30.
   - Đưa phi ví dụ trở lại hình: một ô nhỏ ở góc, bG vào $s_0$ theo $h_2$, b1 vào $r_2$, mũi tên chéo gãy, nhãn "mất (b,1,G)".
   - Đổi tiêu đề sang dạng câu, cùng kiểu với `s05-01`, `s05-05`, `s05-15`: "Cùng giá trị thì cùng phân hoạch".

5. **Trường hợp băm thắng (`s05-14`).** Bỏ hàng $M=25$ (vì `s05-17` có lại hàng này) và thay bằng hàng hai quan hệ lớn của câu cuối §4: quan hệ 10 000 và 40 000 khối, $M=200$, theo khối quét $\ell=51$ lần, 2 050 000 lần truyền, khoảng 205 s. Thêm "**Diễn giải:** băm thắng khi $\ell\gg3$". Phép tính nhẩm của tôi cho kết nối băm ở cấu hình này là $n_h=50$, $b_b=3$, khoảng 150 200 lần truyền, 33 536 lần định vị, khoảng 149 s. Tác giả cần tính lại bằng gói mã trước khi dùng.

6. **Báo đổi vai $r$, $s$.** Ở `s05-09` và `s05-13`, thêm "$r$: bảng đăng ký học, 400 khối; $s$: bảng sinh viên, 100 khối" (có thể đặt trong "**Mô hình:**"). Ở `s05-04`, thêm "$r$: bảng sinh viên".

7. **Băm lai: cấu hình và chạy tay.**
   - `s05-15`: dòng đầu ghi "$M=25$, $b_b=1$, $n_h=5$: phân hoạch dùng 6 khối, trống 19; 1 500 lần truyền, 4 190 ms." Thêm một câu nối: "Hai cách dùng 19 khối: lô lớn (trang trước) hay giữ $s_0$." Câu này biến chỗ mâu thuẫn thành câu hỏi có lời đáp ở `s05-17`.
   - `s05-16`: thay "**Trực quan.**" bằng dòng chạy tay "**Trực quan.** Hai quan hệ nhỏ: cL ở lại $W_0$; f7 dò ngay, không ra đĩa."
   - Viết listing thành ba thủ tục có tên: KẾT-NỐI-BĂM-LAI($r$, $s$) gọi GIỮ-S0 rồi DÒ-R0, sau đó lặp DỰNG/DÒ với $i\leftarrow1..n_h-1$; mỗi thủ tục con 2–3 dòng "như PHÂN-HOẠCH, nhưng …". Cách khác là giữ một tên PHÂN-HOẠCH-LAI($x$, vai) và rẽ nhánh theo vai. Hiện listing có hai đầu thủ tục trùng tên, trái nguyên tắc "hàm con có tên, gọi lại".

8. **`s05-17`, bài tập đủ dữ kiện.** "**Câu hỏi (Bài tập 13.5):** $M=45$, $b_b=1$, $s_0$ 40 khối, bốn phân hoạch khác 15 khối: bộ nhớ đủ không?" Để giữ dưới trần 40, rút "Diễn giải" còn "lô $b_b=5$ lợi hơn: định vị chiếm 3 632 trong 3 762 ms" (cột Định vị đã có số).

### Ưu tiên 2: tính đúng và công thức

9. **`s05-11`, thêm tính đúng** theo cách `s05-02` đã làm: "**Tính đúng:** cặp khớp chỉ ở $(r_i,s_i)$; DÒ so chính $A$." Trang đang khoảng 29 từ, sẽ chạm trần 40, cần đo lại.
10. **`s05-08`, đủ lý do.**
    - Ô duy trì: "*bỏ qua*: $s$ không có giá trị giữa $v_{k-1}$ và $v_k$".
    - Ô kết thúc: "$s$ hết: phần còn lại của $r$ lớn hơn mọi giá trị của $s$ (q6)".
    - Rút "bảng hai cột" xuống bằng cách bỏ chữ "khởi tạo đầu ra rỗng" (hiển nhiên) nếu vượt trần.
11. **`s05-06`, nhóm nhiều bản ghi.** Thêm một dòng "**Ví dụ.** Nếu $G_s$ = {dN, dP}: d8 và d13 mỗi bản ghi dùng lại cả $G_s$." Trang đang khoảng 21 từ, còn chỗ. Dòng này cho thấy vì sao "$G_s$ vừa bộ nhớ" là giả thiết.
12. **`s05-13`.** Thêm "152 + 1 424 = 1 576 ms" vào dòng thay số (công thức hiển thị, không tính chữ). Ghi chú cho hàng (3): "mỗi phân hoạch một vùng liền".
13. **`s05-14`.** Ghi chú cho ô đệ quy: "$\lceil\log_2(100/3)\rceil=6$ lượt". Sửa "Sản phẩm" ("6 lần quét so với 3 lần đọc ghi") cho khớp diễn giải mới trên mặt trang.
14. **`s05-02`.** Đổi "Nhắc lại" thành bảng hai hàng `θ | tra`: "$r.A=s.A$ | TÌM($t_r.A$) hay TRA-BĂM-TĨNH"; "$s.A\le t_r.B$ | TÌM-KHOẢNG($-\infty$, $t_r.B$)". Bảng khớp đúng việc của sinh viên trên trang và báo trước rằng trộn, băm chỉ dùng được với phép so bằng.

### Ưu tiên 3: chạy tay và nhất quán

15. **`s05-07`.** Ô "*bỏ qua* tới" ở hàng mB ghi "6 (bỏ f7)".
16. **`s05-12`.** Ngăn "đệm dò" đang hiện sẵn ở lớp 0, tức lộ đáp án trước khi đặt câu hỏi. Đưa ngăn này sang lớp 1 (fragment chỉ thêm, vẫn đúng quy ước). Thêm cầu nối "$M=20$: $s_i$ 20 khối vừa; $r_i$ 80 khối chảy qua đệm".
17. **Ký hiệu bản ghi ghép.** Thống nhất "(a, 3, A)" ở `s05-03` và `s05-07`, như `storyboard-chung` mục 3 quy định.
18. **`s05-05`.** Nhắc thêm giới hạn của cách vừa học: "Dùng chỉ mục, 5 000 sinh viên: 123 410 ms."
19. **Listing `s05-06`.** Thêm điều kiện "$r$ còn bản ghi" vào hai vòng `trong khi` của BỎ-QUA-NHỎ-HƠN và GHÉP-NHÓM, để khớp mã `ket_noi_tron`.

### Hình đề xuất

| Trang | Hình | Thành phần, số liệu, chú thích |
|---|---|---|
| `s05-01` (sửa) | `tra-chi-muc-slide.svg` | Như mục 3 ở trên: ba tầng trong tô xám, nhãn "ở bộ đệm"; bộ đếm "6 lần đọc ≈ 24,6 ms" so với "400 khối: 44 ms". |
| `s05-04` (mới) | Thanh ngang, trục logarit | Bốn thanh: "chỉ mục, 2 SV" 24,6; "một lượt quét" 44; "theo khối, $M=3$" 4 810; "chỉ mục, 5 000 SV" 123 410. Phần định vị tô `term-b` kèm nhãn chữ. Vạch "hòa vốn: $n_r\approx3$". Chuyển bảng hai hàng sang ghi chú diễn giả để trang về trần 30. |
| `s05-15` (sửa) | `bo-nho-bam-lai-slide.svg` thành ba dải cùng tỉ lệ 25 ô | (1) Băm, $b_b=1$: 1 "vào", 5 "ra", 19 ô xám "trống". (2) Băm, $b_b=5$: 1 lô vào, 4 lô ra, mỗi lô 5 ô, nhãn "dư → lô". (3) Băm lai: 20 "$s_0$", 1 "vào", 4 "ra", nhãn "dư → $s_0$". Sinh viên thấy ngay hai cách dùng 19 khối mà `s05-17` sẽ so. |
| `s05-17` (mới) | Thanh chồng truyền/định vị | Bốn thanh (ms): băm $b_b=1$: 150 + 4 040; băm lai: 130 + 3 632; băm $b_b=5$: 151,6 + 864; theo khối: 210 + 40. Nhãn "định vị là phần cần cắt". |
| `s05-07` ▶ (nên có) | `ket-noi-tron-run-0..5.svg` | Hai cột $r$ (đánh số 1–7) và $s$. Mỗi lớp ứng một hàng vết: ngoặc $G_s$, mũi tên $u_r$ trước và sau, bản ghi bị bỏ qua gạch xám (f7 ở lớp 5), lớp cuối "s hết, q6 không xét". Hình `s05-05` thành lớp 4. |

Các trang thêm hình phải về trần 30 (`s05-04`, `s05-17`). Chữ thừa chuyển sang nhãn hình hoặc ghi chú diễn giả. Mọi số mới cần tính lại bằng gói mã.

---

## 5. Chấm điểm

- **Ý đồ của mạch:** tăng nhờ câu dẫn mới và giới hạn ở `s05-10`. Chưa đạt 9 vì thiếu mốc 4 810 ms, thiếu trường hợp băm thắng, và băm lai không có trường hợp thắng.
- **Hiểu trực quan thuật toán:** listing và chạy tay của ba cách đầu tốt hơn rõ. Chưa đạt 9 vì thiếu $h$, hình `s05-01` mâu thuẫn, và băm lai không có chạy tay.
- **Liên kết ví dụ–toán:** ý 3 còn nhiều chỗ không kể được (số hạng $b_r$ ở `s05-04`, $2n_h$ lần định vị, 908, 6 lượt, đổi vai $r$, $s$).
- **Cân bằng trực giác–chứng minh:** thêm tính đúng ở `s05-02` nhưng kết nối băm vẫn không có, và HQ 13.30 không có lý do.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |

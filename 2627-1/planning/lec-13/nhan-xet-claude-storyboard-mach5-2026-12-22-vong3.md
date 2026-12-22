# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Kết nối dùng chỉ mục, trộn, băm và băm lai", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét storyboard mạch 5, Bài 13, vòng sau chỉnh sửa: Kết nối dùng chỉ mục, trộn, băm và băm lai

Mã trang viết gọn: `s05-xx` là `lec13-s05-xx`. Tôi đã đọc `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md` và §5–§6 của `ghi-chu.md`. Mục 1 chỉ dùng mục "Mặt trang" và phần mô tả hình. Tôi không dùng đoạn mở mạch hay các trường "Mục đích", "Sản phẩm" cho mục 1.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Mạch trước dạy kết nối theo khối. Cách này luôn quét lại cả quan hệ trong: còn 2 sinh viên vẫn quét 400 khối, mất 44 ms (`s05-01`), và với $M=3$ bảng đăng ký học bị quét 100 lần (`s05-05`). Mạch này đưa ra bốn cách ghép khỏi phải quét lại. Mỗi cách cần thêm một thứ: chỉ mục, thứ tự, hàm băm hoặc bộ nhớ dư. Mạch bắt đầu từ chuyện "2 sinh viên vẫn quét 400 khối" và kết thúc ở bảng so bốn cách với $M=25$ (`s05-17`). Giữa đường có một trường hợp kết nối băm thắng rõ: dữ liệu gấp 100 lần, băm nhanh hơn 2,5 lần (`s05-14`).

Chỗ sinh viên vấp:
- `s05-00` hứa "mỗi cách thắng … trong một trường hợp: có chỉ mục, đã sắp, hay hai quan hệ lớn". Bốn cách mà chỉ có ba trường hợp. Kết nối băm lai thắng khi nào thì **không rút ra được từ trang chiếu** (`s05-00`, `s05-17`). Trên `s05-17` nó thua cả kết nối theo khối lẫn kết nối băm $b_b=5$.
- **Mốc 4 810 ms (kết nối theo khối, $M=3$) vẫn không có trên mặt trang nào của mạch 5.** Vì vậy sinh viên không biết 123 410 ms (`s05-04`), 2 050 và 34 654 ms (`s05-09`), 24 650 ms (`s05-14`, hàng $M=3$) là thắng hay thua. Chỗ này **không rút ra được từ trang chiếu**.

### 1.2. Từng thuật toán

**a) Kết nối dùng chỉ mục (`s05-01` … `s05-04`)**
- *Ý tưởng:* mỗi bản ghi ngoài tra chỉ mục trên $s$ để lấy thẳng các bản ghi khớp, khỏi quét cả $s$.
- *Các bước:* đọc từng khối của $r$. Với mỗi bản ghi, *tra*: so bằng thì dùng TÌM, so khoảng thì dùng TÌM-KHOẢNG, chỉ mục băm thì dùng TRA-BĂM-TĨNH. Sau đó *ghép* bản ghi đó với từng kết quả. Ở `s05-03` có 7 lần tra, 5 lần có kết quả, và cL không bao giờ được đọc.
- *Vì sao giải được vấn đề:* hình `s05-01` nay kể được điều này. Ba tầng trên của cây nằm sẵn ở bộ đệm, nên mỗi lần tra chỉ đọc 1 lá và 2 khối dữ liệu. Hai lần tra là 6 lần đọc, 24,6 ms, ít hơn 44 ms của một lượt quét.
- *Khác kết nối theo khối:* không quét $s$, nhưng mỗi bản ghi ngoài tốn một lần tra. Nhiều bản ghi ngoài thì đắt: 123 410 ms.
- **Không rút ra được từ trang chiếu:**
  - `s05-04`: 123 410 ms thua kết nối theo khối bao xa, vì không có số để so.
  - `s05-04`: dòng "thắng quét khi $n_r\le3$" chỉ đúng với hàng "đệm nút trong" ($c_s=12{,}3$). Sinh viên lấy hàng "đệm rỗng" ($c_s=24{,}6$) sẽ ra $n_r\le1$, vì $2\cdot24{,}6=49{,}2>44$. Trang không nói ngưỡng ứng với hàng nào.
  - `s05-01` và `s05-04`: số 24,6 mang hai nghĩa. Ở `s05-01` nó là *hai* lần tra khi nút trong đã ở bộ đệm. Ở `s05-04` nó là $c_s$ của *một* lần tra khi bộ đệm rỗng. Sinh viên dễ hiểu nhầm hai cấu hình là một.
  - `s05-02`: với $s.A\le t_r.B$, sinh viên chọn được TÌM-KHOẢNG nhưng không biết hai cận cần truyền vào.

**b) Kết nối trộn (`s05-05` … `s05-09`)**
- *Ý tưởng:* hai quan hệ đã sắp theo $A$ thì đi song song một lượt như TRỘN, ghép từng nhóm cùng giá trị.
- *Các bước:* *lấy nhóm* $G_s$ gồm các bản ghi liên tiếp cùng giá trị của $s$. *Bỏ qua* các bản ghi của $r$ nhỏ hơn giá trị đó. *Ghép nhóm*: mỗi bản ghi của $r$ bằng giá trị đó ghép với cả $G_s$. Lặp lại tới khi một bên hết.
- *Vì sao giải được vấn đề:* $u_r$ và $u_s$ chỉ tiến, nên mỗi quan hệ chỉ đọc một lần.
- *Khác cách trước:* cần thứ tự thay cho chỉ mục, và chỉ dùng được với phép so bằng.
- **Không rút ra được từ trang chiếu:**
  - `s05-07`: vị trí 4, 5, 6, 7 của $r$ là bản ghi nào. Mặt trang chỉ ghi "3 (d8)". Vì vậy ở hàng mB, "5 → 6" không cho thấy *bỏ qua* vừa vượt f7.
  - `s05-06`: vì sao $G_s$ phải vừa bộ nhớ. Mọi nhóm trong ví dụ chỉ có một bản ghi.
  - `s05-08`: vì sao các bản ghi bị *bỏ qua* chắc chắn không khớp với ai. Bảng cũng không cho thấy giả thiết "$r$ đã sắp" được dùng ở đâu, trong khi việc của sinh viên trên trang này là chỉ ra đúng chỗ đó.
  - `s05-09`: $r$ là bảng nào, 7 200 gồm những phần nào, và 2 050 ms là thắng hay thua.

**c) Kết nối băm (`s05-10` … `s05-14`)**
- *Ý tưởng:* chia cả hai quan hệ bằng cùng một hàm $h$, rồi ghép từng cặp phân hoạch cùng chỉ số trong bộ nhớ, khỏi phải sắp.
- *Các bước:* *phân hoạch* $s$ rồi $r$ ra đĩa. Với mỗi $i$: *dựng* bảng băm $W_i$ từ $s_i$ bằng $h'\ne h$. Sau đó *dò*: đọc $r_i$ từng khối qua ngăn "đệm dò", tra $W_i$, so chính $A$ rồi xuất.
- *Vì sao giải được vấn đề:* khỏi tốn 8 600 lần truyền cho việc sắp (`s05-10`). Mỗi khối chỉ đọc, ghi rồi đọc lại (`s05-13`). Khi dữ liệu gấp 100 lần, băm nhanh hơn 2,5 lần (`s05-14`).
- *Khác trộn:* không cần thứ tự.
- *Kể tốt:* $h'\ne h$ và "cùng thùng chưa chắc cùng $A$" (`s05-11`); dòng tính đúng "cặp khớp có cùng $h$, nên cùng $i$" (`s05-11`); ngăn "đệm dò" (`s05-12`).
- **Không rút ra được từ trang chiếu:**
  - `s05-10`: "chữ cái mod 3" tính từ a = 1 hay a = 0? Sinh viên chỉ suy ngược được từ ô "c, f" ở $h=0$.
  - `s05-10`: câu ý tưởng "so bằng chỉ cần cùng giá trị gặp nhau, không cần thứ tự". Trang đi thẳng từ giới hạn sang định nghĩa.
  - `s05-14`: vì sao băm thắng khi dữ liệu gấp 100 lần. Bảng không có số lần quét $\ell$ của kết nối theo khối.
  - `s05-14`: số lượt đệ quy và gốc của 6 500, 6 000.
  - `s05-14`: ở $M=3$, băm 24 650 ms thắng hay thua kết nối theo khối.

**d) Kết nối băm lai (`s05-15` … `s05-17`)**
- *Ý tưởng:* với $b_b=1$, bước phân hoạch chỉ dùng 6 khối và để trống 19. Ta giữ luôn $s_0$ (20 khối) trong bộ nhớ, và $r_0$ dò ngay khi đọc tới.
- *Các bước:* PHÂN-HOẠCH-GIỮ-S₀ chạy như phân hoạch, nhưng bản ghi có $h=0$ được chèn vào $W_0$. PHÂN-HOẠCH-DÒ-R₀ chạy như phân hoạch, nhưng bản ghi có $h=0$ tra $W_0$ và xuất ngay. Vòng dựng, dò chạy từ $i=1$.
- *Vì sao:* phân hoạch 0 không ghi ra đĩa rồi đọc lại, nên bớt $2(80+20)=200$ lần truyền.
- *Khác kết nối băm:* phân hoạch 0 không ra đĩa. Hình `s05-15` cho thấy ba cách chia 25 khối.
- **Không rút ra được từ trang chiếu:**
  - `s05-15`: vì sao $n_h=5$, khi `s05-13` dạy $n_h=\lceil b_s/M\rceil=\lceil100/25\rceil=4$.
  - `s05-15`: dải "lô 5" trên hình không có câu nào trên mặt trang.
  - `s05-16`: không có chạy tay.
  - `s05-16`: listing không cho biết $s_1,\ldots$ và $W_i$ lấy từ đâu.
  - `s05-17`: 908 lần định vị lấy từ đâu.
  - `s05-17`: **đề bài thiếu $b_b=1$.** Sinh viên lấy $b_b=5$ ở hàng ngay trên sẽ tính $40+5+4\cdot5=65>45$ và kết luận sai là "không đủ".

### 1.3. Từng công thức

| Công thức (trang) | Sinh viên kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $b_r(t_T+t_S)+n_r c_s$, $c_s=(h_i+2)(t_S+t_T)$ (`s05-04`) | (1) đọc $r$; (2) $n_r$ lần tra. $h_i=4$ là chiều cao cây, "+2" là 2 khối dữ liệu, cả hai đều có trên hình `s05-01` (mới). Hàng "2 sinh viên ở bộ nhớ" cho thấy vì sao không có (1). | Vì sao mỗi khối của $r$ tốn một lần định vị. Ngưỡng $n_r\le3$ ứng với hàng nào. So với kết nối theo khối ra sao. |
| $b_r+b_s$; $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil$ (`s05-09`) | Số lần truyền và lần định vị khi đã sắp; 2 050 ms. | Thắng hay thua: thiếu 4 810. 7 200 = 6 800 + 400 (sắp + ghi). $r$ là bảng nào. Dòng "Mô hình: $b_b=1$" đứng cạnh công thức tổng quát theo $b_b$. |
| $\bigcup_i(r_i\bowtie s_i)$ (`s05-10`) | Kết quả là hợp kết quả từng cặp; hình không có mũi tên chéo; $h$ cho từng chữ cái. | Lý do "cùng $A$ thì cùng $h$" chỉ có ở `s05-11`, dạng "cùng $h$ nên cùng $i$", thiếu nửa đầu. Không có phi ví dụ. |
| $(n_h+1)b_b\le M$ (`s05-11`, `s05-13`) | Một lô vào và $n_h$ lô ra. | Từ đây sang "$M$ cỡ $\sqrt{b_s b_b}$" cần $n_h\approx b_s/M$, mà dòng này lại đứng *sau* (`s05-13`). |
| Bảng chi phí băm (`s05-13`) | (1) đọc, (2) ghi cộng khối chưa đầy, (3) đọc lại; 1 520 và 356 lần. | Vì sao bước (3) chỉ có $2n_h$ lần định vị. Tổng 1 576 ms chỉ hiện ở `s05-14`. |
| Đệ quy: 6 500, 6 000 (`s05-14`) | Bộ nhớ nhỏ thì chia nhiều lượt. | 6 lượt $=\lceil\log_2(100/3)\rceil$; $6\,500=2\cdot500\cdot6+500$. |
| $3(b_r+b_s)-2(b_{r_0}+b_{s_0})$; $M-n_h b_b$ (`s05-16`) | Bớt 2 lần mỗi khối của phân hoạch 0; $80=400/5$, $20=100/5$; $25-5=20$ khớp với hình. | Vì sao không còn $+4n_h$. Công thức của 908 lần định vị. |
| Bất biến trộn (`s05-08`) | Đầu ra đủ các cặp khớp có $A<v_k$. | Vì sao *bỏ qua* an toàn: $s$ không có giá trị nằm giữa $v_{k-1}$ và $v_k$. Chỗ dùng "$r$ đã sắp". Vì sao khi kết thúc không sót cặp nào. |

**Kết luận phần kể lại.** So với vòng trước, sinh viên kể thêm được bốn điều:
- vì sao 2 lần tra thắng một lượt quét (hình `s05-01`);
- hàm $h$ cụ thể (`s05-10`);
- trường hợp băm thắng (`s05-14`);
- ba cách dùng 25 khối (`s05-15`).

Các chỗ còn chặn việc kể lại:
1. Thiếu mốc 4 810 ms ở `s05-04`, `s05-09` và hàng $M=3$ của `s05-14`.
2. Bất biến trộn chưa có lý do (`s05-08`).
3. Vị trí trong $r$ ở `s05-07`.
4. $r$, $s$ đổi vai mà không báo (`s05-09`).
5. $n_h=5$ ở `s05-15`.
6. Đề bài tập thiếu $b_b=1$ (`s05-17`).
7. Băm lai không có trường hợp thắng.

---

## 2. Đề xuất trước đã được thực hiện tới đâu

| # | Đề xuất trước (trang) | Trạng thái | Nhận xét |
|---|---|---|---|
| 1 | Ý đồ `s05-00` | **Chưa làm** | `p.strand-lead` và `p.strand-keys` giữ nguyên chữ cũ: ba trường hợp cho bốn cách, "có chỉ mục" vẫn là điều kiện chứ không phải trường hợp thắng. |
| 2 | Mốc 4 810 ms ở `s05-04`, `s05-09` | **Chưa làm** | 4 810 chỉ nằm trong "Dữ kiện kế thừa" và "Việc của sinh viên" (`s05-09`: "so với 4 810 ms"), nên việc này không làm được. |
| 3 | Hình `s05-01` khớp lời khẳng định | **Đã làm, tốt** | Ba tầng xám "ở bộ đệm", 1 lá + 2 khối, "6 lần đọc", "24,6 ms", cùng tỉ lệ với dải 400 khối. Còn thiếu: "sau phép chọn" (mục 5 của `storyboard-chung` có, mô tả ở mạch đã bỏ), nhãn "2 × 3", và `s05-04` vẫn ghi "đệm nút trong". |
| 4 | `s05-10`: hàm $h$, lý do, phi ví dụ, tiêu đề dạng câu | Một phần | Có nhãn "h: chữ cái mod 3" và chữ cái trong ô. Chưa có "cùng A ⇒ cùng h", phi ví dụ và tiêu đề dạng câu. Nhãn "vừa bộ nhớ" bị bỏ để khỏi lộ lời giải `s05-12`, nhưng `s05-11` vẫn ghi "**Giả thiết:** … $s_i$ cùng bảng băm vừa bộ nhớ", tức lời giải vẫn lộ ngay trang trước câu hỏi. |
| 5 | `s05-14`: trường hợp băm thắng | **Đã làm, tốt** | Lấy VD 13.18 với $M=400$ (42 082 so với 105 208 ms), bỏ hàng $M=25$. Diễn giải "gấp 100: băm nhanh 2,5 lần". Chưa có lý do ($\ell$ so với 3). |
| 6 | Báo đổi vai $r$, $s$ | Chưa làm | Chỉ `s05-04` ngầm cho biết qua nhãn hàng "5 000 sinh viên". `s05-09`, `s05-13` không nói gì. |
| 7 | Băm lai: cấu hình, chạy tay, listing | Phần lớn | `s05-15` đã có $b_b=1$; hình ba dải cùng tỉ lệ đúng ý đề xuất. Listing `s05-16` tách thành ba thủ tục có tên (tốt), còn lỗi nhỏ (mục 4, ý 9). Chạy tay vẫn chỉ ở ghi chú diễn giả, nhưng đoạn mở mạch nay ghi rõ "không chạy tay", nên hết tự mâu thuẫn. Câu nối "hai cách dùng 19 khối" chưa có. |
| 8 | `s05-17`: bài tập đủ dữ kiện | Một phần | Đã thêm "bốn phân hoạch khác 15 khối". Vẫn thiếu $b_b=1$, và đây là thiếu sót gây đáp án sai. Diễn giải chưa có lý do (định vị chiếm 3 632 trong 3 762 ms). |
| 9 | `s05-11`: tính đúng | **Đã làm** | "cặp khớp có cùng $h$, nên cùng $i$". Nên thêm nửa "cùng $A$". |
| 10 | `s05-08`: đủ lý do | **Chưa đạt** | Ô duy trì "*bỏ qua* bỏ $A<v_k$" chỉ kể lại thao tác, chưa nêu lý do. Ô kết thúc "giá trị còn lại không khớp" cũng chưa có lý do. Mục 4 của `storyboard-chung` lại ghi "ô duy trì và kết thúc có lý do (v4)", tức lệch với mặt trang. |
| 11 | `s05-06`: nhóm nhiều bản ghi | Chưa làm | Trang đang khoảng 21 từ, còn chỗ. |
| 12 | `s05-13`: ms, vùng liền | Một phần | Đã khôi phục "$M$ cỡ $\sqrt{b_s b_b}$". Chưa có "152 + 1 424 = 1 576 ms" và "mỗi phân hoạch một vùng liền". |
| 13 | `s05-14`: gốc của 6 lượt | Chưa làm | |
| 14 | `s05-02`: bảng `θ \| tra` | Chưa làm | Dòng "Nhắc lại" vẫn chỉ lặp tên ba thủ tục đã có trong listing. |
| 15 | `s05-07`: "6 (bỏ f7)" | Chưa làm | |
| 16 | `s05-12`: đệm dò sang lớp 1, cầu nối 20/80 khối | Chưa làm | |
| 17 | Thống nhất ký hiệu bản ghi ghép | Chưa làm | `s05-03` và `s05-07` ghi "a3A", còn `s05-12` ghi "(b, 1, G)". |
| 18 | `s05-05`: nhắc 123 410 ms | Chưa làm | |
| 19 | Listing `s05-06`: điều kiện "$r$ còn bản ghi" | Chưa làm | |
| Hình | 5 hình đề xuất | 2/5 | Đã làm `s05-01` và `s05-15` (thiếu tên dải "băm $b_b=1$ / băm $b_b=5$ / băm lai"). Chưa làm `s05-04`, `s05-07`, `s05-17`. |

**Đánh giá chung.** Vòng này sửa tốt các chỗ về hình và listing của cụm băm, băm lai (`s05-01`, `s05-11`, `s05-14`, `s05-15`, `s05-16`). Phần **mốc so sánh** (4 810 ms), **lý do trong chứng minh** (`s05-08`, HQ 13.30) và **chi tiết của chạy tay** (`s05-07`, `s05-12`) gần như không đổi. Khoảng 5 đề xuất làm tốt, 6 làm một phần, 9 chưa làm.

Ngoài ra có bốn chỗ `storyboard-chung` không còn khớp với mạch:
- mục 4: s05-08 "có lý do", `s05-04` "đệm nút trong";
- mục 4: listing `s05-16` "PHÂN-HOẠCH-LAI (7)";
- mục 0.9: 13.5 "đủ dữ kiện";
- mục 5: "sau phép chọn".

---

## 3. Đối chiếu trình tự NT-DSFA-14

Bốn cách ở đây là cải tiến, nên chỉ cần đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ba cách đầu còn có cả chạy tay, đây là điểm cộng. Các chỗ lệch:

| Bước | Dùng chỉ mục | Trộn | Băm | Băm lai |
|---|---|---|---|---|
| Giới hạn có số mở cụm | ✓ `s05-01` | `s05-05` chỉ nêu giới hạn của kết nối theo khối, bỏ qua giới hạn của cách vừa học (123 410 ms). Chuỗi "cải tiến lặp lại" bị đứt ở đây. | ✓ `s05-10` | ✓ `s05-15`, nhưng $n_h=5$ không có lý do |
| Tính chất (có chứng minh) | — | "Đã sắp thì cùng giá trị liền nhau" chỉ ngầm có trong hình `s05-05` | HQ 13.30: phát biểu ở `s05-10`, nửa lý do ở `s05-11`; không có phi ví dụ | — |
| Ý tưởng | ✓ | ✓ | **Thiếu câu ý tưởng**: tiêu đề "Phân hoạch băm" là thuật ngữ, không phải câu ý tưởng như ba cụm kia | ✓ |
| Mã giả có hàm con tên riêng | ✓ | ✓, thiếu điều kiện cuối $r$ | ✓ | ✓ ba thủ tục. Tên lệch với ghi chú và gói (PHÂN-HOẠCH-LAI, `phan_hoach_lai`). $W_i$, $s_1..$ không được gán. Số dòng ghi 7, thực tế 9. |
| Chạy tay ngay sau mã giả, hiện dần | ✓ `s05-03` (bảng) | ✓ `s05-07`, nhưng chỉ có bảng số, không có hình con trỏ | ✓ `s05-12` (hình nhiều lớp) | Không có (được phép ở vòng rút gọn; một dòng trên mặt trang vẫn rẻ) |
| Cài đặt | Bỏ (theo §0.6) | Bỏ; điều kiện cuối $r$ nên vào listing | Một phần, qua chú thích $h'$ | Bỏ |
| Bất biến, tính đúng | `s05-02`, đặt trước chạy tay (chấp nhận được) | `s05-08` thiếu lý do | ✓ `s05-11` | Chỉ ở ghi chú diễn giả |
| Thời gian, bộ nhớ | Thời gian ✓; bộ nhớ không nói | ✓; bộ nhớ ở dòng Giả thiết | ✓ | Số lần truyền ✓; số lần định vị chỉ có con số 908 |
| Tốt nhất, xấu nhất, trung bình | Hai hàng bộ đệm, không gọi tên tốt hay xấu; ngưỡng không gắn với hàng | Tốt nhất (đã sắp) ✓; xấu nhất (một giá trị chiếm cả $s$) thiếu | Trung bình (băm đều) ✓, xấu nhất (tràn) ✓ | — |
| Ví dụ trên hai bảng mẫu, so sánh | Thiếu mốc so sánh | Thiếu mốc so sánh | ✓ (thiếu mốc ở $M=3$) | ✓ |
| Bài tập cuối mạch | — | — | — | Một dòng, thiếu $b_b=1$ |

---

## 4. Việc cần sửa, theo mức ưu tiên

Số đếm đã tính theo quy ước mục 2 của `storyboard-chung`. Người viết deck cần đo lại.

### Ưu tiên 1: những chỗ chặn việc kể lại

1. **`s05-00`, ý đồ.**
   - `p.strand-lead`: "Bốn cách ghép khỏi quét lại quan hệ trong; mỗi cách cần thêm một điều kiện."
   - `p.strand-keys` ghi bốn trường hợp thắng: "vài bản ghi ngoài · đã sắp sẵn · quét lại nhiều lần · bộ nhớ dư nhiều".
   - Từ khóa cuối gắn với `s05-17`. Diễn giải ở `s05-17` phải trả lời được: "trên bảng mẫu, bộ nhớ dư chưa đủ nhiều".

2. **Đặt mốc 4 810 ms lên mặt trang ở ba chỗ.**
   - `s05-04`: thêm hàng "theo khối, $M=3$ | — | 4 810". Đổi "Trực quan." thành "**Trực quan.** Thắng quét khi $n_r\le3$ và nút trong ở bộ đệm." Ô Tổng của hàng 2 ghi "$0+2\cdot12{,}3=24{,}6$" để số hạng (1) bằng 0 hiện ra. Để giữ dưới trần 40, rút nhãn hàng 1 còn "5 000 SV, đệm rỗng".
   - `s05-09`: "**Trực quan.** Đã sắp: 2 050 < 4 810 ms của theo khối; chưa sắp: sắp, ghi chiếm 8 600 trong 9 100 lần truyền." Bỏ "**Mô hình:** $b_b=1$", đưa $b_b=1$ vào dòng thay số.
   - `s05-14`: thêm hàng "theo khối, 3 | — | — | 40 100 | 200 | 4 810" ngay dưới hàng đệ quy. Sinh viên sẽ thấy băm ở $M=3$ thua 5 lần.

3. **`s05-17`, đề bài đủ dữ kiện.** "**Câu hỏi (Bài tập 13.5):** $M=45$, $b_b=1$; $s_0$ 40 khối, bốn phân hoạch khác 15 khối: bộ nhớ đủ không?" Để bù chữ, đổi Diễn giải thành "**Diễn giải:** định vị chiếm 3 632 trong 3 762 ms; lô $b_b=5$ cắt định vị." Diễn giải mới trả lời luôn "Việc của sinh viên" của trang.

4. **`s05-08`, bất biến có lý do.** Giữ dưới trần 40 bằng cách bỏ hàng "khởi tạo | đầu ra rỗng" (hiển nhiên) và viết lại:
   - duy trì: "*bỏ qua*: $s$ không có giá trị giữa $v_{k-1}$, $v_k$ ($s$ đã sắp); *ghép nhóm*: các $A=v_k$ liền nhau ($r$ đã sắp)";
   - kết thúc: "$s$ hết: phần còn lại của $r$ không gặp giá trị nào của $s$ (q6)".

   Sau khi sửa, sinh viên làm được đúng việc của trang: chỉ ra vế dùng "$r$ đã sắp" và vế dùng "$s$ đã sắp". Sửa luôn mục 4 của `storyboard-chung` cho khớp.

5. **`s05-07`, nhìn thấy bản ghi thay vì chỉ số.** Bỏ cột "$u_r$" (trùng với cột "$u_r$ sau" của hàng trên). Ở hai cột còn lại, ghi tên bản ghi thay cho số, ví dụ hàng mB: "*bỏ qua* tới: m5 (bỏ f7) | $u_r$ sau: q6". Như vậy "thấy *bỏ qua* vượt f7" hiện thẳng trên mặt trang. Trang đang khoảng 28 từ; ước sau khi sửa khoảng 38.

6. **Báo vai của $r$, $s$** bằng một dòng "**Mô hình:**" ở `s05-09` và `s05-13`: "$r$: đăng ký học, 400 khối; $s$: sinh viên, 100 khối." Ở `s05-09`, dòng này thay cho "**Mô hình:** $b_b=1$" đã bỏ ở ý 2.

7. **`s05-15`, lý do của $n_h=5$.** Đổi dòng đầu thành "$M=25$, $b_b=1$, $n_h=5$ phân hoạch 20 khối: dùng 6 khối, trống 19; băm: 4 190 ms." Trên hình, đặt tên ba dải: "băm, $b_b=1$", "băm, $b_b=5$" (kèm "4 lô ra"), "băm lai". Thêm nhãn "dư → lô" và "dư → $s_0$". Khi đó `s05-17` thành lời đáp cho câu hỏi "dùng 19 khối dư vào đâu thì lợi hơn".

### Ưu tiên 2: tính chất, ý tưởng, công thức

8. **`s05-10`, ý tưởng và lý do.**
   - Tiêu đề dạng câu (không tính chữ): "Không cần sắp: cùng giá trị thì cùng phân hoạch".
   - Nhãn hình "cùng h" đổi thành "cùng A ⇒ cùng h".
   - Nhãn "h: chữ cái mod 3" thêm dải nhỏ "a1 b2 c3 d4 f6 m13 q17" để sinh viên tính được $h$.
   - Phi ví dụ $h_2$ đưa trở lại hình: một ô góc, bG vào $s_0$, b1 vào $r_2$, mũi tên gãy, nhãn "mất b1G".
   - `s05-11`: đổi dòng tính đúng thành "cặp khớp cùng $A$, nên cùng $h$, cùng $i$".

9. **Listing `s05-16`.**
   - Dòng 2 của KẾT-NỐI-BĂM-LAI: "$W_0$, $s_1..s[n_h−1]$ ← PHÂN-HOẠCH-GIỮ-S₀($s$)"; tương tự với $r$.
   - Vòng lặp: "Wᵢ ← DỰNG(sᵢ); DÒ(rᵢ, Wᵢ)".
   - Đưa thủ tục chính lên đầu, cách thủ tục con bằng dòng trống như các listing khác.
   - Sửa "Mật độ: một cột 7 dòng" thành đúng số dòng.
   - Ghi vào mục 12 việc đổi tên từ PHÂN-HOẠCH-LAI (ghi chú, `phan_hoach_lai`). Hoặc giữ tên của ghi chú ở dạng PHÂN-HOẠCH-LAI($x$, vai).
   - Dòng thay số thêm số lần định vị: "định vị: 500 đọc + 400 ghi + 8 = 908".
   - "**Trực quan.**" đổi thành dòng chạy tay một câu: "Hai quan hệ nhỏ: cL ở lại $W_0$; f7 dò ngay, không ra đĩa."

10. **`s05-12` và `s05-11`, câu hỏi của mạch không bị lộ đáp án.** Rút "**Giả thiết:**" ở `s05-11` còn "$(n_h+1)\,b_b\le M$; không tràn". Ý "$s_i$ vừa bộ nhớ" sẽ xuất hiện ở lời giải `s05-12` rồi ở dòng Mô hình của `s05-13`. Ngăn "đệm dò" chuyển sang lớp 1 (fragment chỉ thêm, đúng quy ước). Lời giải viết thành "$s_i$: $W_i$ giữ cả $s_i$ ($M=20$: 20 khối); $r_i$ 80 khối chảy qua một khối đệm."

11. **`s05-14`, lý do thắng và lý do đệ quy.** Thêm cột "lần đọc quan hệ lớn": theo khối $\ell+1$ (7, 27), băm 3. Diễn giải đổi thành "băm thắng khi $\ell\gg3$". Ô "đệ quy" ghi "6 lượt" (vì $\lceil\log_2(100/3)\rceil=6$, công thức đặt ở ghi chú diễn giả).

12. **`s05-13`.** Đảo thứ tự: dòng "$n_h=\lceil b_s/M\rceil$, $b_b=\lfloor M/(n_h+1)\rfloor$" đứng trước dòng Mô hình, để chữ "tức $M$ cỡ $\sqrt{b_s b_b}$" có cơ sở. Thêm "152 + 1 424 = 1 576 ms" vào dòng thay số. Ô (3) ghi thêm "mỗi phân hoạch một vùng liền".

13. **`s05-02`.** Thay "**Nhắc lại:** …" bằng bảng `θ | tra (Bài 12)`:
    - "$r.A=s.A$ | TÌM hay TRA-BĂM-TĨNH";
    - "$s.A\le t_r.B$ | TÌM-KHOẢNG($-\infty$, $t_r.B$)".

    Bảng này khớp đúng việc của sinh viên trên trang, và báo trước rằng trộn và băm chỉ dùng được với phép so bằng.

14. **`s05-06`.** Thêm "**Ví dụ.** $G_s$ = {dN, dP}: d8 và d13 cùng dùng lại cả $G_s$." Thêm điều kiện "$r$ còn bản ghi" vào hai vòng `trong khi` của BỎ-QUA-NHỎ-HƠN và GHÉP-NHÓM.

### Ưu tiên 3: nhất quán

15. **`s05-05`:** "Chỉ mục, 5 000 SV: 123 410 ms; theo khối, $M=3$: quét 100 lần." Chuỗi cải tiến sẽ nối được từ cách vừa học.
16. **Ký hiệu bản ghi ghép.** Chọn một dạng cho cả `s05-03`, `s05-07` và `s05-12`. Tôi đề xuất "a3A" vì rẻ chữ và đã dùng ở hai trang. Khi đó sửa nhãn hình `s05-12` thành "b1G" và sửa mục 3 của `storyboard-chung`.
17. **`s05-01`:** dòng đầu ghi "Sau phép chọn còn 2 sinh viên: …"; bộ đếm trên hình ghi "2 lần tra × 3 = 6 lần đọc". **`s05-04`:** "đệm nút trong" đổi thành "nút trong ở bộ đệm", cùng chữ với hình `s05-01`. Như vậy 24,6 ms ở hai trang không bị đọc lẫn.
18. Đồng bộ `storyboard-chung`: mục 0.9, mục 4 (s05-04, s05-08, listing s05-16) và mục 5 (tra-chi-muc).

---

## 5. Hình đề xuất

| Trang | Hình | Thành phần, số liệu, chú thích |
|---|---|---|
| `s05-07` ▶ (nên có) | `ket-noi-tron-run-0..5.svg` | Hai cột: $r$ đánh số 1–7 (a3 … q6), $s$ (aA … mB). Mỗi lớp ứng với một hàng vết: ngoặc $G_s$, mũi tên $u_r$ trước và sau, bản ghi bị bỏ qua gạch xám (f7 ở lớp 5, nhãn "bỏ qua"), đường ghép viền đậm. Lớp cuối có nhãn "s hết", q6 xám. Hình `s05-05` dùng lại làm lớp 4. Cách này giải luôn ý 5 mà không tốn chữ. |
| `s05-04` (mới) | Thanh ngang, trục logarit | Bốn thanh: "2 lần tra" 24,6; "một lượt quét" 44; "theo khối, M = 3" 4 810; "5 000 lần tra" 123 410 ms. Phần định vị tô `term-b`, kèm nhãn chữ. Vạch "hòa: n_r ≈ 3, nút trong ở đệm". Bảng hai hàng chuyển sang ghi chú diễn giả để trang về trần 30. |
| `s05-15` (bổ sung) | `bo-nho-bam-lai-slide.svg` | Giữ ba dải 25 ô. Thêm tên dải ở đầu: "băm, b_b = 1", "băm, b_b = 5", "băm lai". Thêm nhãn "19 trống", "dư → lô", "dư → s₀". Không ghi ms, để `s05-17` trả lời. |
| `s05-17` (mới) | Thanh chồng truyền/định vị, trục tuyến tính | Bốn thanh (ms): băm $b_b=1$: 150 + 4 040; băm lai: 130 + 3 632; băm $b_b=5$: 151,6 + 864; theo khối: 210 + 40. Nhãn "định vị: phần lớn". Thay bảng; bảng chuyển sang ghi chú diễn giả. |
| `s05-10` (bổ sung) | `phan-hoach-bam-slide.svg` | Dải "a1 b2 c3 d4 f6 m13 q17"; nhãn "cùng A ⇒ cùng h"; ô góc phi ví dụ $h_2$: bG → $s_0$, b1 → $r_2$, mũi tên gãy, "mất b1G". |

Các trang thêm hình (`s05-04`, `s05-17`) phải về trần 30. Chữ thừa chuyển sang nhãn hình hoặc ghi chú diễn giả.

---

## 6. Chấm điểm

- **Ý đồ của mạch:** tăng nhờ có trường hợp băm thắng (`s05-14`) và ba cách dùng bộ nhớ (`s05-15`). Chưa đạt 9 vì thiếu mốc 4 810 ms, `s05-00` chưa sửa, và băm lai không có trường hợp thắng.
- **Hiểu trực quan thuật toán:** hình `s05-01` hết mâu thuẫn, $h$ đã cụ thể, listing băm lai có tên. Chưa đạt 9 vì `s05-07` không cho thấy bản ghi bị bỏ qua, `s05-08` thiếu lý do, $n_h=5$ ở `s05-15` không có lý do, và băm lai không có chạy tay trên mặt trang.
- **Mạch dẫn dắt:** hết mâu thuẫn giữa `s05-14` và `s05-15`, nhưng chuỗi chỉ mục → trộn còn đứt (`s05-05`) và mốc so sánh vẫn thiếu.
- **Trực quan hóa:** hai hình được sửa tốt. `s05-07` (con trỏ trộn), `s05-04` và `s05-17` vẫn chỉ là bảng số.
- **Liên kết ví dụ–toán:** ý 3 còn nhiều chỗ không kể được: 4 810, 908, 6 lượt, đổi vai $r$, $s$, ngưỡng $n_r\le3$.
- **Cân bằng trực giác–chứng minh:** có thêm tính đúng cho băm, nhưng bất biến trộn chưa có lý do và HQ 13.30 mới có nửa lý do.
- **Từ lý thuyết đến thuật toán:** listing đủ thủ tục có tên ở cả bốn cụm. Còn lỗi gán $W_i$ ở `s05-16` và thiếu điều kiện cuối $r$ ở `s05-06`.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

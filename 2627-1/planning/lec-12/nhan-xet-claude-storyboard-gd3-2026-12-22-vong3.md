# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 12, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Mặt trang và hình dự kiến của mọi mạch (không có ghi chú diễn giả) ở `storyboard-cac-mach.md`; dùng tệp này để kể lại và chấm cả bài.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Rà storyboard Bài 12, bản v3: phần chung (`storyboard-chung.md`) và mặt trang các mạch (`storyboard-cac-mach.md`)

## 0. Phạm vi

- Lần này tôi có đủ mục "Mặt trang" và "Hình" của 78 trang (64 trang giảng, 14 trang bài tập trên lớp). Đề xuất P12 lần trước vì thế đã được đáp ứng. Mục **Kể lại như sinh viên** chỉ dùng hai trường này, không dùng ghi chú diễn giả và không dùng cột "Quyết định".
- Mã trang viết gọn `sKK-mm`, tức `lec12-sKK-mm`. Bản v3 đã đánh lại mã, nên `s02-15` là cận chiều cao, `s02-16` là truy vấn điểm, `s02-17` là truy vấn khoảng. Mã trong nhận xét lần trước theo bản cũ.
- Số liệu trên mặt trang đã được kiểm với `ghi-chu.md`: vết TRỘN, ba truy vấn bitmap, chuỗi chèn băm mở rộng tới Brandt, chèn Lamport, tổng chữ số mod 8, $\lceil\log_{10}10\,000\rceil=4$, $T(q+1)/2-T/q=10$. Tất cả đều khớp.

---

## 1. Kể lại như sinh viên

### 1.1 Ý đồ của bài

> "Bảng đăng ký học `takes` có 400 khối trên đĩa. Đọc một khối liền tốn 0,1 ms, còn nhảy tới chỗ mới (định vị) tốn 4 ms, bằng 40 lần truyền (`s01-06`). Quét cả bảng mất 44 ms. Giờ cao điểm có 100 truy vấn mỗi giây, nên mỗi truy vấn chỉ được 10 ms (`s01-04b`). Tìm nhị phân đọc ít khối hơn, nhưng mỗi khối tốn một lần định vị, nên với 4 khối nó còn thua quét: 12,3 so với 4,4 ms (`s01-08`). Bài hỏi: cấu trúc nào chỉ ra khối cần đọc cho một khóa, một khoảng hay nhiều điều kiện (`s01-05`)? Bài đi từ bốn tính chất của đĩa và tệp tới B+-Tree (5 khối; 8,2 ms khi ba mức trên nằm trong bộ đệm). Sau đó sang băm: chỉ 1 khối, nhưng tốn 52 ms cho truy vấn khoảng. Tiếp theo là bài toán nhiều điều kiện: trộn danh sách định danh, hàng bit, danh sách đảo. Cuối bài chọn cấu trúc theo loại truy vấn và chỉ ra khi nào quét lại thắng (`s06-01`)."

So với lần trước, phần ý đồ đã kể được trọn: câu hỏi trung tâm có trên `s01-05`, vạch 10 ms có trên `s01-04b`, và `s06-01` dùng cùng thước đo. Còn ba chỗ **không rút ra được từ trang chiếu**:

- **Mô hình chi phí của bài toán 2** (`s01-09`). Mặt trang chỉ ghi "**mô hình:** đếm khối đọc". Thế nhưng từ `s04-05` tới `s05-00`, đơn vị so sánh lại là *phép so* (10 000 phép so so với 313 phép AND). Không trang nào nói phép so trong bộ nhớ cũng là chi phí, hay phép so và phép trên từ máy được đếm như nhau. Liên kết 4 → 5 trong phần chung dựa vào ý này (§1.4), nhưng ý đó không có trên trang nào.
- **Vì sao không chọn băm cho truy vấn một khóa** (`s06-01`). Thanh "băm 4,1 ms" nằm dưới vạch 10 ms và được viền đậm như một thanh đạt mục tiêu. Dù vậy "**Kết luận:** một khóa: B+-Tree có bộ đệm". Chỉ đọc `s06-01` thì không hiểu vì sao. Phải nhớ lại `s03-10` (52 ms cho truy vấn khoảng) mới hiểu.
- **Chuyển từ mạch 3 sang mạch 4** (`s03-10` → `s04-00`). Mạch 3 kết bằng "băm chủ yếu dùng cho chỉ mục trong bộ nhớ". Ngay sau đó `s04-00` mở chuyện tập định danh mà không nhắc bài toán 2 của `s01-09`. Nhờ câu hỏi ở `s01-05`, sinh viên còn đoán được, nhưng trang chiếu không nói ra.

### 1.2 Từng phương pháp

| Phương pháp (trang) | Ý tưởng một câu | Các bước, kể bằng lời | Vì sao giải được; khác cách trước | Kể được? |
|---|---|---|---|---|
| QUÉT (`s02-02`) | Định vị một lần rồi đọc liền mọi khối | đọc khối 1, 2, …; xuất bản ghi thỏa; với khóa chính thì dừng ở bản ghi đầu tiên | mốc 44 ms | Đủ |
| TÌM-NHỊ-PHÂN-KHỐI (`s02-02`, `s02-03` ▶) | Đọc khối giữa rồi bỏ nửa không chứa $v$ | lớp 1–3: khối 2, rồi 3, rồi 4 được viền; "v > Kmax"; khối bị bỏ tô xám, nhãn "không chứa v"; "thấy 76766" | ít khối hơn nhưng mỗi khối một lần định vị: thua ở 4 khối, thắng ở 400 khối (36,9 < 44) | Đủ. Mâu thuẫn lần trước giữa `s01-04b` và `s01-08` đã được giải ở `s02-03` |
| Chỉ mục thưa, nhiều mức (`s02-04`) | Mỗi khối chỉ mục chọn một trong khoảng 100 nhánh | "khóa ≤ v lớn nhất", mục (45565, 3), tới khối 3 | 3 mức, 12,3 ms, so với 14 lần đọc nhị phân, 57,4 ms | Đủ |
| Khối tràn (`s02-05`) | Chèn làm tệp lệch thứ tự | đường nét đứt dừng ở khối 2 "không có"; đường theo con trỏ "+1 khối" | lý do cần cấu trúc tự giữ thứ tự | Đủ |
| B+-Tree, cấu trúc (`s02-06`, `s02-07`) | Ghép bốn tính chất thành cây | bốn dòng "tính chất: đặc điểm"; "chừa nửa chỗ, đầy thì tách"; "thực tế n ≈ 100" | mỗi tính chất cho một đặc điểm của cây | Đủ. Đây là chỗ sửa tốt nhất của mạch 2 |
| TÌM, TÌM-KHOẢNG (`s02-08`, `s02-09` ▶) | Nút trong như chỉ mục thưa; truy vấn khoảng đi dọc chuỗi lá | đường Katz ①②③; đường El Said a–d; Mozart gạch "dừng" | 3 nút cộng 1 khối bản ghi, 16,4 ms | Đủ |
| CHÈN và bốn thủ tục con (`s02-10`–`s02-12` ▶) | Lá đầy thì tách đôi, đưa một khóa lên cha; cây chỉ cao thêm khi gốc tách | lớp 0 tô phần do Adams thay đổi; lá tạm 4 khóa, "thừa 1"; "chép Kim"; cha 5 con; "chuyển Gold"; "3 con: dừng" | lý do chép và chuyển ở `s02-11`: "lá giữ mọi khóa", "nút trong chỉ dẫn đường" | Đủ. Riêng TẠO-GỐC-MỚI chỉ có listing trong phần giảng, bài giảng không có lần chạy nào |
| Băm tĩnh (`s03-01`, `s03-02` ▶) | Tính thẳng thùng chứa khóa | "tổng chữ số", "mod 8"; thùng 5 tràn; "22222: 1 khối", "98345: 2 khối" | 1 khối thay cho 5 khối; số thùng cố định nên chuỗi tràn dài dần (9 khối khi có 100 000 bản ghi) | Đủ, trừ ký hiệu $d$ (mục 1.3) |
| Băm mở rộng (`s03-03`–`s03-07` ▶) | Chọn thùng bằng $g$ bit đầu; thùng tràn thì thêm một bit để chia | nhân đôi khi $g_j=g$, tách ngay khi $g_j<g$; luật dừng khi mọi bản ghi cùng giá trị băm (Brandt) | 800 ≫ 3 lần truyền: tách một thùng thay vì băm lại cả tệp | Đủ. Lần trước còn thiếu lý do, nay đã có |
| TRỘN (`s04-02`, `s04-03` ▶) | Số nhỏ hơn không có ở danh sách kia, nên xuất theo phép toán rồi tiến con trỏ của nó | ①–⑤ kèm tên nhánh, ô đã vượt qua tô xám, số rơi vào dải $\cap$ hay $\setminus$ | một lượt, tối đa $\lvert L_1\rvert+\lvert L_2\rvert-1$ phép so; chỉ đọc khối của phần giao | Đủ |
| Bitmap VÀ, HOẶC, KHÔNG (`s05-01`–`s05-03` ▶) | Viết mỗi tập định danh thành một hàng bit | OR, AND, bù rồi AND với $E$; "bỏ VÀ với E: 9" | mỗi phép trên từ máy xử lý $w$ vị trí: 313 so với 10 000 | Đủ, trừ con số 5 000 (mục 1.3) |
| Chỉ mục đảo (`s05-04`) | Lưu cho mỗi từ khóa một danh sách đảo | ba thẻ tài liệu, "đọc ngược", ba danh sách; ba lời gọi TRỘN | với từ hiếm: 64 000 bit so với $10^6$ bit | Kể được ý tưởng. **Không rút ra được từ trang chiếu:** thời gian một truy vấn từ khóa. Công thức $q$ lần tra $+\,q\,t_S+\sum b_i t_T$ xuất hiện lần đầu ở bảng tổng kết `s06-02` |
| TRỘN-LẦN-LƯỢT (`s05-05`, `s05-06` ▶) | Cộng dồn số lần xuất hiện bằng TRỘN | chấm đếm; cung so sánh ①②, rồi ①②③; tô ô "≥ 2" | $k=q$ cho quá ít tài liệu, $k=1$ cho quá nhiều | Đủ. **Không rút ra được từ trang chiếu:** cách sửa điểm yếu "mỗi định danh bị so $q-1$ lần". Phần giảng không trỏ sang `s07-09` |
| K-TRONG-Q (`s07-09`, `s07-09b` ▶) | Trộn cả $q$ danh sách trong một lượt bằng cấu trúc heap | ba ô cố định; nhóm "đếm 2"; "6 LẤY-ĐỈNH, 3 ĐẨY-VÀO" | mỗi định danh qua heap đúng một lần | Đủ, nhưng chỉ có ở phần bài tập trên lớp |
| Chọn cấu trúc (`s06-01`, `s06-02`) | Mỗi cấu trúc thắng dưới một giả thiết | năm thanh; đường $(4+m)\cdot4{,}1$ cắt vạch 44 ms tại $m\le6$ | | Một phần. **Không rút ra được từ trang chiếu:** vì sao bỏ băm (1.1); số "109 nút"; "bitmap: 2 khối" (mục 1.3) |

### 1.3 Từng công thức

| Công thức (trang) | Sinh viên kể được | Không rút ra được từ trang chiếu |
|---|---|---|
| $b\,t_T+S\,t_S$ (`s01-06`) | (1) số khối truyền nhân thời gian truyền; (2) số lần định vị nhân thời gian định vị; ba dòng thay số 44, 5, 41 ms | — |
| $(\lfloor\log_2b_r\rfloor+1)(t_S+t_T)$ (`s02-03`) | số vòng nhân giá một lần đọc rời; 12,3 > 4,4 và 36,9 < 44 | — |
| $14\cdot4{,}1$ so với $3\cdot4{,}1$ (`s02-04`) | nhị phân trên tầng đáy 10 000 khối, so với 3 mức chỉ mục | — |
| $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$ (`s02-15`) | (1) gốc có 2 con, (2) mỗi mức nút trong chia ít nhất $\lceil n/2\rceil$ nhánh, (3) mỗi lá có ít nhất $\lceil(n-1)/2\rceil$ khóa; cây ít khóa nhất có 4, 8, 16 khóa; `takes` cho 4 | — (phần thay số `takes` lần trước còn thiếu, nay đã có) |
| $(h_i+1)(t_S+t_T)$ (`s02-16`) | mỗi mức đọc một khối, cộng khối bản ghi; 20,5 ms; khi ba mức trên ở bộ đệm còn 2 khối, 8,2 ms; 421 nút | — |
| $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ (`s02-17`) | đếm thật $3+1+1=5$ theo nhãn a, c, d, cận là 6 | Trong dòng $(4+m)\cdot4{,}1\le44$, không có gì cho biết 4 là $h_i$ của `takes`, $m$ là số lần đọc rời của chỉ mục không phân cụm, và 44 là quét. Dòng này lại đứng **trước** bảng phân cụm / không phân cụm |
| $(1+c)(t_S+t_T)$; kỳ vọng $f_r/(1+d)$ (`s03-02`) | thùng cộng $c$ thùng tràn; tốt nhất, xấu nhất; 20,8 < 25 | Mặt trang không định nghĩa **$d$**. Số $1{,}2$ trong "$400\cdot1{,}2$" không được gọi là $1+d$. Con số 9 ở dòng 100 000 không có đơn vị ("khối mỗi chuỗi"). Công thức này cũng thiếu dòng "Trực quan." |
| $2\cdot400=800\gg1+2=3$ (`s03-03`) | băm lại cả tệp, so với một lần tách | Không có gì nói "1 + 2" là 1 lần đọc và 2 lần ghi (chỉ đoán được) |
| $2^{g-g_j}$ (`s03-05`, `s03-09`) | số mục trỏ tới một thùng; [Mozart] có 1, 2, 4 mục | — |
| Bảng chi phí băm mở rộng; $4+480\cdot0{,}1=52$ (`s03-10`) | tra cứu 1 khối; mỗi lần thử lại 1 đọc, 2 ghi; truy vấn khoảng đọc cả 480 thùng | Vì sao chỉ có **một** lần định vị cho 480 thùng: giả thiết "480 thùng liền nhau" của NX 12.31 không có trên trang. Ba mã 10101 ↦ 3 … dùng 8 thùng của ví dụ trước, đặt cạnh 480 thùng của `takes` mà không có nhãn phân biệt |
| $2t_S+(b_1+b_2)t_T$; số phép so (`s04-05`) | hai lần định vị, truyền hai danh sách; từ $\min$ tới $\lvert L_1\rvert+\lvert L_2\rvert-1$; "mỗi phép so tiến ít nhất một con trỏ" | — |
| $5\,000+5\,000$ (`s05-01`), 10 000 (`s05-00`) | TRỘN tốn tới chừng ấy phép so | **Mỗi điều kiện khớp 5 000 trên 10 000 bản ghi của `takes`**: giả thiết này không có trên trang nào. Sinh viên không biết 5 000 từ đâu ra |
| $\lceil n_r/w\rceil$; $(n_A+1)n_r$ (`s05-02`) | chia hàng bit thành từ máy, 313; kích thước tính cả $E$ | — |
| $64m<n_r$ (`s05-04`) | danh sách gọn hơn bitmap khi từ khóa hiếm; xét cả hai chiều | — |
| $\sum_{i=2}^q iT/q$ (`s05-06`) | ở lần $i$, $D$ dài tới $(i-1)T/q$ và $L[i]$ dài $T/q$; $4+6=10\ge5$ | — (chú giải mới đã thay được hình bậc thang) |
| $O(q)+O(T\log(q+1))$ (`s07-09b`) | VUN-HEAP, cộng $T$ lần LẤY-ĐỈNH | — |
| $(4+m)\cdot4{,}1$ và "≥ 8 646,9 ms" (`s06-01`) | ngoặc "4 nút", "$m$ lần đọc rời"; $m=6$ tốn 41 ms, $m=7$ tốn 45,1 ms | Con số **109 nút** không có nguồn trên hình: lá chứa tối đa 19 khóa, $3+\lceil2\,000/19\rceil$. Nhãn "bitmap: **2 khối**" cũng vậy: mỗi bitmap 1 250 byte vừa một khối |

**Tóm lại:** mọi thuật toán đều kể lại được từng bước. Chỗ hụt nằm ở năm con số mà trang không nêu nguồn ($d$, 5 000, 109, 2 khối, "4" trong $(4+m)$), ở chi phí truy vấn từ khóa, và ở hai chỗ ý đồ (mô hình chi phí của bài toán 2, kết luận của `s06-01`).

---

## 2. Đối chiếu với nhận xét lần trước

| Đề xuất | Trạng thái | Đánh giá |
|---|---|---|
| P1 Câu hỏi trung tâm, bảng lộ trình, câu hỏi dẫn đường ở `s0K-00` | **Một phần, tốt** | `s01-05` có câu hỏi trung tâm, kèm 10 ms và ba loại truy vấn, đặt cuối mạch 1. `s06-01` gọi lại câu hỏi đó. Chưa có bản đồ "loại truy vấn → mạch". Dòng dẫn ở `s02-00`, `s03-00` không mang số kế thừa. `s04-00` không nhắc bài toán 2 |
| P2 `s01-04b` không đưa đáp số | **Đổi cách** | `s01-04b` chuyển ra sau `s01-08`, nên mâu thuẫn 36,9 / 12,3 được `s02-03` giải ("thắng quét khi tệp lớn"). Hai làn B+-Tree vẫn đưa trước kết quả của mạch 2 |
| P3 §3.4 và cầu nối sang băm mở rộng | **Phần lớn** | `s03-02` có dòng 100 000 bản ghi, chuỗi 9 khối. `s03-03` có câu ý tưởng và 800 ≫ 3. `s03-10` có 52 ms và ba mã. Không có hình (W7). Thiếu giả thiết "liền nhau" |
| P4 Sửa số | **Đã làm, tốt** | `s02-17`: đếm 5, cận 6. `s02-15`: thêm dòng `takes`. `s06-01`: "109 nút + 2 000 lần đọc rời" và hai điểm $m=6$, $m=7$. `s02-01`: có cả 40 và 41. `s04-05`: có "Trực quan." và chú giải "truyền hai danh sách" |
| P5 Adams; chép và chuyển | **Phần lớn** | Lớp 0 tô phần do Adams thay đổi. `s02-11` có hai câu lý do. Nhãn "Kim ở lá và ở cha" không thêm, nhưng lý do đã có ở `s02-11` |
| P6 Câu ý tưởng cho TRỘN và băm tĩnh | **Đã làm** | `s04-02` có câu ý tưởng kèm lý do. `s03-01` so với 5 khối của B+-Tree |
| P7 Dọn `merge-run`, mở mạch 4 | **Phần lớn** | Lớp 7 và dải $\cup$ đã bỏ. Truy vấn đưa lên tiêu đề cột của `s04-01`, ô "giao trước: khối 4". Hình 12 ô ở `s04-01` bị bác |
| P8 Cuối mạch 5 | **Một phần** | `s05-04` có thẻ tài liệu. `s05-06` có chú giải thay bậc thang. Chưa có lời trỏ sang cấu trúc heap. Chi phí bitmap vẫn đứng trước chạy tay |
| P9 Dòng "Trong hệ thật:" | **Phần nhỏ** | Chỉ có "Kết luận" ở `s03-10` và câu lý do ở `s05-05` |
| P10 Phản ví dụ | **Phần lớn** | `s03-09` có cột "Phi ví dụ"; `s03-11` hỏi về việc bỏ NHÂN-ĐÔI-BẢNG; `s04-06` cho TRỘN chạy trên danh sách có phần tử lặp. Phản ví dụ đổi $P_2$, $P_3$ chỉ nằm ở ghi chú diễn giả |
| P11 Nhất quán `s03-07` / `s03-11` | **Đã làm** | `s03-11` hỏi theo câu tự kiểm tra 1, không cần trạng thái sau Kim |
| P12 Gửi kèm mục 6 | **Đã làm** | |

---

## 3. Mạch truyện

### 3.1 Thứ tự các mạch

Thứ tự 1 → 2 → 3 (bài toán 1) → 4 → 5 (bài toán 2) → 6 → 7 vẫn đúng. Xương sống số liệu trên `takes` giờ nằm hẳn trên mặt trang: 44 → 36,9 (`s02-03`) → 20,5 / 8,2 (`s02-16`, có ô "< 36,9 < 44" và "< 10") → 52 > 44 (`s03-10`) → 10 000 → 313 (`s05-00`) → năm thanh (`s06-01`). Cầu nối 2 → 3 đã thành câu trên trang: "**Kết luận:** … đọc 1 khối cần cấu trúc khác" (`s02-16`) dẫn tới "thay vì 5 khối của B+-Tree" (`s03-01`).

Còn ba chỗ hụt:

1. **3 → 4** vẫn là chỗ gãy. `s03-10` kết về bộ nhớ trong, và `s04-00` không gọi lại "Finance và 80 000" của `s01-09`.
2. **Mạch 4 đổi truy vấn** (từ Finance và 80 000 sang Comp. Sci. và lương từ 90 000). Tiêu đề cột của `s04-01` có ghi truy vấn mới, nhưng không nói đây là truy vấn khác. Ô "định danh liên tiếp | Finance: `010000001000`" lại quay về truy vấn cũ và dùng ký pháp bit trước khi bitmap được định nghĩa ở `s05-01`.
3. **Mạch 5 kết bằng một thuật toán đã biết là kém** (`s05-06`: "mỗi định danh … bị so ở $q-1$ lần trộn"), không có lời trỏ tới cách sửa.

### 3.2 Câu hỏi và đầu ra từng mạch

| Mạch | Câu hỏi | Đầu ra trên mặt trang | Nhận xét |
|---|---|---|---|
| 1 | `s01-07` | `s01-08` | **Mới hỏng một phần:** v3 thêm dấu "định vị" (1 so với 3) lên hình của trang *câu hỏi*. Ngay sau dòng "Trực quan." của `s01-06`, dấu này gần như cho sẵn đáp án, nên không còn bắt được hiểu nhầm "ít khối hơn thì nhanh hơn" |
| 2 | `s02-12` lượt 6 | `s02-16`, `s02-17` | Tốt. Đầu ra trong bảng mạch (20,5 / 8,2 ms, $h_i\le4$) đều có trên trang |
| 3 | `s03-07` lượt 3 | `s03-10` | Tốt. Đầu ra 52 ms nay đã có trang |
| 4 | `s04-03` lượt 6 | `s04-05` | Tốt. Đầu ra "chỉ đọc khối của phần giao" nằm ở `s04-01` (khối 4), không nằm ở lớp cuối của `s04-03` |
| 5 | `s05-03` lượt 2 | `s05-02`, `s05-06` | Tốt. Đầu vào "mỗi điều kiện khớp 5 000" có trong bảng mạch nhưng không có trên trang nào |
| 6 | `s06-04` | `s06-01`, `s06-02` | Kết luận của `s06-01` thiếu vế "khoảng" và thiếu điều kiện "ít giá trị" cho bitmap. Cột `takes` của `s06-02` ghi "5 nút" cho truy vấn khoảng nhưng không nói với $m$ bằng mấy |

### 3.3 Liên kết trong `storyboard-chung.md`

- 1 → 2, 2 → 3, 4 → 5, 6 → 7: tốt và có số. Phần lớn số đã lên trang.
- **3 → 4** dẫn VD 12.5 (Finance và 80 000), nhưng mạch 4 chạy VD 12.20. Liên kết này cần nêu cả hai ví dụ và giới hạn mở mạch sau: "băm và B+-Tree trả một tập con trỏ cho mỗi điều kiện".
- **4 → 5** dựa vào "phép so và phép trên từ máy cùng là một phép toán (§1.4)". Ý này không có trên trang nào (mục 1.1).
- **5 → 6** dẫn "bitmap trên khóa của `takes` cần $10^4$ bitmap". Số này không có trên trang nào. Hoặc đưa nó lên `s05-04`, hoặc viết lại liên kết bằng $64m<n_r$ và 52 ms, là hai số đã có trên trang.
- Bảng "Công thức trung tâm" (mục 4) có một dòng không có "Trực quan." là $(1+c)(t_S+t_T)$. NT31 đòi mỗi công thức một dòng.
- Trường "Số đếm" của `s02-17` và mục 11 ghi "trang không có bảng nên giữ trần 40". Thế nhưng mặt trang có bảng `Chỉ mục | Tệp | Lấy bản ghi`, nên cần đếm lại.

---

## 4. Kiểm trình tự NT-DSFA-14

| Bước | B+-Tree (chính) | Băm tĩnh (phụ) | Băm mở rộng (vòng đủ) | TRỘN (chính) | Bitmap (phụ) | Chỉ mục đảo (phụ) | TRỘN-LẦN-LƯỢT (phụ) |
|---|---|---|---|---|---|---|---|
| Bài toán → ví dụ → ứng dụng | `s01-06` → `s01-07/08` → `s01-04b`, `s01-10` ✓ (đã sửa thứ tự) | chung | chung | `s01-09` → `s01-10` ✓ | `s01-10` | `s01-10` | `s05-05` (lý do $k$) ✓ |
| Tính chất | `s02-01`–`s02-05` ✓; **`s02-02` có tiêu đề "Thuật toán:"**, khác mẫu "Tính chất k" | — | qua `s03-02` (chuỗi 9 khối) ✓ | `s04-01` ✓, nhưng chưa nối tới bước thuật toán | — | — | — |
| Ý tưởng | `s02-06` ✓ | `s03-01` ✓ | `s03-03` ✓, **nhưng trang mang tiêu đề "Ví dụ" và chạy tay một lần nhân đôi trước listing** | `s04-02` ✓ | `s05-01` ✓ | `s05-04` ✓ | `s05-05` ✓ |
| Mã giả → chạy tay | ✓ hai lần; **TẠO-GỐC-MỚI không có lần chạy nào trong phần giảng** | ✓ | `s03-04` ▶, `s03-05` → `s03-06`, `s03-07` ✓ | ✓ | `s05-02` → `s05-03`, **chi phí đặt trước chạy tay** | dùng lại TRỘN ✓ | `s05-05` → `s05-06`, **bất biến đặt trước chạy tay** |
| Cài đặt | `s02-13` ✓ | — | `s03-08` ✓ | `s04-04` ✓ | — | — | — |
| Đánh giá | ✓ đủ: bất biến, chiều cao, điểm, khoảng, bộ nhớ, tốt nhất và xấu nhất của chèn | ✓, nhưng **$d$ chưa định nghĩa, thiếu "Trực quan."** | ✓ tốt nhất, mỗi lần thử lại, xấu nhất; **trường hợp trung bình chỉ ở ghi chú diễn giả** | ✓ | ✓ | **chi phí truy vấn thiếu; xuất hiện lần đầu ở `s06-02`** | ✓ |
| Cải tiến | mạch 3 ✓ | băm mở rộng ✓ | — | mạch 5 ✓ | — | — | **K-TRONG-Q chỉ có ở bài tập trên lớp, không có lời trỏ** |
| Bài tập cuối mạch | `s02-18` ✓ | `s03-11` ✓ | `s03-11` ✓ | `s04-06` ✓ | `s05-07` ✓ | — | — |

Các chỗ lệch, xếp theo mức nặng:

1. **Chi phí truy vấn của chỉ mục đảo xuất hiện lần đầu ở bảng tổng kết** (`s06-02`). Bước đánh giá của vòng rút gọn bị bỏ, và trang Tổng kết thành nơi đưa nội dung mới (NT15).
2. **Bước cải tiến của TRỘN-LẦN-LƯỢT không có trong phần giảng** (`s05-06`). Điều phối viên đã quyết đặt K-TRONG-Q ở bài tập trên lớp, nhưng một lời trỏ là đủ để giữ bước 9.
3. **Ý tưởng băm mở rộng nằm trên trang "Ví dụ"** (`s03-03`). Ví dụ đứng trước mã giả.
4. **Đánh giá đứng trước chạy tay** ở bitmap (`s05-02` → `s05-03`) và TRỘN-LẦN-LƯỢT (bất biến ở `s05-05`). Hai thuật toán này là vòng rút gọn nên có thể chấp nhận, nhưng nên ghi vào mục 12 của phần chung.
5. **Trường hợp trung bình của băm mở rộng** chỉ có ở ghi chú diễn giả (`s03-10`). **$d$ chưa định nghĩa** ở `s03-02`.
6. **TẠO-GỐC-MỚI không được chạy tay trong phần giảng.** R3 đang chờ tác giả. Lần chạy duy nhất là `s07-02b`.
7. **`s02-02`** mang "Tính chất 2" trên trang có tiêu đề "Thuật toán:". Ba trang tính chất kia đều có tiêu đề "Tính chất k".

---

## 5. Đề xuất, xếp theo mức ưu tiên

**Đ1. `s06-01`: kết luận khớp với hình.**
- "**Kết luận:** một khóa: B+-Tree có bộ đệm; khoảng: B+-Tree phân cụm; nhiều điều kiện, ít giá trị: bitmap; khớp nhiều: quét."
- Thêm ba nhãn hình (mỗi nhãn ≤ 5 âm tiết, không tính vào số đếm):
  - dưới thanh "băm": "khoảng: 52 ms" (lý do loại băm hiện ngay trên hình);
  - cạnh "109 nút": "lá ≤ 19 khóa";
  - cạnh "bitmap: 2 khối": "1 250 byte: 1 khối".

**Đ2. `s01-07`: trả lại tác dụng của câu hỏi.**
- Bỏ dấu "định vị" khỏi hình của trang câu hỏi. Giữ đường quét và đường nhị phân 1, 2, 3, vì đường nhị phân ngắn hơn chính là cái bẫy.
- Đưa dấu "định vị" sang hình của `s01-08`, đặt trên mỗi đoạn `term-b` của thanh.

**Đ3. Mô hình chi phí của bài toán 2** (`s01-09`, `s05-01`).
- `s01-09`: đổi "**mô hình:** đếm khối đọc" thành "**mô hình:** khối đọc, rồi phép so trong bộ nhớ" (cùng độ dài).
- `s05-01`: đổi dòng "Nhắc lại:" thành "**Nhắc lại:** mỗi điều kiện khớp 5 000 bản ghi của `takes`: TRỘN tốn tới 10 000 phép so". Bù số từ bằng cách chuyển "(bitmap index)" vào nhãn hình nếu cần.

**Đ4. `s03-02`, `s03-03`: chuỗi tràn nhìn thấy được.**
- Thêm chú giải "$1{,}2=1+d$: chừa 20 %" và dòng "**Trực quan.** Không tràn thì 1 khối; mỗi thùng tràn thêm 1 khối."
- Thêm lớp 5 cho hình: một thùng với chuỗi 9 khối xếp chồng xuống dưới, nhãn "100 000 bản ghi", "chuỗi 9 khối".
- `s03-03`: tiêu đề thành câu ý tưởng, ví dụ "Thùng tràn thì thêm một bit để chia" (E1 = B). Thêm vào hình hai thanh ngang cùng tỉ lệ: "băm lại cả tệp: 800" và "tách 1 thùng: 3 (1 đọc, 2 ghi)". Hai thanh này thay cho chú giải chữ.

**Đ5. `s03-10`: nói đủ giả thiết và lý do.**
- Dòng hiển thị: "8 thùng: $10101\mapsto3,\ldots$; `takes`, 480 thùng liền nhau: $\tB{4}+480\cdot\tA{0{,}1}=52>44$ ms".
- Kết luận: "vì truy vấn khoảng, hệ ít dùng băm trên đĩa; băm chủ yếu cho chỉ mục trong bộ nhớ".
- Ghi trường hợp trung bình trong ô "tra cứu": "kỳ vọng 1".

**Đ6. Chi phí truy vấn từ khóa** (`s05-04`).
- Thêm vào hình một nhãn dưới mỗi danh sách: "1 định vị".
- Thêm một nhãn chung: "q từ: q lần tra, q định vị".
- Khi đó dòng của `s06-02` trở thành phần nhắc lại, không còn là nội dung mới.

**Đ7. Lời trỏ cải tiến cuối mạch 5** (`s05-06`).
- Thêm vào lớp 4 của hình nhãn "cải tiến: heap (12.15)". Lời trỏ này không lộ chi phí so với $T$, nên không vướng điều phối viên đã bác.

**Đ8. Mở mạch 4** (`s04-00`, `s04-01`).
- Dòng dẫn `s04-00`: "Bài toán 2: mỗi điều kiện trả một tập định danh; xếp tăng rồi trộn, chỉ đọc khối của phần giao." (khoảng 24 âm tiết).
- `s04-01`: đổi ô "Finance: `010000001000`" thành "bản ghi đánh số 1–12", vì ký pháp bit chưa học. Đổi hàng "phủ định" thành "KHÔNG: cần tập mọi định danh còn".

**Đ9. `s02-17`: thứ tự và nhãn.**
- Đặt bảng phân cụm / không phân cụm lên trước dòng $m\le6$.
- Viết dòng đó có ngoặc: $\underbrace{4}_{h_i}+\underbrace{m}_{\text{đọc rời}}$, khớp ngoặc của hình `s06-01`.
- Đếm lại số chữ, vì trang này có bảng.

**Đ10. Bản đồ lộ trình rẻ nhất.**
- Từ khóa đầu tiên ở mỗi `s0K-00` là loại truy vấn: "một khóa, khoảng" (mạch 2), "một khóa" (mạch 3), "nhiều điều kiện" (mạch 4), "ít giá trị, từ khóa" (mạch 5).
- Dòng dẫn `s02-00` mang 36,9 ms, dòng dẫn `s03-00` mang "5 khối".

**Đ11. Sửa nhỏ.**
- `s06-02`: ô "5 nút" thành "$m=8$: 5 nút".
- `s02-02`: tiêu đề thành "Tính chất 2: tệp xếp theo khóa; quét và tìm nhị phân".
- `s01-04b`: thêm nhãn hình "(mạch 2)" ở hai làn B+-Tree, để sinh viên biết đây là số sẽ học.
- Phần chung, mục 1: sửa liên kết 3 → 4 (VD 12.20) và 5 → 6. Mục 4: thêm "Trực quan." cho $(1+c)$. Mục 12: ghi các chỗ lệch 4 và 6 của mục 4 trong báo cáo này.

---

## 6. Chấm điểm

Bản v3 là một bước tiến rõ:
- câu hỏi trung tâm đã lên trang `s01-05`;
- ứng dụng đứng sau ví dụ;
- mạch 3 giao được 52 ms và lý do cần băm mở rộng;
- mọi thuật toán đều có câu ý tưởng, và mọi listing đều có chạy tay hiện dần;
- các lỗi số lần trước đều đã sửa.

Mục Kể lại như sinh viên kể được trọn mọi thuật toán. Ý 1 và ý 3 vẫn còn chỗ "không rút ra được từ trang chiếu":
- mô hình chi phí của bài toán 2;
- lý do loại băm trong kết luận `s06-01`;
- năm con số không có nguồn trên trang: $d$, 5 000, 109, 2 khối, số 4 trong $(4+m)$;
- chi phí truy vấn từ khóa.

Vì thế ba tiêu chí có điều kiện vẫn dưới 9, nhưng đã sát ngưỡng.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 9 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 8,5 |

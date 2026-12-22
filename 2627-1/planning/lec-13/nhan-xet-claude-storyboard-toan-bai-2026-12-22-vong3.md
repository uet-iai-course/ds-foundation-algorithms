# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-toan-bai-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 13, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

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
# Nhận xét storyboard Bài 13, bản v4: mạch truyện toàn bài

Mã trang viết gọn dạng `sKK-mm`; mã đầy đủ là `lec13-sKK-mm`.

**Kết luận chính.** Bản v4 sửa được phần lớn lỗ hổng lớn mà vòng trước nêu:

- Hàm $h$ đã có trên hình `s05-10`.
- Hình `s01-07` có nhãn "cao 4".
- `s04-02` có lưới 7 × 5 chia 6 ô.
- Mạch 5 đã có trường hợp kết nối băm thắng (gấp 100 lần, `s05-14`). Điều kiện $M$ cỡ $\sqrt{b_s b_b}$ nằm ở `s05-13`.
- Các listing đã có dòng gọi lại: `s03-02`, `s03-05`, `s05-06`.
- `s05-15` và `s05-17` ghi rõ $b_b$.
- `s04-01` nhắc lại bài toán kết nối.

Chỉ đọc mặt trang, sinh viên kể lại được ý đồ của bài và ý tưởng, các bước của cả mười cách làm. Vẫn còn ba nhóm việc:

1. **Lỗi mới do bản sửa sinh ra:**
   - hình `s01-06` ghi "mười hai bản ghi chia 4 khối", mâu thuẫn với "mỗi khối một bản ghi" của `s02-05`;
   - `s02-10` dùng ký hiệu $b_b$ trước khi mạch 3 định nghĩa nó; `s02-08` dùng chữ "lô" cũng sớm như vậy;
   - dòng chi phí của chọn thay thế bị cắt khỏi `s03-08`;
   - số 58 ms bị cắt khỏi `s01-10`, trong khi bảng mạch vẫn ghi nó là đầu ra của mạch 1.
2. **Chỗ sinh viên vẫn không tự kể được:**
   - lần định vị của vòng lặp lồng (`s01-10`);
   - hệ số 2 của xe ủi tuyết (`s03-09`);
   - vai $r$, $s$ và hai hàng 1 400, 1 268 (`s05-09`);
   - phân hoạch đệ quy ở hàng $M=3$ (`s05-14`);
   - dòng "Trực quan." của `s05-04` phát biểu ngưỡng $n_r\le3$ mà thiếu điều kiện "nút trong ở bộ đệm".
3. **Mạch truyện:**
   - đáp án câu hỏi mạch 5 vẫn lộ ở dòng Giả thiết của `s05-11`;
   - mạch 3 không có bài tập cuối mạch;
   - `s06-03` trả lời câu hỏi trung tâm với phép kết nối ở $M=20$, trong khi `s01-05` hỏi về $M=3$ và $M=25$.

---

## 1. Kể lại như sinh viên

*(Chỉ dùng mục "Mặt trang" và hình dự kiến.)*

### 1.1 Ý đồ của bài

**Vấn đề.** Bảng sinh viên có 100 khối, bảng đăng ký học 400 khối, nhưng bộ nhớ chỉ có 3 hay 25 khối (`s01-05`). Câu hỏi: sắp một bảng, hay ghép hai bảng theo `ID`, tốn bao nhiêu lần đọc ghi đĩa? Thời gian tính bằng số lần truyền nhân 0,1 ms cộng số lần định vị nhân 4 ms; một dãy khối liền nhau chỉ tốn một lần định vị (`s01-06`, `s01-08`).

**Vì sao cần giải.** Hai cách làm thẳng đều rất đắt:
- đọc theo thứ tự lá của chỉ mục tốn 41 000 ms, gấp 932 lần một lượt quét 44 ms (`s01-08`);
- vòng lặp lồng tốn 220 410 ms (`s01-10`).

**Bài đi từ đâu tới đâu.** Bài đi hai nhánh:
- **sắp xếp:** sắp xếp–trộn (25 752 ms với $M=3$, 1 848 ms với $M=25$), rồi khối đệm (1 288 ms) và chọn thay thế (7 lượt thay cho 8);
- **kết nối:** kết nối theo khối (4 810 ms với $M=3$), rồi bốn cách cần thêm điều kiện: có chỉ mục, đã sắp, phép so bằng, bộ nhớ dư.

Tổng kết là bảng chọn thuật toán; với dữ liệu gấp 100 lần, kết nối băm nhanh hơn 2,5 lần.

→ **Kể lại được.** Còn hai chỗ vênh:
- luận đề ở bìa `s01-01` nói "chỉ cần đọc mỗi khối vài lần", nhưng với $M=3$ sắp xếp–trộn đọc ghi mỗi khối 17 lần ($2p+1$, $p=8$);
- `s01-05` hỏi về $M=3$ và $M=25$, còn `s06-03` trả lời phép kết nối ở $M=20$.

### 1.2 Từng thuật toán

**(a) Sắp qua chỉ mục** (`s01-07`, `s01-08`)
- **Ý tưởng:** đi dọc hàng lá của B+-Tree (cây cao 4, lá ở bộ đệm) để gặp bản ghi theo `ID` tăng dần.
- **Các bước:** lấy con trỏ kế tiếp ở lá, đầu đọc nhảy tới khối chứa bản ghi đó, đọc khối; lặp lại cho 10 000 bản ghi.
- **Vì sao đắt:** hai lá kề nhau trỏ tới hai khối rải rác, nên mỗi bản ghi tốn một lần định vị.
- **Kể lại được đủ.** Nhãn "cao 4" giúp phương án "4" của câu hỏi `s01-07` thật sự bắt được hiểu nhầm.

**(b) Vòng lặp lồng** (`s01-09`, `s01-10`)
- **Ý tưởng:** mỗi bản ghi của quan hệ ngoài quét cả quan hệ trong.
- **Các bước:** đọc một khối của $r$; với mỗi $t_r$ trong khối, quét $s$ từ khối đầu; cặp nào thỏa $\theta$ thì đưa vào khối ra.
- **Kết quả:** 2 000 100 lần truyền, 220 410 ms; đổi vai hai bảng còn 141 640 ms.
- **Không rút ra được từ trang chiếu** (`s01-10`):
  - vì sao có 5 100 và 10 400 lần định vị. Công thức trên trang chỉ đếm lần truyền, listing không ghi lần định vị khi quay lại $r$;
  - vì thế sinh viên không làm được việc trang giao: "giải thích vì sao đổi vai giảm truyền nhưng tăng định vị".

**(c) Sắp xếp–trộn ngoài bộ nhớ** (`s02-01` … `s02-11`)
- **Ý tưởng:** cắt bảng thành các đoạn đã sắp dài $M$ khối, rồi trộn $M-1$ đoạn một lúc qua vài lượt; mỗi lượt đọc và ghi mỗi khối một lần.
- **Các bước:**
  1. TẠO-ĐOẠN đọc $M$ khối, sắp trong bộ nhớ, ghi liền thành một đoạn; lặp tới hết bảng.
  2. Còn hơn $K$ đoạn thì chạy MỘT-LƯỢT-TRỘN. Mỗi nhóm $K$ đoạn được trộn bằng một heap giữ bản ghi đầu của mỗi đoạn; khối của một đoạn hết thì nạp khối kế tiếp của đoạn đó.
  3. Lượt cuối trộn và chuyển thẳng kết quả ra, không ghi đĩa.
- **Vì sao giải được:**
  - số lượt tăng theo logarit: 134 đoạn cần 8 lượt khi $M=3$, 16 đoạn cần 1 lượt khi $M=25$;
  - tạo đoạn đọc ghi liền nên ít định vị. Lượt trộn đọc xen kẽ, nên mỗi khối một lần định vị (tên hàng "xen kẽ" ở `s02-10`);
  - kết quả 25 752 và 1 848 ms, so với 41 000 ms của cách (a).
- **Khác (a):** không trả một lần định vị cho mỗi bản ghi.
- **Chỗ giúp kể lại:** bộ đếm cộng dồn "24 · 8 → 48 · 32 → 60 · 44" ở `s02-05` và bảng vết `s02-07`.
- **Không rút ra được từ trang chiếu:**
  - `s01-06`: hình ghi "mười hai bản ghi chia 4 khối" với hộp "M = 3 khối". Theo hình này, TẠO-ĐOẠN cho 2 đoạn (3 khối và 1 khối). `s02-05` lại cho 4 đoạn với "mỗi khối một bản ghi". Sinh viên mang hình `s01-06` sang mạch 2 sẽ đếm sai.
  - `s02-10`: dòng "**Mô hình:** $b_b=1$" dùng một ký hiệu mà mạch 3 mới định nghĩa.
  - `s02-08`: "Mỗi lô một lần định vị, kể cả lô liền sau" dùng chữ "lô" của mạch 3. "`ghi_ra=False`" là tên tham số trong mã, sinh viên chưa thấy.

**(d) Khối đệm $b_b$** (`s03-01` … `s03-04`)
- **Ý tưởng:** mỗi lần nạp cả một lô $b_b$ khối liền nhau của một đoạn, nên một lần định vị phục vụ $b_b$ khối.
- **Cái giá:** số đường trộn giảm còn $\lfloor M/b_b\rfloor-1$, nên có thể phải thêm lượt.
- **Các bước:** TRỘN-NHIỀU-ĐƯỜNG giữ nguyên, trừ hai chỗ: nạp khối thay bằng ĐỌC-LÔ, và khối ra gồm $b_b$ khối ghi liền một mạch. SẮP-XẾP-NGOÀI dùng $K$ mới; dòng gọi này nay có trong listing.
- **Vì sao giải được:** với $b_b=5$, cần 2 000 lần truyền và 272 lần định vị, tổng 1 288 ms.
- **Kể lại được đủ.**
  - Câu hỏi `s03-03` và biểu đồ `s03-04` cho thấy hai thành phần đi ngược chiều.
  - Độ lệch giữa 2 768 ms trên trang và 2 728 ms tính theo công thức giải thích được bằng "Giả thiết: đoạn chia hết cho $b_b$" (`s03-02`) cộng nhãn "số đếm" trên hình.

**(e) Chọn thay thế** (`s03-05` … `s03-09`)
- **Ý tưởng:** heap giữ $m$ bản ghi; mỗi lần xuất bản ghi nhỏ nhất rồi đọc một bản ghi thế chỗ. Bản ghi mới nhỏ hơn bản ghi vừa xuất thì để dành cho đoạn sau.
- **Các bước:** *xuất* đỉnh heap; đọc $y$; *nhận* $y$ vào heap hay *để dành*; heap rỗng thì *mở đoạn mới* từ phần để dành.
- **Vì sao giải được:** đoạn dài hơn nên ít đoạn, ít lượt hơn:
  - trên ví dụ nhỏ: đoạn dài 6, 4, 2 thay cho bốn đoạn dài 3;
  - $M=3$: 67 đoạn, 7 lượt, 6 000 lần truyền thay cho 6 800.
- **Khác TẠO-ĐOẠN:** đoạn không bị cắt cứng ở $M$ khối. Listing đã ghi chỗ thay trong SẮP-XẾP-NGOÀI.
- **Chỗ giúp kể lại:** dải ba ô "H / E" ở `s03-06`, `s03-07` cho thấy hai ngăn dùng chung $m$ chỗ.
- **Không rút ra được từ trang chiếu:**
  - `s03-09`: vì sao đoạn dài trung bình $2M$. Hình chỉ có "mỗi vòng: 2m", không có nhãn "lớp tuyết = m", trong khi việc trang giao là giải thích hệ số 2.
  - `s03-08`: "(b) đoạn trước đoạn cuối" đọc được thành "đoạn áp chót". Ghi chú viết "mọi đoạn trừ đoạn cuối".
  - `s03-08`: từ "$\lvert H\rvert+\lvert E\rvert=m$" chưa suy ra được "đoạn ≥ m". Thiếu mắt xích "đoạn mở với $\lvert H\rvert=m$, và cả $m$ bản ghi đó ra trong chính đoạn ấy".
  - `s03-08`: hàng (c) có ô lý do để trống, trông như sót.
  - Chi phí "đọc $r$ một lần, ghi đoạn một lần; $O(n_r\log m)$" đã bị cắt khỏi mặt trang (mục 12.18). Vòng rút gọn mất bước độ phức tạp.

**(f) Kết nối theo khối** (`s04-01` … `s04-10`)
- **Ý tưởng:** một lần quét $s$ phục vụ cả một nhóm $M-2$ khối của $r$.
- **Các bước:** nạp nhóm $j$; định vị về đầu $s$; ghép nhóm với từng khối $C_k$ của $s$; sang nhóm kế tiếp.
- **Vì sao giải được:** số lần quét $s$ giảm từ $n_r$ xuống $\ell$ (5 000 xuống 100 khi $M=3$), và cách này vẫn đúng với mọi $\theta$.
- **Khác vòng lặp lồng:** quét $s$ theo nhóm khối, không theo từng bản ghi.
- **Chỗ giúp kể lại:** lưới 6 ô ở `s04-02` và phi ví dụ ở `s04-07` cho thấy vì sao mỗi nhóm phải quét $s$ từ đầu.
- **Kể lại tốt.** Một chỗ nhỏ: `s04-02` ghi "$M=4$" trước khi `s04-03` giới thiệu nhóm $M-2$ khối. Hình đã ghi tên các bản ghi trong $B_1$, $B_2$, nên sinh viên vẫn kiểm được.

**(g) Kết nối dùng chỉ mục** (`s05-01` … `s05-04`)
- **Ý tưởng:** thay việc quét $s$ bằng một lần tra chỉ mục cho mỗi $t_r$.
- **Các bước:** với mỗi $t_r$, *tra* bằng TÌM, TÌM-KHOẢNG hay TRA-BĂM-TĨNH, rồi *ghép* với mọi $t_s$ trả về.
- **Vì sao giải được:** quan hệ ngoài còn 2 bản ghi thì 2 lần tra rẻ hơn quét 400 khối.
- **Không rút ra được từ trang chiếu:**
  - `s05-01`, `s05-04`: vì sao mỗi lần tra đọc "2 khối dữ liệu". Không trang nào ghi "mỗi sinh viên 2 bản ghi đăng ký, nằm ở 2 khối khác nhau"; sinh viên phải tự lấy 10 000 chia 5 000.
  - **Hai số trùng nhau gây nhầm.** Ở `s05-01`, bộ đếm ghi "6 lần đọc, 24,6 ms" cho *hai* lần tra (nút trong ở bộ đệm, mỗi lần đọc 3 khối). Ở `s05-04`, hàng 1 cũng ghi $(4+2)=6$ lần đọc và 24,6 ms, nhưng cho *một* lần tra với đệm rỗng. Sinh viên dễ cho rằng hai trang nói cùng một điều.
  - `s05-04`: dòng "**Trực quan.** … thắng quét khi $n_r\le3$" chỉ đúng khi nút trong ở bộ đệm. Với đệm rỗng, 2 sinh viên đã tốn 49,2 ms, hơn 44 ms. Câu 3 của `s06-05` hỏi đúng trường hợp 3 sinh viên với đệm rỗng, nên sinh viên tin dòng này sẽ trả lời sai.

**(h) Kết nối trộn** (`s05-05` … `s05-09`)
- **Ý tưởng:** hai quan hệ đã sắp thì đi một lượt song song như TRỘN; tại mỗi giá trị, ghép nhóm của $r$ với nhóm $G_s$.
- **Các bước:** *lấy nhóm* của $s$; *bỏ qua* các bản ghi của $r$ nhỏ hơn; *ghép nhóm*. Listing nay có dòng gọi SẮP-XẾP-NGOÀI khi quan hệ chưa sắp.
- **Vì sao giải được:** mỗi quan hệ chỉ đọc một lần, $u_r$ không lùi; đã sắp thì tốn 2 050 ms.
- **Khác theo khối:** không quét lại quan hệ trong, nhưng cần thứ tự và phép so bằng.
- **Không rút ra được từ trang chiếu** (`s05-09`):
  - $r$, $s$ là bảng nào: vai hai bảng đã chuyển xuống ghi chú diễn giả;
  - hàng "sắp, ghi $s$" 1 400 và 1 268: sắp bảng sinh viên với $p=6$ cho 1 300 và 1 168, con số không có trên trang nào.

**(i) Kết nối băm** (`s05-10` … `s05-14`)
- **Ý tưởng:** chia hai quan hệ bằng cùng một hàm $h$ và chỉ ghép $r_i$ với $s_i$.
- **Các bước:**
  1. *Phân hoạch* $s$ rồi $r$ ra đĩa.
  2. Với mỗi $i$: *dựng* bảng băm từ $s_i$ trong bộ nhớ, dùng hàm $h'$ khác $h$.
  3. *Dò* bằng $r_i$, đọc từng khối.
- **Vì sao giải được:** không cần sắp; mỗi khối chỉ được đọc, ghi, rồi đọc lại.
- **Khác kết nối trộn:** chỉ cần các giá trị bằng nhau gặp nhau, không cần thứ tự giữa các giá trị.
- **Chỗ giúp kể lại:** hình `s05-10` nay ghi $h$ và các chữ cái của từng phân hoạch. `s05-14` có trường hợp băm thắng: gấp 100 lần, 42 082 so với 105 208 ms.
- **Không rút ra được từ trang chiếu:**
  - `s05-14`, hàng $M=3$: chữ "đệ quy" chỉ là một thuật ngữ trong ô bảng. Trang không nói phân hoạch đệ quy làm gì, cũng không nói vì sao ra 6 500 lần truyền và 6 000 lần định vị (6 lượt, mỗi lượt đọc ghi cả hai bảng). Đây lại đúng là trường hợp $M=3$ của câu hỏi trung tâm.
  - `s05-10`: nhãn "h: chữ cái mod 3" thiếu chữ "thứ tự". Danh sách chữ cái trong ô giải được chỗ mơ hồ, nhưng vì thế việc "tính $h$ của a, d, m, q" thành việc đọc lại.

**(j) Kết nối băm lai** (`s05-15` … `s05-17`)
- **Ý tưởng:** dùng bộ nhớ còn trống để giữ $s_0$; mỗi bản ghi của $r_0$ dò ngay khi đọc tới.
- **Các bước:** phân hoạch $s$ nhưng giữ $s_0$ trong bảng băm $W_0$; phân hoạch $r$ và dò ngay các bản ghi có $h=0$; các cặp $i\ge1$ đi như kết nối băm.
- **Vì sao giải được:** $r_0$, $s_0$ không ghi ra đĩa, không đọc lại: bớt 13,3% lần truyền.
- **Kể lại được đủ.** Ba dải 25 ô ở `s05-15` ("trống 19", "lô 5", "giữ s₀") và cột $b_b$ ở `s05-17` gỡ hết mâu thuẫn của vòng trước.

### 1.3 Từng công thức chính

| Công thức (trang) | Kể lại từng thành phần | Không rút ra được từ trang chiếu |
|---|---|---|
| $b\,t_T+S\,t_S$ (`s01-08`) | (1) số khối truyền nhân 0,1 ms; (2) số lần đầu đọc di chuyển nhân 4 ms; khối liền nhau dùng chung một lần định vị | — |
| $n_r\,b_s+b_r$ (`s01-10`) | (1) mỗi $t_r$ quét trọn $s$; (2) đọc $r$ một lần | Cột định vị 5 100, 10 400 ($n_r+b_r$) |
| $p=\lceil\log_{M-1}D\rceil$ (`s02-03`) | $D$ là số đoạn sau tạo đoạn; mỗi lượt chia số đoạn cho $M-1$ | — |
| Bảng ĐL 13.10 (`s02-10`) | Tạo đoạn đọc ghi liền: 2 lần định vị mỗi đoạn. Lượt giữa đọc ghi xen kẽ: mỗi khối một lần định vị. Lượt cuối chỉ đọc | Dòng Mô hình "$b_b=1$" dùng ký hiệu chưa học |
| $K=\lfloor M/b_b\rfloor-1$ (`s03-01`) | Số lô vừa bộ nhớ, trừ một lô ra | — |
| MĐ 13.13 (`s03-02`) | (1) tạo đoạn; (2) số lô mỗi lượt, mỗi lô một lần định vị; 200 = 2 000 × 0,1 | — |
| $\bigcup_j\bigcup_k(B_j\bowtie C_k)$ (`s04-02`) | Mỗi cặp bản ghi nằm trong đúng một ô (nhóm, khối); hình cho 6 ô và 35 cặp | "$M=4$" đứng trước khái niệm nhóm $M-2$ |
| $\ell\,b_s+b_r$; $2\ell$ (`s04-08`) | (1) $s$ bị quét $\ell$ lần; (2) $r$ đọc một lần; mỗi nhóm 2 lần định vị | — |
| $b_r(t_T+t_S)+n_r\,c_s$ (`s05-04`) | (1) đọc $r$; (2) mỗi bản ghi ngoài một lần tra; $c_s=(h_i+2)(t_S+t_T)$ | Vì sao "+2"; ngưỡng $n_r\le3$ thiếu điều kiện |
| Kết nối trộn (`s05-09`) | Đã sắp: mỗi khối đọc một lần, mỗi lô một lần định vị | Vai $r$, $s$; hàng 1 400 và 1 268 |
| $\bigcup_i(r_i\bowtie s_i)$ (`s05-10`) | Cặp khớp chỉ nằm trong cùng chỉ số $i$; kiểm được trên hình | — |
| Bảng MĐ 13.32 (`s05-13`) | Đọc, ghi phân hoạch, đọc lại; $2n_h$ là khối chưa đầy; điều kiện $\sqrt{b_s b_b}$ | Chữ "tức" bỏ qua bước $n_h\approx b_s/M$ (nhẹ) |
| $3(b_r+b_s)-2(b_{r_0}+b_{s_0})$ (`s05-16`) | $r_0$, $s_0$ không ghi ra, không đọc lại | — |

Ý 2 và ý 3 vẫn còn chỗ "không rút ra được", nên "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa đủ điều kiện lên 9.

---

## 2. Các đề xuất lần trước đã thực hiện đến đâu

| Đề xuất | Trạng thái | Nhận xét |
|---|---|---|
| A1. Hàm $h$ trên hình `s05-10` | Làm tốt | Có nhãn $h$ và chữ cái của từng phân hoạch. Nhãn nên ghi "thứ tự chữ cái mod 3" |
| A2. "cao 4" ở `s01-07` | Làm tốt | Thêm cả "lá: ở bộ đệm" |
| A3. `s05-04` | Một phần | Có công thức $c_s$ trong chú giải và "2 sinh viên ở bộ nhớ". Chưa nói "+2" là gì. Hai lỗi mới: số trùng với `s05-01`, dòng Trực quan phát biểu quá rộng |
| A4. Lưới `s04-02` | Làm tốt hơn đề xuất | Hình lưới 7 × 5 chia 6 ô. Chỉ còn chữ "$M=4$" đứng sớm |
| A5. Chú thích trong `<pre>` | 3/5 | Đã có ở `s03-02`, `s03-05`, `s05-06`. Chưa có ở `s01-10`. Ở `s02-06` chưa có, nhưng tên hàng "xen kẽ" ở `s02-10` bù được phần lớn |
| A6. Băm thắng ngay trong mạch 5 | Làm tốt phần chính | `s05-14` có hai hàng gấp 100 lần và dòng Diễn giải. Bảng năm hàng lẫn nghĩa cột đầu (mục 5, đề xuất 9) |
| A7. $\sqrt{b_s b_b}$ ở `s05-13` | Đã làm | Nằm trong dòng Mô hình |
| A8. Gỡ đáp án lộ | 2/3 | `s02-03` và `s05-10` đã gỡ. **`s05-11` vẫn ghi "$s_i$ cùng bảng băm vừa bộ nhớ"**, và lớp 0 của hình `s05-12` đã chia sẵn ngăn "$W_i$" với "đệm dò" |
| A9. 2 000 lần truyền ở `s03-02` | Đã làm | — |
| A10. Lý do lệch 40 ms ở `s03-04` | Phần lớn | Nhãn "số đếm" cộng dòng Giả thiết ở `s03-02` đủ để suy ra |
| A11. Nguồn các số ở `s05-09` | Chưa làm, lùi thêm | Gộp thành "sắp, ghi $r$", và vai $r$, $s$ đã xuống ghi chú diễn giả |
| A12. `s05-15` | Làm tốt | Hình ba dải 25 ô; `s05-17` ghi $b_b$ ở từng hàng |
| B13. `s06-03` trả lời đúng dạng câu hỏi | Một phần | Tiêu đề mang câu hỏi; hình có nhãn "3 lần", "ℓ + 1 lần". Thang sắp chỉ ghi ms; phép kết nối dùng $M=20$ |
| B14. Luận đề | Điều phối viên bác (N0-1) | Giữ quyết định. Chỗ vênh với $M=3$ nên gỡ ở `s06-03` (mục 5, đề xuất 13) |
| B15. Nhắc lại ở `s04-01` | Đã làm | — |
| B16. Vai trò trong hệ thống thật | 1/3 | `s04-06` có MySQL `join_buffer_size` và đã bỏ mục `vet`. `s03-02` (NX 13.17) và `s05-16` (NX 13.36) chưa có |
| B17. Cột "Chọn khi" ở `s06-02` | Chờ tác giả (N6-7) | — |
| B18. Bài tập cuối mạch 3 | Chưa làm | Mạch 3 vẫn không có bài tập trên mặt trang |
| B19. Bẫy viết bằng lời | Một phần | `s04-06` tốt. `s02-08` còn "`ghi_ra=False`", thêm chữ "lô" đứng sớm |
| B20. Sửa chỗ không khớp | Phần lớn | Còn sót vài chỗ và phát sinh chỗ mới (mục 3.4) |
| Hình xe ủi có nhãn $m$ | Chưa làm | Chỗ "không rút ra được" rõ nhất của mạch 3 |
| Bản đồ mạch 5 (tùy chọn) | Chưa làm | Sợi chỉ $g(A)$ của `s04-01` không được gọi lại ở mạch 5 |

**Đánh giá chung:** v4 làm tốt các sửa đổi cần một hình hay một dòng gọi trong listing. Bù lại, việc cắt để giữ trần 40 đã làm mất ba thứ vòng trước khen là đã có: số 58 ms (`s01-10`), dòng chi phí của chọn thay thế (`s03-08`), vai $r$, $s$ (`s05-09`).

**Lý do bác N1-6 sai về sự kiện.** Mục 12.19 ghi lý do bác N1-6 là "§1 của ghi chú không có [bộ tối ưu]". Gạch đầu dòng đầu tiên của danh sách ứng dụng kết nối ở ghi chú §1.3 viết: "bộ thực thi truy vấn chọn cho mỗi phép kết nối một thuật toán theo chi phí ước lượng bằng số lần truyền khối và số lần định vị (Silberschatz và cộng sự 2019, §15.1–15.2)". Điều phối viên nên xem lại quyết định này.

---

## 3. Mạch truyện toàn bài

### 3.1 Thứ tự các mạch

Thứ tự 1 → 7 vẫn hợp lý:
- sắp xếp đứng trước kết nối, vì kết nối trộn gọi SẮP-XẾP-NGOÀI;
- thuật toán chính đứng trước cải tiến;
- recitation đứng sau Tổng kết.

`s04-01` nay mở bằng "Nhắc lại", nên chỗ hẫng 55 phút giữa `s01-09` và mạch 4 đã được nối.

Mạch 5 còn thiếu sợi chỉ chung. Hàng 3 của `s04-01` ("chỉ cặp cùng $g(A)$ khớp, với mọi hàm $g$") là chìa khóa của cả ba cải tiến:
- dùng chỉ mục: $g$ là phép tra;
- kết nối trộn: $g$ là thứ tự sắp;
- kết nối băm: $g=h$.

Mặt trang mạch 5 không gọi lại ý này lần nào. Trang tiêu đề `s05-00` hứa "bốn cách, mỗi cách thắng kết nối theo khối trong một trường hợp", nhưng chỉ nêu ba trường hợp. Kết nối băm lai không thắng kết nối theo khối ở bảng nào: `s05-17` cho 3 762 ms so với 250 ms.

### 3.2 Câu hỏi và đầu ra của từng mạch

| Mạch | Câu hỏi | Vấn đề còn lại |
|---|---|---|
| 1 | `s01-07`: mấy lần định vị | Tốt; phương án "4" nay bắt được hiểu nhầm. Đầu ra trong bảng mạch còn ghi "58 ms", số đã rời mặt trang |
| 2 | `s02-05`: bốn đoạn, $K=2$, mấy lượt | Dòng $D=4$, $p=2$ đã rời `s02-03`. Còn hai chỗ: `s02-02` ghi "4 đoạn thành 2" (gợi ý mạnh); fragment 2–3 hiện "Lượt 1", "Lượt cuối" trước fragment "Lời giải". Nên để sinh viên trả lời ngay sau fragment 1 |
| 3 | `s03-03`: $b_b=2$ nhanh hay chậm | Tốt |
| 4 | `s04-09`: chọn quan hệ ngoài | Tốt |
| 5 | `s05-12`: phân hoạch nào phải vừa bộ nhớ | **Đáp án vẫn lộ:** dòng Giả thiết ở `s05-11` và lớp 0 của hình `s05-12`. "Việc của sinh viên" ở `s05-11` cũng chính là câu hỏi này |
| 6 | `s06-05`: ba câu tự kiểm tra | Câu 3 ngược với dòng Trực quan của `s05-04` (xem 1.2 g) |
| 7 | Bài tập 13.7–13.9 | Tốt |

Đầu ra trong bảng mạch (`storyboard-chung.md` §1) cần cập nhật:
- hàng 1: bỏ "58 ms", hoặc đưa số này trở lại mặt trang;
- hàng 3: thêm "7 lượt, 6 000 lần truyền với $M=3$";
- hàng 5: thêm "gấp 100 lần: 42 082 so với 105 208 ms". Đây là đầu ra mới quan trọng nhất của mạch 5.

### 3.3 Liên kết giữa các mạch

- **1 → 2, 2 → 3, 4 → 5:** khép trên mặt trang (`s02-01` hàng 1; `s03-01` và `s03-05` mở bằng số; `s05-01`, `s05-05` mở bằng giới hạn có số).
- **3 → 4:** câu "sắp xong với 1 288 ms" chỉ đúng với $M=25$. Kết quả của $M=3$ (7 lượt, 6 000 lần truyền, `s03-09`) nên vào liên kết này, vì câu hỏi trung tâm hỏi cả $M=3$.
- **5 → 6:** đã khép. Ví dụ 13.18 và $\sqrt{b_s b_b}$ nay nằm trong mạch 5, `s06-03` chỉ nhắc lại.
- **Câu hỏi trung tâm và câu trả lời:**
  - `s01-05` hỏi về $M=3$ và $M=25$, tính bằng "lần đọc ghi";
  - `s06-03` trả lời phép kết nối bằng ô "bảng mẫu, $M=20$", tính bằng ms; thang sắp chỉ ghi ms;
  - sinh viên không thấy câu trả lời cho đúng cặp $M$ đã hỏi. Đề xuất 13 sửa chỗ này mà không tăng số đếm.

### 3.4 Chỗ kế hoạch không khớp mặt trang

**Bài tập 13.3:** đoạn giới thiệu mạch 3 (`storyboard-cac-mach.md`) vẫn ghi "Bài tập 13.3 một dòng ở `s03-09`", trong khi mục 0 điểm 9 và `s03-09` ghi 13.3 chỉ ở bảng "Bài tập về nhà".

**Con trỏ "Dữ kiện kế thừa" đã cũ:**
- `s02-05` ghi "$D=4$, $p=2$ (`s02-03`)", nhưng v4 đã bỏ dòng này khỏi `s02-03`;
- `s05-04` ghi "2 lượt đăng ký mỗi sinh viên (`s01-05`)", nhưng mặt trang `s01-05` không có câu này;
- `s05-10` ghi "MĐ 13.19 (ghi chú diễn giả `s04-01`)", trong khi hàng 3 của `s04-01` đã đưa ý này lên mặt trang.

**Mục "Quyết định" mâu thuẫn mặt trang:**
- `s04-01` ghi "MĐ 13.19 chỉ ở ghi chú diễn giả", nhưng hàng 3 đã ở trên mặt trang;
- `s01-03` ghi "mục tiêu 5 bỏ 'kích thước, chỉ mục'", nhưng mặt trang vẫn giữ hai từ này;
- mục 7 (bản đồ mục tiêu) diễn đạt mục tiêu 2, 3, 5 khác chữ trên `s01-03`.

**Tên thủ tục của kết nối băm lai:** mục 0 điểm 4, bảng listing ở mục 4 và "Đối tượng trung tâm" của `s05-16` ghi PHÂN-HOẠCH-LAI, đúng tên trong Thuật toán 13.34 của ghi chú. Listing ở `s05-16` lại dùng hai tên PHÂN-HOẠCH-GIỮ-S₀ và PHÂN-HOẠCH-DÒ-R₀, trái quy tắc "tên trùng khối thuật toán của ghi chú". Dòng "DỰNG(sᵢ), DÒ(rᵢ, Wᵢ)" cũng không gán $W_i$.

**Hai chỗ khác:**
- bảng công thức trung tâm (mục 4, hàng `s05-04`) ghi "thắng quét 44 ms khi $n_r\le3$, đệm nút trong", nhưng mặt trang đã bỏ "đệm nút trong";
- mục 0 đánh số 12, 14, 15, 13.

---

## 4. Đối chiếu trình tự NT-DSFA-14 (các chỗ còn lệch)

| Mạch, thuật toán | Bước | Lệch | Trang |
|---|---|---|---|
| 1, bài toán sắp xếp | 2. ví dụ | Ví dụ đầu vào → đầu ra nay có trên hình, nhưng hình sai số khối (4 khối thay vì 12) | `s01-06` |
| 1, cả hai bài toán | 3. ứng dụng | Một bảng chung đặt sau bài toán kết nối (điều phối viên đã giữ). Hàng Spark "gửi bảng nhỏ" không nói thuật toán làm gì; chưa có hàng "bộ thực thi chọn thuật toán theo chi phí" của §1.3 | `s01-11` |
| 1, vòng lặp lồng | 6. mã giả, 8. đánh giá | Listing và công thức không giải thích cột định vị (nhẹ, vì là cách làm thô) | `s01-10` |
| 2, sắp xếp–trộn | 7. cài đặt | Tên tham số mã "`ghi_ra=False`"; chữ "lô" của mạch 3 | `s02-08` |
| 2, sắp xếp–trộn | 8. đánh giá | Dòng Mô hình dùng $b_b$ chưa định nghĩa. Tốt nhất = xấu nhất đã có qua câu "không phụ thuộc thứ tự đầu vào". Chi phí CPU không có vì ghi chú §2 không có (chấp nhận) | `s02-10`, `s02-11` |
| 3, chọn thay thế | độ phức tạp (vòng rút gọn) | Dòng chi phí bị cắt khỏi mặt trang | `s03-08` |
| 3, khối đệm | 3. vai trò trong hệ thống thật | Thiếu NX 13.17 (PostgreSQL đọc trước theo lô); trang có chỗ (23/40) | `s03-02` |
| 3 | 10. bài tập cuối mạch | Không có | `s03-07`, `s03-09` |
| 4, kết nối theo khối | 4. tính chất | "$M=4$" ở trang tính chất đứng trước ý tưởng nhóm $M-2$ khối | `s04-02` |
| 5, kết nối trộn | 6. mã giả | Dòng Đầu vào "đã sắp" mâu thuẫn với dòng đầu listing "nếu chưa sắp" | `s05-06` |
| 5, kết nối băm | 5. ý tưởng | Tiêu đề "Phân hoạch băm" là tên khái niệm, không phải câu ý tưởng như các cụm khác | `s05-10` |
| 5, kết nối băm | 8. đánh giá | Hàng $M=3$ (đệ quy) không giải thích được trên mặt trang | `s05-14` |
| 5, kết nối băm lai | 3. vai trò trong hệ thống thật | Thiếu NX 13.36 (PostgreSQL cài kết nối băm theo kiểu băm lai); trang có chỗ (28/40) | `s05-16` |
| 5, kết nối băm lai | 6. mã giả | Tên thủ tục lệch ghi chú; $W_i$ không được gán | `s05-16` |

**Các phần đúng trình tự:**
- mạch 2 và mạch 4 đủ mười bước, mỗi trang chạy tay đứng ngay sau listing, bộ đếm hiện dần theo lượt bấm;
- bốn vòng rút gọn của mạch 5 đều đi: giới hạn có số → ý tưởng → mã giả → chạy tay (trừ băm lai, có lý do) → chi phí → ví dụ trên bảng mẫu;
- `s04-06` nay có vai trò trong hệ thống thật.

---

## 5. Đề xuất, theo thứ tự ưu tiên

### A. Để sinh viên tự kể lại được

1. **`s01-06`: sửa hình `sap-xep-vao-ra-slide.svg`.**
   - Cột "đầu vào" là 12 ô, mỗi ô một bản ghi (một khối).
   - Hộp giữa ghi "M = 3 khối"; khung nhạt bao 3 ô đầu, nhãn "vừa bộ nhớ".
   - Bỏ chữ "chia 4 khối" khỏi đặc tả hình.

   Khi đó hình khớp với "$M=3$, mỗi khối một bản ghi" ở `s02-05`.
2. **`s02-10`:** đổi dòng Mô hình thành "**Mô hình:** mỗi đoạn một khối đệm; bỏ lần ghi cuối." Số chữ gần như không đổi.
3. **`s02-08`:** viết lại hai mục:
   - "Lượt cuối chuyển thẳng ra, không ghi đĩa.";
   - "Đọc xen kẽ: mỗi khối một lần định vị, kể cả khối liền sau."
4. **`s01-10`:** thêm hai chú thích trong `<pre>` (không tính vào số đếm):
   - "▷ 1 lần định vị: đầu đọc vừa rời s" ở dòng "với mỗi khối của r";
   - "▷ 1 lần định vị mỗi lần quét" ở dòng "quét s từ khối đầu".

   Khi đó sinh viên tự ra 5 100 = 5 000 + 100.
5. **`s05-11`:** đổi dòng Giả thiết thành "$(n_h+1)\,b_b\le M$; không tràn." Phần "$s_i$ … vừa bộ nhớ" chuyển vào "**Lời giải:**" của `s05-12`. "Việc của sinh viên" của `s05-11` đổi thành "chỉ ra dòng nào đọc $s_i$ trọn, dòng nào đọc $r_i$ từng khối".
6. **`s05-12`:** ở lớp 0, hộp "bộ nhớ" để trống, chưa chia ngăn. Lớp 1 mới hiện ngăn "$W_0$" đầy và khối "đệm dò" một ô với f7 đi qua. Khi sinh viên trả lời, hình chưa cho sẵn đáp án.
7. **`s05-04` và `s05-01`:**
   - dòng Trực quan đổi thành "Mỗi bản ghi ngoài một lần tra; nút trong ở bộ đệm: thắng quét khi $n_r\le3$.";
   - ô hàng 1 viết "$(4\ \text{nút}+2\ \text{khối})\cdot4{,}1$", ô hàng 2 viết "$(\text{lá}+2\ \text{khối})\cdot4{,}1$" (KaTeX trong ô);
   - bộ đếm hình `s05-01` đổi thành "2 × 3 lần đọc" và "2 × 12,3 ms", để không trùng với hàng 1 của `s05-04`.
8. **`s05-09`** (trang đang 40/40; mọi thay đổi dưới đây nằm trong công thức hiển thị hay số trong ô):
   - dòng hiển thị viết "$b_r=400,\ b_s=100:\ 500\cdot0{,}1+500\cdot4=2\,050$ ms", sinh viên biết ngay $r$ là bảng đăng ký học;
   - ô bảng ghi nguồn: "$6\,800+400$", "$6\,268+400$", "$1\,300+100$", "$1\,168+100$";
   - nhãn hàng "sắp, ghi $s$" thêm "$p=6$".
9. **`s05-14`:** tổ chức lại bảng thành hai khối, cột đầu là "Dữ liệu, $M$", cột hai là "Thuật toán":
   - hàng "bảng mẫu, 20": băm / theo khối;
   - hàng "bảng mẫu, 3": băm, cột $n_h$ ghi "đệ quy, 6 lượt";
   - hàng "gấp 100, 400": băm / theo khối.

   Dưới bảng thêm dòng hiển thị $M=3:\ 2\cdot500\cdot6+500=6\,500$ (công thức hiển thị không tính vào số đếm).
10. **`s03-08`:**
    - hàng (b) viết "mọi đoạn trừ đoạn cuối: ít nhất $m$" | "đoạn mở với $\lvert H\rvert=m$; $\lvert H\rvert+\lvert E\rvert=m$";
    - ô (c) điền "không bao giờ để dành";
    - chi phí trả lại dạng chú thích trong `<pre>` của `s03-05`: "▷ đọc r, ghi đoạn một lần; O(log m) mỗi lần xuất".
11. **`s04-02`:** đổi "$M=4$: 6 ô chia 35 cặp" thành "2 nhóm × 3 khối: 6 ô, 35 cặp; 5 cặp khớp."

### B. Mạch truyện và trình tự

12. **Bài tập cuối mạch 3:** thêm một dòng ở `s03-07` (18/30): "**Câu hỏi (Bài tập 13.3):** chạy CHỌN-THAY-THẾ, $m=3$, trên dữ liệu Bài tập 13.2." Sửa đoạn giới thiệu mạch 3 cho khớp.
13. **`s06-03`: trả lời đúng câu hỏi trung tâm**, không tăng chữ trên trang. Xem hình đề xuất ở mục C. Nếu trang còn chỗ, thêm dòng "**Kết luận:** vài lần khi $M$ đủ lớn; đếm cả lần định vị." Dòng này gỡ chỗ vênh giữa luận đề ở bìa và kết quả $M=3$ mà không đụng vào luận đề điều phối viên đã giữ.
14. **Vai trò trong hệ thống thật:**
    - `s03-02`: "**Nhận xét.** PostgreSQL đọc trước mỗi đoạn một lô liền, đúng vai $b_b$." (NX 13.17)
    - `s05-16`: "**Nhận xét.** PostgreSQL cài kết nối băm theo kiểu băm lai: đợt đầu ở lại bộ nhớ." (NX 13.36)
    - `s01-11`: thay hàng Spark bằng "bộ thực thi truy vấn | chọn thuật toán kết nối | theo số lần truyền, định vị" (ghi chú §1.3). Hàng này cho sinh viên biết vì sao cả bài đếm hai đại lượng.
15. **Sợi chỉ $g(A)$ trong mạch 5:**
    - chú giải `s05-10` viết "(1) chỉ cặp cùng $i$; $g=h$ của `s04-01`";
    - tiêu đề `s05-10` đổi thành câu ý tưởng, ví dụ "Chia hai quan hệ bằng cùng hàm băm".
16. **`s05-00`:** sửa câu dẫn cho khớp nội dung, ví dụ "Ba cách thắng kết nối theo khối khi có chỉ mục, đã sắp, hay hai quan hệ lớn; băm lai bớt đọc ghi của băm." Cần đếm lại để câu không quá 25 âm tiết.
17. **`s05-06`:** dòng Đầu vào đổi thành "$r$, $s$ theo $A$ (sắp trước nếu chưa); $r.A=s.A$".
18. **`s05-16`:** đổi tên thủ tục về PHÂN-HOẠCH-LAI($s$) và PHÂN-HOẠCH-LAI($r$, $W_0$) như ghi chú; dòng vòng lặp ghi "$W_i\leftarrow$ DỰNG($s_i$); DÒ($r_i$, $W_i$)".
19. **`storyboard-chung.md`:**
    - bảng mạch: hàng 1 bỏ "58 ms"; hàng 3 thêm "7 lượt"; hàng 5 thêm "42 082 so với 105 208 ms";
    - liên kết 3 → 4 thêm kết quả của $M=3$;
    - mục 4, hàng `s05-04`: khớp với dòng Trực quan mới;
    - mục 0: đánh số lại;
    - sửa các chỗ ở mục 3.4.
20. **`s01-02`:** dòng Ký hiệu thêm "$f_r$ bản ghi mỗi khối", vì `s03-05` dùng $m=Mf_r$.

### C. Hình đề xuất

- **Xe ủi tuyết có nhãn $m$** (`s03-09`, sửa `xe-ui-tuyet-slide.svg`). Giữ vòng tròn, thêm một dải duỗi thẳng bên dưới:
  - tam giác cao dần từ 0 (ngay sau xe) tới đỉnh (ngay trước xe), nhãn "tuyết: m";
  - hình chữ nhật viền đứt cùng đáy, cùng chiều cao, nhãn "mỗi vòng: 2m";
  - chú thích "nêm = nửa".

  Mọi nhãn đều ≤ 5 âm tiết. Sinh viên tự suy ra được hệ số 2, đúng việc trang giao.
- **`chon-ket-noi-slide.svg`** (`s06-03`):
  - **Dải trên (thang sắp):** giữ bốn thanh 41 000, 25 752, 1 848, 1 288 ms; thêm nhãn số lần mỗi khối được truyền ($2p+1$): "M = 3" → "17 lần", "M = 25" → "3 lần", "lô 5" → "5 lần"; thanh "qua chỉ mục" ghi "1 lần/bản ghi".
  - **Dải dưới:** đổi ô "bảng mẫu, M = 20" thành hai ô khớp với câu hỏi ở `s01-05`, rồi giữ ô "gấp 100, M = 400". Bỏ ô "gấp 100, M = 200" để vẫn còn ba ô.
    - "bảng mẫu, M = 3": theo khối 4 010 + 800 = 4 810 ms, nhãn "100 lần"; băm 650 + 24 000 = 24 650 ms, nhãn "13 lần". Số lấy từ Ví dụ 13.10 và Nhận xét 13.33.
    - "bảng mẫu, M = 25": theo khối 210 + 40 = 250 ms, nhãn "5 lần"; băm 151,6 + 864 = 1 015,6 ms, nhãn "3 lần". Số lấy từ Ví dụ 13.16 và 13.17.
  - **Định dạng:** mỗi thanh chồng hai phần "truyền" (`term-a`) và "định vị" (`term-b`); thanh thắng viền đậm.
- **`s05-12`, lớp 0:** hộp "bộ nhớ" để trống, chưa chia ngăn; lớp 1 mới hiện "$W_0$" và "đệm dò" một ô (đề xuất 6).
- **`s05-01`:** bộ đếm đổi thành "2 × 3 lần đọc", "2 × 12,3 ms" (đề xuất 7).

---

## 6. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-toan-bai-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét storyboard Bài 13, bản sau chỉnh sửa: mạch truyện toàn bài

Mã trang ghi dạng `sKK-mm` (đầy đủ là `lec13-sKK-mm`).

**Kết luận chính.** Bản này sửa được phần lớn lỗ hổng mà nhận xét lần trước nêu:

- dữ kiện hai bảng mẫu đã lên `s01-05`;
- hai số 58 ms và 2 050 ms đã lên mặt trang;
- lợi ích "7 lượt thay cho 8" của chọn thay thế đã lên `s03-09`;
- mạch 2 đã đổi thứ tự, mỗi trang chạy tay đứng ngay sau listing của nó;
- `s05-14` đã có hàng kết nối theo khối và câu diễn giải đúng: kết nối băm truyền ít khối hơn nhưng định vị nhiều lần hơn.

Chỉ đọc mặt trang, sinh viên giờ đã kể lại được ý tưởng và các bước của cả mười cách làm. Còn bốn nhóm lỗ hổng:

1. **Thiếu dữ kiện mà ví dụ cần:** hàm băm $h$ (`s05-10`), chiều cao $h_i=4$ (`s01-07`, `s05-04`), cách chia khối của ví dụ nhỏ (`s04-02`), nhãn "lớp tuyết = $m$" (`s03-09`).
2. **Hai câu hỏi của mạch bị lộ đáp án trước khi hỏi:**
   - đáp án câu hỏi ở `s02-05` đã in sẵn ở `s02-03`;
   - đáp án câu hỏi ở `s05-12` đã có ở hình `s05-10` và dòng "Giả thiết" của `s05-11`.
3. **Mạch 5 không giữ lời hứa.** Trang tiêu đề `s05-00` nói "mỗi cách thắng kết nối theo khối trong một trường hợp". Nhưng mọi bảng trên mặt trang mạch 5 đều cho kết nối băm thua. Trường hợp kết nối băm thắng và điều kiện $M$ cỡ $\sqrt{b_s b_b}$ chỉ xuất hiện lần đầu ở Tổng kết (`s06-02`, `s06-03`).
4. **Chưa trả lời đúng câu hỏi trung tâm.**
   - `s06-03` vẫn trả lời bằng ms và chỉ cho $M=25$, trong khi câu hỏi hỏi số lần đọc ghi.
   - Với $M=3$, kết quả của bài đi ngược luận đề ở bìa.

---

## 1. Kể lại như sinh viên

*(Chỉ dùng mục "Mặt trang" và hình dự kiến.)*

### 1.1 Ý đồ của bài

Có bảng sinh viên 100 khối và bảng đăng ký học 400 khối, nhưng bộ nhớ chỉ có 3 hay 25 khối (`s01-05`). Câu hỏi: sắp một bảng hay ghép hai bảng theo `ID` thì phải đọc ghi đĩa bao nhiêu lần?

Hai cách làm thẳng đều rất đắt:
- đọc theo thứ tự lá của chỉ mục tốn 41 000 ms, so với 44 ms của một lượt quét, vì mỗi bản ghi tốn một lần định vị (`s01-08`);
- vòng lặp lồng tốn 220 410 ms, vì quét lại bảng trong 5 000 lần (`s01-10`).

Bài đi theo hai nhánh:
- **Sắp xếp:** sắp xếp–trộn (25 752 ms với $M=3$, 1 848 ms với $M=25$), rồi hai cải tiến: khối đệm (1 288 ms) và chọn thay thế (7 lượt thay cho 8).
- **Kết nối:** kết nối theo khối (4 810 ms với $M=3$, 298 ms với $M=20$), rồi bốn cách cần thêm một điều kiện: có chỉ mục, đã sắp, hay phép so bằng.

Tổng kết là bảng chọn thuật toán.

→ Kể lại được. Chỉ còn một chỗ yếu: `s01-11` nêu tên hệ thống nhưng chưa nói vai trò của thuật toán ("gửi bảng nhỏ" là khái niệm phân tán chưa học).

### 1.2 Từng thuật toán

**(a) Sắp qua chỉ mục** (`s01-07`, `s01-08`)
- Ý tưởng: đi theo lá B+-Tree để lấy bản ghi theo thứ tự.
- Các bước: lần lượt theo từng con trỏ ở lá, mỗi con trỏ đọc khối chứa bản ghi đó.
- Vì sao đắt: lá kề nhau trỏ tới các khối rải rác, nên 10 000 bản ghi tốn 10 000 lần định vị.
- **Không rút ra được từ trang chiếu** (`s01-07`): phương án "4" nhằm bắt lỗi lẫn với chiều cao $h_i$, nhưng trang và hình không ghi $h_i=4$. Với sinh viên, phương án này chỉ là một số ngẫu nhiên.

**(b) Vòng lặp lồng** (`s01-10`)
- Ý tưởng: mỗi bản ghi của quan hệ ngoài quét cả quan hệ trong.
- Các bước: với mỗi bản ghi của $r$, quét $s$ từ đầu, cặp nào thỏa $\theta$ thì xuất.
- Kể lại được, có cả trường hợp tốt nhất 58 ms.
- **Không rút ra được từ trang chiếu** (`s01-10`): vì sao có 5 100 lần định vị (5 000 lần quét lại $s$ cộng 100 lần định vị lại về $r$). Listing không ghi lần định vị khi quay lại $r$.

**(c) Sắp xếp–trộn ngoài bộ nhớ** (`s02-01` … `s02-11`)
- Ý tưởng: tạo các đoạn đã sắp dài $M$ khối, rồi trộn $M-1$ đoạn một lúc qua vài lượt.
- Các bước:
  1. đọc $M$ khối, sắp trong bộ nhớ, ghi ra thành một đoạn liền; lặp tới hết bảng;
  2. còn hơn $K$ đoạn thì trộn từng nhóm $K$ đoạn bằng heap giữ bản ghi đầu mỗi đoạn, ghi đoạn mới ra đĩa;
  3. lượt cuối trộn và chuyển thẳng kết quả đi, không ghi ra đĩa.
- Vì sao giải được: mọi lần đọc ghi đi theo dãy khối liền nhau; số lượt tăng theo logarit.
- Khác (a): không tốn một lần định vị cho mỗi bản ghi.
- Kể lại tốt nhờ `s02-05` (bộ đếm cộng dồn "24 · 8" → "60 · 44") và `s02-07`. Lý do của Mệnh đề 13.6 nay đã có ở `s02-06`.
- **Không rút ra được từ trang chiếu** (`s02-10`): vì sao lượt trộn tốn $2b_r$ lần định vị, tức mỗi khối một lần. Trang chỉ ghi điều này như giả thiết ("**Mô hình:** mỗi khối một lần định vị"). Lý do thật là đầu đọc nhảy qua lại giữa $K$ đoạn vào và đoạn ra, nhưng trang không nói.

**(d) Khối đệm $b_b$** (`s03-01` … `s03-04`)
- Ý tưởng: mỗi lần nạp một lô $b_b$ khối liền nhau, nên một lần định vị phục vụ $b_b$ khối.
- Cái giá: số đường trộn giảm còn $\lfloor M/b_b\rfloor-1$, nên có thể phải thêm lượt.
- Kể lại được; câu hỏi `s03-03` và hình `s03-04` cho thấy rõ hai thành phần đi ngược chiều.
- **Không rút ra được từ trang chiếu:**
  - `s03-02`: số 200 trong "$200+272\cdot4$" không có nguồn trên trang (200 = 2 000 lần truyền × 0,1 ms).
  - `s03-02`: listing không ghi $K\leftarrow\lfloor M/b_b\rfloor-1$ trong SẮP-XẾP-NGOÀI.
  - `s03-04`: tự tính bằng công thức thì $b_b=2$ cho 2 728 ms, nhưng trang ghi 2 768 ms. Nhãn "số đếm" không nói lý do (đoạn 25 khối không chia hết cho 2). Nếu phần trong ngoặc ở mô tả hình chỉ viết cho người dựng, sinh viên không thấy nó.

**(e) Chọn thay thế** (`s03-05` … `s03-09`)
- Ý tưởng: heap giữ $m$ bản ghi; mỗi lần xuất bản ghi nhỏ nhất rồi đọc một bản ghi thế chỗ. Bản ghi mới nhỏ hơn bản ghi vừa xuất thì để dành cho đoạn sau.
- Các bước: xuất đỉnh heap; đọc $y$; nhận $y$ vào heap hay để dành; heap rỗng thì mở đoạn mới từ phần để dành.
- Vì sao giải được: đoạn dài khoảng $2M$, nên ít đoạn hơn. Với $M=3$ còn 7 lượt thay cho 8, 6 000 thay cho 6 800 lần truyền (`s03-09`).
- Khác TẠO-ĐOẠN: đoạn không bị cắt cứng ở $M$ khối. Chi phí $O(n_r\log m)$ phép so, đọc và ghi mỗi khối một lần (`s03-08`).
- **Không rút ra được từ trang chiếu:**
  - `s03-05`: thủ tục này thay TẠO-ĐOẠN ở đâu trong SẮP-XẾP-NGOÀI.
  - `s03-09`: vì sao trung bình là $2M$. Hình chỉ có "mỗi vòng: 2m", không có nhãn "lớp tuyết trên đường = $m$". Trong khi đó, việc của sinh viên ở trang này lại là giải thích đúng hệ số 2.

**(f) Kết nối theo khối** (`s04-01` … `s04-10`)
- Ý tưởng: một lần quét $s$ phục vụ cả nhóm $M-2$ khối của $r$.
- Các bước: nạp nhóm $j$; định vị về đầu $s$; ghép nhóm với từng khối của $s$; sang nhóm kế.
- Vì sao giải được: số lần quét $s$ giảm từ $n_r$ xuống $\ell$, và vẫn đúng với mọi $\theta$. Phi ví dụ ở `s04-07` cho thấy vì sao mỗi nhóm phải quét $s$ từ đầu.
- Kể lại tốt; `s04-10` nay có đủ cột lần truyền và lần định vị.
- **Không rút ra được từ trang chiếu:**
  - `s04-02`: "6 tập chứa 35 cặp" sinh ra thế nào. Phải biết 2 nhóm × 3 khối, mà cách xếp mỗi khối 2 bản ghi chỉ có ở `s04-05`; $\ell=2$, $b_s=3$ đã bị chuyển xuống ghi chú diễn giả.
  - `s04-01`: bài toán kết nối không được nhắc lại, dù sinh viên gặp nó lần cuối ở `s01-09`, khoảng 55 phút trước.

**(g) Kết nối dùng chỉ mục** (`s05-01` … `s05-04`)
- Ý tưởng: thay việc quét $s$ bằng một lần tra chỉ mục cho mỗi $t_r$.
- Kể lại được nhờ hình và bảng vết; trang đã ghi ngưỡng thắng "$n_r\le3$".
- **Không rút ra được từ trang chiếu** (`s05-04`):
  - $h_i=4$: mục "Dữ kiện kế thừa" ghi lấy từ `s01-02`, nhưng mặt trang `s01-02` không có số này;
  - vì sao cộng 2 (mỗi sinh viên 2 lượt đăng ký, nằm ở 2 khối khác nhau vì chỉ mục không phân cụm);
  - vì sao hàng 2 là $3\cdot4{,}1$ (lá cộng 2 khối);
  - vì sao hàng 2 không cộng số hạng (1) ($r$ đã ở bộ nhớ).

**(h) Kết nối trộn** (`s05-05` … `s05-09`)
- Ý tưởng: hai quan hệ đã sắp thì đi một lượt song song như TRỘN, mỗi giá trị ghép nhóm của $r$ với nhóm $G_s$.
- Kể lại được. Trường hợp đã sắp (2 050 ms) nay có trên trang, nhưng sinh viên phải tự lật về `s04-10` để thấy nó thắng 4 810 ms; dòng "đã sắp thắng theo khối" đã bị cắt xuống ghi chú diễn giả.
- **Không rút ra được từ trang chiếu:**
  - `s05-09`: hai hàng 1 400 và 1 268 (sắp bảng sinh viên với $p=6$, cộng lần ghi);
  - `s05-06`: listing không gọi SẮP-XẾP-NGOÀI khi quan hệ chưa sắp.

**(i) Kết nối băm** (`s05-10` … `s05-14`)
- Ý tưởng: chia hai quan hệ bằng cùng hàm $h$, chỉ ghép $r_i$ với $s_i$.
- Các bước: phân hoạch $s$ rồi $r$ ra đĩa; với mỗi $i$, dựng bảng băm từ $s_i$ rồi dò bằng $r_i$.
- Vì sao giải được: không cần sắp, mỗi khối chỉ được đọc, ghi, đọc lại. `s05-11` đã giải thích vì sao cần $h'\ne h$.
- **Không rút ra được từ trang chiếu:**
  - `s05-10`, `s05-12`: **hàm $h$.** Việc của sinh viên ở `s05-10` là "tính $h$ của a, d, m, q", nhưng trang không cho $h$.
  - Mạch 5: điều kiện $M$ cỡ $\sqrt{b_s b_b}$ không có trên trang nào của mạch.
  - Mạch 5: **trường hợp kết nối băm thắng.** Ba bảng (`s05-14` hàng $M=3$ và hàng $M=20$, `s05-17`) đều cho kết nối băm thua.

**(j) Kết nối băm lai** (`s05-15` … `s05-17`)
- Ý tưởng: dùng bộ nhớ dư giữ $s_0$; $r_0$ dò ngay khi đọc.
- Kể lại được; nguồn của 80 và 20 nay có ở `s05-16`.
- **Không rút ra được từ trang chiếu** (`s05-15`):
  - dòng chữ ghi "trống 19", còn hình ghi "s₀: 20 khối". Trang thiếu bước "băm lai bỏ lô ra của phân hoạch 0";
  - mốc so sánh 4 190 ms là kết nối băm với $b_b=1$, trong khi trang liền trước vừa cho kết nối băm $M=25$ chỉ tốn 1 015,6 ms. Trang không nói phép so dùng cùng $b_b=1$.

### 1.3 Từng công thức chính

| Công thức (trang) | Kể lại từng thành phần | Không rút ra được từ trang chiếu |
|---|---|---|
| $b\,t_T+S\,t_S$ (`s01-08`) | (1) số khối đọc ghi nhân 0,1 ms; (2) số lần đầu đọc di chuyển nhân 4 ms. Khối liền nhau dùng chung một lần định vị | — |
| $p=\lceil\log_{M-1}D\rceil$ (`s02-03`) | $D$ là số đoạn sau bước tạo đoạn; mỗi lượt chia số đoạn cho $M-1$ | — |
| Bảng chi phí ĐL 13.10 (`s02-10`) | Tạo đoạn đọc và ghi mọi khối, mỗi đoạn 2 lần định vị. Mỗi lượt giữa đọc và ghi mọi khối; lượt cuối chỉ đọc | Vì sao lượt trộn tốn một lần định vị cho mỗi khối |
| $K=\lfloor M/b_b\rfloor-1$ (`s03-01`) | Số lô vừa bộ nhớ, trừ một lô ra | — |
| MĐ 13.13 (`s03-02`) | (1) tạo đoạn; (2) số lô mỗi lượt, mỗi lô một lần định vị | Số 200; độ lệch 2 728 so với 2 768 |
| $\bigcup_j\bigcup_k(B_j\bowtie C_k)$ (`s04-02`) | Mỗi cặp bản ghi nằm trong đúng một ô (nhóm, khối) | 6 tập = 2 nhóm × 3 khối |
| $\ell b_s+b_r$; $2\ell$ (`s04-08`) | (1) $s$ bị quét $\ell$ lần; (2) $r$ đọc một lần; mỗi nhóm 2 lần định vị, khớp hai chú thích ▷ của listing; có hàng tốt nhất | — |
| $b_r(t_T+t_S)+n_r c_s$ (`s05-04`) | (1) đọc $r$; (2) mỗi bản ghi ngoài một lần tra | Cấu tạo $(h_i+2)$; hàng 2 |
| Chi phí kết nối trộn (`s05-09`) | Đã sắp: mỗi khối đọc một lần, mỗi lô một lần định vị | Hàng 1 400 và 1 268 |
| $\bigcup_i(r_i\bowtie s_i)$ (`s05-10`) | Cặp khớp chỉ nằm trong cùng chỉ số $i$ | Ví dụ không kiểm được vì thiếu $h$ |
| Bảng chi phí MĐ 13.32 (`s05-13`) | Đọc, ghi phân hoạch, đọc lại; $2n_h$ là khối chưa đầy | Điều kiện $\sqrt{b_s b_b}$ |
| $3(b_r+b_s)-2(b_{r_0}+b_{s_0})$ (`s05-16`) | $r_0$, $s_0$ không ghi ra rồi đọc lại | — |

Ý 2 và ý 3 của mục Kể lại vẫn còn chỗ "không rút ra được", nên "Ý đồ", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa đạt 9.

---

## 2. Các đề xuất lần trước đã thực hiện đến đâu

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| A1. Thẻ hai bảng mẫu | Làm một phần, tốt | `s01-05` có bảng `Bảng | Bản ghi | Mỗi khối | Khối`; `s01-07` ghi "10 000 bản ghi, 400 khối theo thứ tự chèn". Còn thiếu $h_i=4$ và "không phân cụm, 2 lượt mỗi sinh viên", nên `s01-07` và `s05-04` vẫn hổng |
| A2. Quy tắc đếm lần định vị | Một phần | `s01-06` ("một dãy khối liền nhau: một lần định vị") và `s02-10` nêu quy tắc, nhưng không nêu lý do. Hình đầu đọc bị bác |
| A3. Lý do của MĐ 13.6; VUN-HEAP ở `s01-02` | Đã làm tốt | Lý do một dòng ở `s02-06`; ba tên thủ tục heap ở `s01-02` |
| A4. Số của $b_b$ ở `s03-02`, `s03-04` | Một phần | Có $K=4$, $p=2$, $S=272$, dòng "Giả thiết: chia hết", nhãn "số đếm". Còn thiếu 2 000 lần truyền và lý do lệch 40 ms |
| A5. Chọn thay thế: lợi ích, chi phí, chỗ gọi | Phần lớn | Lợi ích lên `s03-09`; chi phí $O(n_r\log m)$ lên `s03-08`. Chưa ghi chỗ thay TẠO-ĐOẠN |
| A6. Lưới ở `s04-02` | Chưa làm, đi ngược hướng | $\ell=2$, $b_s=3$ bị chuyển xuống ghi chú diễn giả |
| A7. `s05-04` | Một phần | Có công thức $c_s$ và ngưỡng $n_r\le3$. Chưa có ý nghĩa của "4 + 2" và "3", chưa nói "$r$ đã ở bộ nhớ" |
| A8. `s05-06`, `s05-09` | Một phần | Có dạng ký hiệu và 2 050 ms. Listing chưa gọi SẮP-XẾP-NGOÀI; chưa truy được nguồn 1 400 và 1 268 |
| A9. `s05-10` | Một phần | Có dòng giới hạn 8 600. **Chưa có hàm $h$**, đây là lỗ hổng lớn nhất còn lại |
| A10. `s05-13` | Phần lớn | Có chú thích $2n_h$, $n_h=5$, $b_b=3$. Chưa có điều kiện $\sqrt{b_s b_b}$ |
| A11. `s05-14` | Làm tốt phần chính | Có hàng theo khối và "Diễn giải" đúng. Ví dụ 13.18 vẫn ở `s06-03` theo quyết định của điều phối viên (xem mục 3.3) |
| A12. `s05-15` | Một phần | Có dòng "6 khối, trống 19". Dòng này lệch với hình "s₀: 20 khối" |
| A13. Định nghĩa $q$ | Đã làm | Ở `s07-09` |
| A14. Ứng dụng | Một phần | Cột "Cần" có `ORDER BY` và "gom theo khóa". Chưa trang thuật toán nào có nhận xét về vai trò trong hệ thống thật (NX 13.17, 13.24, 13.36, 13.37) |
| B15. Thứ tự mạch 2 | Đã làm tốt | `s02-04` → `s02-05` ▶ → `s02-06` → `s02-07` ▶ |
| B16. Bẫy cài đặt | Một phần | `s02-08` nêu đúng hai bẫy (khóa trùng, lượt cuối) nhưng gắn tên mã sinh viên chưa thấy (`Dia`, `ghi_ra`). `s04-06` vẫn có mục "`vet`", là công cụ gỡ lỗi chứ không phải điểm cần lưu ý. Bẫy "quét $s$ từ đầu" nay là phi ví dụ ở `s04-07`, tốt |
| B17. Dòng đánh giá | Phần lớn | `s02-11` có "không phụ thuộc thứ tự đầu vào"; `s04-08` có hàng tốt nhất. Thiếu bộ nhớ và chi phí CPU của sắp xếp–trộn |
| B18. Mệnh đề 13.19 | Đã làm | Hàng 3 của `s04-01`: "chỉ cặp cùng $g(A)$ khớp". Hình bản đồ mạch 5 chưa làm |
| B19. `s04-10` thêm cột | Đã làm tốt | Hiểu nhầm "lần truyền gần bằng nhau" bị bác bằng số |
| B20. `s06-02` | Một phần | Thêm hàng vòng lặp lồng; cột "Bảo đảm" nay đúng nghĩa. Chưa có cột "Chọn khi" của Bảng 2 |
| B21. `s06-03` trả lời đúng dạng câu hỏi | Chưa làm | Xem 3.3 |
| D. Nhất quán | Phần lớn | 58 ms, 2 050 ms, VUN-HEAP, MĐ 13.6, MĐ 13.26, `s06-01`, `s06-04` (c) đã sửa. `s02-08` vẫn ghi "ba" ở Mục đích, "bốn" ở Đối tượng |
| Hình H1–H9 | Gần như chưa làm | H1 thay bằng bảng (chấp nhận được); H3 bị bác; H2, H4, H5, H6, H7, H8, H9 chưa làm |

**Đánh giá chung:** các sửa đổi rẻ (thêm một hàng, một dòng thay số) làm tốt. Các sửa đổi cần một dữ kiện mới hay một hình mới thì phần lớn chưa làm, hoặc bị cắt vì trần mật độ. Nhiều chỗ chỉ cần ghi thêm chú thích trong `<pre>` (không tính vào số đếm) hay một nhãn hình ≤ 5 âm tiết là đủ.

---

## 3. Mạch truyện toàn bài

### 3.1 Thứ tự các mạch

Thứ tự 1 → 7 vẫn hợp lý:
- sắp xếp đi trước kết nối, vì kết nối trộn dùng lại sắp xếp;
- thuật toán chính đi trước cải tiến;
- bài tập trên lớp đứng sau Tổng kết.

Còn hai chỗ sinh viên khó theo:
1. **`s04-01` mở mạch 4 bằng bảng tính chất mà không nhắc lại bài toán.** Bài toán kết nối được nêu lần cuối ở `s01-09`.
2. **Mạch 5 không có bản đồ chung.** `s05-00` có một câu nêu ba điều kiện, tốt, nhưng bốn cụm vẫn trông như bốn thuật toán rời nhau. Hàng 3 mới của `s04-01` ("chỉ cặp cùng $g(A)$ khớp") có thể làm sợi chỉ nối ba cụm, với $g$ lần lượt là phép tra, thứ tự sắp và hàm băm, nhưng mặt trang mạch 5 không gọi lại nó.

### 3.2 Câu hỏi và đầu ra của từng mạch

| Mạch | Câu hỏi | Vấn đề còn lại |
|---|---|---|
| 1 | `s01-07`: mấy lần định vị | Phương án "4" không bắt được hiểu nhầm nào vì trang không cho $h_i=4$ |
| 2 | `s02-05`: bốn đoạn, $K=2$, mấy lượt | **Đáp án đã in sẵn ở `s02-03`:** "$b_r=12$, $M=3$: $D=4$, $p=2$". Ngoài ra fragment 2–3 ("Lượt 1", "Lượt cuối") hiện trước fragment "Lời giải". Câu hỏi thành câu đọc lại |
| 3 | `s03-03`: $b_b=2$ nhanh hay chậm | Tốt. Chỉ còn độ lệch 2 728/2 768 |
| 4 | `s04-09`: chọn quan hệ ngoài | Tốt sau khi `s04-10` có thêm cột |
| 5 | `s05-12`: phân hoạch nào phải vừa bộ nhớ | **Đáp án lộ hai lần trước đó:** nhãn "vừa bộ nhớ" trên $s_i$ ở hình `s05-10`, và dòng "**Giả thiết:** $s_i$ cùng bảng băm vừa bộ nhớ" ở `s05-11` |
| 6 | `s06-05`: ba câu tự kiểm tra | Tốt; câu 3 đã có đủ dữ kiện |
| 7 | Bài tập 13.7–13.9 | Tốt; $q$ đã có trên mặt trang |

Đầu ra trong bảng mạch nay khớp mặt trang (58 ms, 2 050 ms, 7 lượt). Riêng đầu ra của mạch 5, "điều kiện của mỗi cách", thiếu điều kiện bộ nhớ của kết nối băm.

### 3.3 Liên kết giữa các mạch

- **2 → 3:** nay đã khép trên mặt trang. `s03-05` mở bằng "134 đoạn, 8 lượt", `s03-09` đóng bằng "7 lượt, 6 000 thay cho 6 800". Đây là cải thiện rõ nhất của bản này.
- **3 → 4:** "sắp xong với 1 288 ms" vẫn chỉ đúng với $M=25$. Với $M=3$, kết quả tốt nhất là 7 lượt, 6 000 lần truyền.
- **4 → 5:** tốt. `s05-01` mở bằng "còn 2 sinh viên: theo khối vẫn quét 400 khối"; `s05-05` mở bằng "bị quét 100 lần".
- **5 → 6, vẫn hổng:**
  - `s05-00` hứa ba trường hợp thắng: "có chỉ mục, đã sắp, hay hai quan hệ lớn". Trên mặt trang mạch 5, hai trường hợp đầu có số; trường hợp thứ ba không có.
  - Sinh viên rời mạch 5 với kết luận "kết nối băm luôn thua". Kết luận này mâu thuẫn với `s01-11` (MySQL dùng băm) và với `s06-03`.
  - Ví dụ gấp 100 lần ($\ell=26$, 105 208 so với 42 082 ms) và điều kiện $M$ cỡ $\sqrt{b_s b_b}$ (`s06-02`) đều xuất hiện lần đầu ở Tổng kết, trái nguyên tắc không đưa nội dung mới vào Tổng kết.
  - Điều phối viên đã giữ Ví dụ 13.18 ở `s06-03`. Mục 5, đề xuất 6 dưới đây đưa một cách sửa không làm tăng số đếm, để xem xét lại.
- **Câu hỏi trung tâm và luận đề:**
  - `s01-05` hỏi "bao nhiêu lần đọc ghi đĩa"; `s06-03` trả lời bằng ms, chỉ cho $M=25$.
  - Mâu thuẫn sâu hơn: luận đề ở bìa là "được sắp và ghép nhanh khi mỗi khối qua đĩa ít lần". Nhưng với $M=3$, cách ghép nhanh nhất là kết nối theo khối (4 810 ms). Cách này đọc bảng đăng ký học **100 lần**, mà vẫn thắng kết nối băm (khoảng 13 lần mỗi khối, 24 650 ms, `s05-14`). Bài học thật của bài là "ít lần **và** thành dãy liền nhau". Luận đề hiện tại chỉ nói nửa đầu.

### 3.4 Chỗ kế hoạch không khớp mặt trang

- **Bài tập 13.3:**
  - bảng mạch hàng 3, đoạn giới thiệu mạch 3 và mục "Quyết định" của `s03-09` đều ghi "Bài tập 13.3 một dòng ở `s03-09`";
  - mục 0 điểm 9 và mục 12.8 ghi 13.3 đã rời `s03-09`;
  - mặt trang không có 13.3.
- **`s03-09`:** mục "Quyết định" và mục "Sản phẩm" ghi dòng $M=3$ đã chuyển xuống ghi chú diễn giả, nhưng mặt trang có dòng này.
- **`s03-04`:** mục "Mục đích" ghi "nêu giới hạn khi $M=3$", nhưng dòng $M=3$ đã chuyển xuống ghi chú diễn giả (mục 12.15).
- **`s05-14`:** mục "Sản phẩm" vẫn ghi lý do sai "6 lần quét so với 3 lần đọc ghi", dù mặt trang đã sửa.
- **`s05-01`, `s05-04`:** "Dữ kiện kế thừa" trỏ về `s01-02` cho $h_i=4$ và "2 lượt mỗi sinh viên", nhưng mặt trang `s01-02` không có hai số này.
- **`s04-01`, `s05-10`:** mục "Quyết định" và "Dữ kiện kế thừa" vẫn ghi "MĐ 13.19 chỉ ở ghi chú diễn giả", trong khi hàng 3 của `s04-01` đã đưa ý này lên mặt trang.
- **`s02-08`:** "ba chỗ" ở mục Mục đích, "bốn điểm" ở mục Đối tượng.

---

## 4. Đối chiếu trình tự NT-DSFA-14 (các chỗ còn lệch)

| Mạch, thuật toán | Bước | Lệch | Trang |
|---|---|---|---|
| 1, bài toán sắp xếp | 2. ví dụ | Ví dụ là chi phí của một cách làm thô, không phải một cặp đầu vào/đầu ra của bài toán. Mười hai bản ghi chỉ xuất hiện ở `s02-02` | `s01-07` |
| 1, cả hai bài toán | 3. ứng dụng | Một bảng chung sau cả hai bài toán (điều phối viên đã giữ). Nội dung còn thuật ngữ chưa học ("gửi bảng nhỏ") và chưa nói vai trò | `s01-11` |
| 2, 3, 4, 5 | 3. vai trò trong hệ thống thật | Không trang thuật toán nào có NX 13.17 (PostgreSQL đọc trước theo lô), NX 13.24 (`join_buffer_size` chính là nhóm $M-2$ khối), NX 13.36 (`nodeHashjoin.c` là kết nối băm lai), NX 13.37 (kết nối thích ứng) | `s03-02`, `s04-06`, `s05-16`, `s06-02` |
| 2, sắp xếp–trộn | 7. cài đặt | Bẫy gắn tên mã của gói; thiếu bẫy "nhóm cuối có thể ít hơn $K$ đoạn" | `s02-08` |
| 2, sắp xếp–trộn | 8. đánh giá | Thiếu bộ nhớ ($M$ khối) và chi phí CPU $O(n_r\log K)$. Cải tiến ở mạch 3 lại có chi phí CPU, nên hai mạch không cân | `s02-10`, `s02-11` |
| 3, khối đệm | 6. mã giả, gọi lại | Listing dạng "giữ mọi dòng, đổi hai chỗ"; không ghi $K$ đổi trong SẮP-XẾP-NGOÀI | `s03-02` |
| 3, chọn thay thế | 6. gọi lại | Không ghi SẮP-XẾP-NGOÀI gọi CHỌN-THAY-THẾ thay TẠO-ĐOẠN | `s03-05` |
| 3 | 10. bài tập cuối mạch | Không có bài tập nào trên mặt trang (13.3 đã bị bỏ, xem 3.4) | `s03-09` |
| 4, kết nối theo khối | 1. bài toán | Không nhắc lại $r\bowtie_\theta s$ | `s04-01` |
| 4, kết nối theo khối | 7. cài đặt | Mục "`vet`" không phải điểm cần lưu ý; thiếu "nhóm cuối ít hơn $M-2$ khối" | `s04-06` |
| 4, kết nối theo khối | 8. đánh giá | Thiếu "luôn $n_r n_s$ lần tính $\theta$" (nhẹ) | `s04-08` |
| 5, kết nối trộn | 6. mã giả, gọi lại | Không gọi SẮP-XẾP-NGOÀI cho quan hệ chưa sắp, dù bảng chi phí `s05-09` có tính phần sắp | `s05-06` |
| 5, kết nối băm | 8. đánh giá bộ nhớ | Điều kiện $M$ cỡ $\sqrt{b_s b_b}$ không có trong mạch, chỉ có ở Tổng kết | `s05-11`, `s05-13`, `s06-02` |
| 5, kết nối băm | 9. ví dụ trường hợp thắng | Không có | `s05-14` |
| 6 | không có khái niệm mới | $\sqrt{b_s b_b}$ và ví dụ gấp 100 lần xuất hiện lần đầu | `s06-02`, `s06-03` |

Các phần đúng trình tự:
- mạch 2 đủ mười bước, mỗi trang chạy tay đứng ngay sau listing của nó;
- mạch 4 đủ mười bước, có phi ví dụ trên mặt trang;
- bốn vòng rút gọn của mạch 5 đều đi theo giới hạn có số → ý tưởng → mã giả → chạy tay (trừ băm lai) → chi phí → ví dụ trên bảng mẫu;
- `s05-02` đã có dòng tính đúng.

---

## 5. Đề xuất, theo thứ tự ưu tiên

### A. Để sinh viên tự kể lại được (ưu tiên cao nhất)

1. **`s05-10`: cho hàm $h$ ngay trên hình** `phan-hoach-bam-slide.svg`.
   - Thêm nhãn đầu hình "h: thứ tự mod 3".
   - Dưới mỗi cặp ghi các chữ cái rơi vào: "c, f" ở $h=0$; "a, d, m" ở $h=1$; "b, q" ở $h=2$.
   - Mỗi nhãn ≤ 5 âm tiết, trang vẫn dưới trần 30. Sinh viên tự kiểm được $s_1$ = {aA, dN, mB}.
2. **`s01-07`:** thêm nhãn "cao 4" cạnh tam giác B+-Tree trong `sap-qua-chi-muc-slide.svg`. Khi đó phương án "4" mới bắt được hiểu nhầm.
3. **`s05-04`:**
   - đổi tiêu đề cột thành $c_s=(h_i+2)(t_S+t_T)$, rồi bỏ phần này khỏi chú giải để giữ số đếm;
   - ghi ô hàng 1 là "(4 nút + 2 khối)·4,1" và ô hàng 2 là "(lá + 2 khối)·4,1";
   - ghi tên hàng 2 là "2 sinh viên đã ở bộ nhớ".
4. **`s04-02`:** đổi dòng thay số thành "Hai quan hệ nhỏ, $M=4$: $\ell=2$ nhóm × $b_s=3$ khối = 6 tập, 35 cặp." Số đếm tăng khoảng 2.
5. **Chú thích trong `<pre>`** (không tính vào số đếm):
   - `s01-10`: "▷ định vị lại về r" ở dòng "với mỗi khối của r";
   - `s02-06`: "▷ các đoạn đọc xen kẽ: mỗi khối 1 lần định vị" ở dòng *nạp khối kế tiếp*;
   - `s03-02`: thêm dòng "SẮP-XẾP-NGOÀI: K ← ⌊M/b<sub>b</sub>⌋ − 1";
   - `s03-05`: thêm dòng "SẮP-XẾP-NGOÀI: L ← CHỌN-THAY-THẾ(r, M·fᵣ) thay TẠO-ĐOẠN";
   - `s05-06`: thêm dòng đầu "nếu r hay s chưa sắp: SẮP-XẾP-NGOÀI".
6. **Mạch 5 phải có trường hợp kết nối băm thắng.**
   - Ở `s05-14`, hàng $M=25$ lặp lại nguyên văn hàng "băm, $b_b=5$" của `s05-17`.
   - Thay hàng đó bằng hàng "gấp 100 lần, $M=400$: theo khối $\ell=26$, 105 208 ms; băm 42 082 ms" (Ví dụ 13.18).
   - Số đếm không tăng. Lời hứa ở `s05-00` được giữ, và `s06-03` chỉ còn nhắc lại thay vì giới thiệu.
7. **`s05-13`:** thêm dòng "Hai điều kiện cùng thỏa ⇒ $M^2\gtrsim b_s b_b$: $M$ cỡ $\sqrt{b_s b_b}$." Trang có chỗ (35/40). Điều kiện này nhờ đó có mặt trong mạch trước khi vào `s06-02`.
8. **Gỡ đáp án lộ trước câu hỏi:**
   - `s02-03`: bỏ dòng "$b_r=12$, $M=3$: $D=4$, $p=2$", chỉ giữ dòng 400 khối. Dòng 12 bản ghi chuyển vào "**Lời giải:**" của `s02-05`.
   - `s05-10`: bỏ nhãn "vừa bộ nhớ" trên $s_i$, chuyển sang lớp 2 của `s05-12`.
   - `s05-11`: viết dòng "Giả thiết" thành "$(n_h+1)b_b\le M$; mỗi bảng băm $W_i$ vừa bộ nhớ". Sinh viên phải tự nối $W_i\leftarrow$ DỰNG($s_i$) với DÒ đọc từng khối.
9. **`s03-02`:** dòng thay số viết "$\tA{2\,000}\cdot0{,}1+\tB{272}\cdot4=1\,288$ ms" thay cho "$200+272\cdot4$".
10. **`s03-04`:** chú thích ngắn dưới hình "$b_b=2,4,6,8$: 25 không chia hết, số đếm trên đĩa" (hay nhãn "25 không chia hết").
11. **`s05-09`:** ô bảng ghi nguồn ngay trong số: "$6\,800+400$", "$6\,268+400$", "$1\,300+100$ ($p=6$)", "$1\,168+100$". Số trong ô không tính vào số đếm.
12. **`s05-15`:** đổi dòng đầu thành "$M=25$, $b_b=1$: băm 4 190 ms. Băm lai bỏ lô ra của phân hoạch 0: 1 vào + 4 ra, còn 20 khối cho $s_0$."

### B. Mạch truyện và trình tự

13. **`s06-03`: trả lời đúng dạng câu hỏi trung tâm** bằng bảng 2 × 2:
    - hàng "sắp", "ghép"; cột $M=3$, $M=25$;
    - mỗi ô ghi thuật toán tốt nhất, số lần mỗi khối được truyền, và ms (số liệu ở mục C dưới đây);
    - dòng "**Kết luận:**" nối về luận đề.
14. **Sửa luận đề ở bìa `s01-01`** thành: "Bảng lớn hơn bộ nhớ được sắp và ghép nhanh khi đọc ghi ít lần, theo dãy khối liền nhau." (20 âm tiết ≤ 22.) Câu này khớp kết quả $M=3$ và câu diễn giải ở `s05-14`.
15. **`s04-01`:** thêm dòng đầu "**Nhắc lại:** $r\bowtie_\theta s$: mọi $t_r\cdot t_s$ thỏa $\theta$; vòng lặp lồng 220 410 ms." Trang chữ có chỗ (25/40).
16. **Vai trò trong hệ thống thật**, mỗi trang một dòng "**Nhận xét.**" (nhãn được phép):
    - `s03-02` (23/40): "PostgreSQL đọc trước mỗi đoạn một lô liền, đúng vai $b_b$."
    - `s04-06` (28/40): thay mục "`vet`" bằng "MySQL trước 8.0.20: `join_buffer_size` là nhóm $M-2$ khối."
    - `s05-16` (28/40): "PostgreSQL cài kết nối băm theo băm lai."
17. **`s06-02`:** thay cột "Bảo đảm" bằng cột "Chọn khi" của Bảng 2 trong ghi chú, ví dụ:
    - "$\theta$ không là so bằng";
    - "quan hệ ngoài còn ít bản ghi";
    - "đã sắp, cần kết quả sắp";
    - "hai quan hệ lớn, chưa sắp, không chỉ mục".

    Cột này phục vụ trực tiếp mục tiêu 5 và có chỗ cho ý của NX 13.37.
18. **Bài tập cuối mạch 3:** đưa "**Câu hỏi (Bài tập 13.3):** chạy CHỌN-THAY-THẾ trên dữ liệu Bài tập 13.2" lên `s03-07`. Trang này mới 18/30, nên dòng này vừa. Nếu muốn giữ đúng vị trí cuối mạch thì đặt ở `s03-09` và chuyển "(Knuth 1998)" xuống ghi chú diễn giả.
19. **`s02-08`, `s04-06`:** viết bẫy bằng lời của thuật toán, không bằng tên mã. Ví dụ: "khóa trùng: heap so thêm chỉ số đoạn"; "nhóm cuối có thể ít hơn $K$ đoạn"; "nhóm cuối có thể ít hơn $M-2$ khối".
20. **Sửa các chỗ không khớp** ở mục 3.4, nhất là mục "Sản phẩm" của `s05-14` và các con trỏ "Dữ kiện kế thừa" về `s01-02`.

### C. Hình và bảng đề xuất

- **Hình phân hoạch băm có nhãn $h$** (`s05-10`, sửa `phan-hoach-bam-slide.svg`).
  - Giữ ba cặp $s_i$, $r_i$.
  - Trên mỗi cặp một nhãn chữ cái: "c, f" ($h=0$), "a, d, m" ($h=1$), "b, q" ($h=2$).
  - Nhãn đầu hình "h: thứ tự mod 3"; bỏ nhãn "vừa bộ nhớ".
- **Xe ủi tuyết có nhãn $m$** (`s03-09`, sửa `xe-ui-tuyet-slide.svg`). Tối thiểu thêm nhãn "lớp tuyết = m" lên lớp tuyết hình nêm. Tốt hơn là thêm một dải duỗi thẳng bên dưới vòng tròn:
  - tam giác từ 0 (ngay sau xe) lên tới đỉnh (ngay trước xe), nhãn "tuyết: m";
  - hình chữ nhật viền đứt cùng đáy, cùng chiều cao, nhãn "mỗi vòng: 2m";
  - chú thích "nêm = nửa chữ nhật".

  Sinh viên khi đó tự suy ra được hệ số 2, đúng với việc trang giao.
- **Bảng trả lời câu hỏi trung tâm** (`s06-03`, bảng chứ không phải SVG):

  | | $M=3$ | $M=25$ |
  |---|---|---|
  | Sắp | sắp xếp–trộn: 17 lần mỗi khối, 25 752 ms; chọn thay thế: 15 lần | $b_b=5$: 5 lần mỗi khối, 1 288 ms |
  | Ghép | theo khối: đọc bảng lớn 100 lần, 4 810 ms; băm: khoảng 13 lần nhưng 24 650 ms | theo khối: đọc bảng lớn 5 lần, 250 ms |

  Dòng "**Kết luận:**" dưới bảng: "Đếm cả lần định vị: ít lần và liền nhau." Hình `so-sanh-ket-noi.svg` có thể thêm nhóm cột thứ tư "gấp 100, M=400" để Ví dụ 13.18 có hình đi kèm.
- **(Tùy chọn) Bản đồ mạch 5** (`s05-01` hay trang tiêu đề `s05-00`). Ba ô dùng chung $r$, $s$ nhỏ, cùng một dòng chân "cặp khớp ⇒ cùng $g(A)$":
  - "tra cây", cần "chỉ mục";
  - "sắp rồi trộn", cần "thứ tự";
  - "ba thùng $h$", cần "so bằng, $M$ đủ lớn".

---

## 6. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

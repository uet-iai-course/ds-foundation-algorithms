# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 13, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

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
Tôi đã đọc xong storyboard chung, mặt trang của bảy mạch và ghi chú bài giảng. Báo cáo đầy đủ ở dưới.

# Nhận xét storyboard Bài 13: mạch truyện toàn bài

**Kết luận chính.** Khung bài tốt. Bảy mạch đi đúng thứ tự: hai bài toán, rồi thuật toán chính, rồi cải tiến. Mỗi mạch mở bằng một con số giới hạn của mạch trước. Có 8 trang chạy tay bằng hình hiện dần. Tuy vậy, chỉ đọc mặt trang và hình thì sinh viên **chưa kể lại được trọn vẹn** vì năm nhóm lỗ hổng:

1. Dữ kiện của hai bảng mẫu không có trên trang nào.
2. Quy tắc đếm lần định vị không được nêu.
3. Nhiều con số trong dòng thay số không truy được nguồn.
4. Mạch 5 không cho thấy trường hợp nào kết nối trộn hay kết nối băm thắng kết nối theo khối.
5. Lời giải thích dự kiến ở `s05-14` dễ dẫn sinh viên tới kết luận sai: kết nối băm thua vì lần định vị chứ không vì lần truyền.

---

## 1. Kể lại như sinh viên

*(Chỉ dùng mục "Mặt trang" và hình dự kiến.)*

### 1.1 Ý đồ của bài

Bảng đăng ký học có 400 khối, bảng sinh viên có 100 khối, nhưng bộ nhớ chỉ có 3 hay 25 khối. Câu hỏi là: muốn sắp một bảng hay ghép hai bảng theo `ID` thì phải đọc ghi đĩa bao nhiêu lần (`s01-05`)?

Hai cách làm thẳng đều rất đắt:
- Đọc theo thứ tự lá của chỉ mục tốn 41 000 ms, còn một lượt quét chỉ 44 ms, vì mỗi bản ghi tốn một lần định vị (`s01-08`).
- Vòng lặp lồng tốn 220 410 ms, vì quét lại bảng trong cho từng bản ghi (`s01-10`).

Bài đi theo hai nhánh:
- **Sắp xếp:** sắp xếp–trộn ngoài bộ nhớ (25 752 ms với $M=3$, 1 848 ms với $M=25$), rồi hai cải tiến (1 288 ms).
- **Kết nối:** kết nối theo khối (4 810 ms với $M=3$, 298 ms với $M=20$), rồi bốn cách cần thêm chỉ mục, thứ tự hay phép so bằng.

Cuối bài là bảng chọn thuật toán.

**Không rút ra được từ trang chiếu:**
- **Dữ kiện hai bảng mẫu** (`s01-02`, `s01-05`, `s01-07`). Không trang nào ghi 10 000 và 5 000 bản ghi, 25 và 50 bản ghi mỗi khối, chỉ mục không phân cụm cao $h_i=4$, lưu theo thứ tự chèn, trung bình 2 lượt đăng ký mỗi sinh viên. Vì thế phương án "10 000" ở `s01-07` xuất hiện mà sinh viên không biết bảng có 10 000 bản ghi. Số "5 000 lần" ở `s04-03` và số 6 trong "$6\cdot4{,}1$" ở `s05-04` cũng vậy.
- **Vai trò trong hệ thống thật** (`s01-11`). Bảng dùng những từ chưa học: "đoạn ra đĩa", "Merge Join, Hash Join", "băm thay theo khối", "phát bảng nhỏ". Trang không nêu `ORDER BY`, `GROUP BY`, `DISTINCT`, dù việc của sinh viên là "nêu một truy vấn SQL cần sắp".

### 1.2 Từng thuật toán

**(a) Sắp qua chỉ mục (cách làm thô của bài toán sắp xếp)** — `s01-07`, `s01-08`
- Ý tưởng: đi theo các lá B+-Tree để có thứ tự.
- Các bước: lần lượt theo con trỏ ở lá, mỗi con trỏ đọc một khối.
- Vì sao đắt: con trỏ kề nhau ở lá trỏ tới các khối rải rác, nên mỗi bản ghi tốn một lần định vị.
- Kể lại được, trừ số 10 000 (xem 1.1).

**(b) Vòng lặp lồng** — `s01-10`
- Ý tưởng: mỗi bản ghi của quan hệ ngoài quét cả quan hệ trong.
- Các bước: đọc từng khối của $r$; với mỗi bản ghi, quét $s$ từ đầu, xét từng cặp, cặp nào thỏa $\theta$ thì xuất.
- Kể lại được.
- **Không rút ra được:** vì sao có thêm $b_r$ lần định vị (đầu đọc vừa rời $s$ nên mỗi khối của $r$ tốn một lần định vị), và vì sao đổi vai hai bảng thì bớt lần truyền nhưng thêm lần định vị (`s01-10`).

**(c) Sắp xếp–trộn ngoài bộ nhớ** — `s02-01` … `s02-11`
- Ý tưởng: tạo các đoạn dài $M$ khối đã sắp, rồi trộn $M-1$ đoạn một lúc qua vài lượt.
- Các bước:
  1. Đọc $M$ khối, sắp trong bộ nhớ, ghi ra thành một đoạn liền nhau; lặp tới hết bảng.
  2. Chừng nào còn hơn $K=M-1$ đoạn: chia các đoạn thành nhóm $K$ đoạn, trộn mỗi nhóm bằng heap giữ bản ghi đầu của mỗi đoạn, ghi đoạn mới ra đĩa.
  3. Lượt cuối trộn các đoạn còn lại và chuyển thẳng kết quả đi, không ghi ra đĩa.
- Vì sao giải được: mọi lần đọc ghi đều trên khối liền nhau, mỗi lượt chạm mỗi khối một lần, và số lượt chỉ tăng theo logarit.
- Khác cách (a): không định vị cho từng bản ghi.
- Kể lại được nhờ hình `bo-nho-tron-slide.svg` và chạy tay `s02-06`, `s02-07`.
- **Không rút ra được:** vì sao heap cho ra đúng thứ tự (`s02-05` chỉ phát biểu mệnh đề, không có lý do một dòng).

**(d) Khối đệm $b_b$** — `s03-01` … `s03-04`
- Ý tưởng: mỗi lần nạp một lô $b_b$ khối liền nhau, nên một lần định vị phục vụ $b_b$ khối.
- Các bước: chia bộ nhớ thành các lô, mỗi đoạn một lô, thêm một lô ra; còn lại giống trộn nhiều đường.
- Cái giá: số đường trộn giảm còn $K=\lfloor M/b_b\rfloor-1$, nên có thể phải thêm lượt.
- Kể lại được.
- **Không rút ra được:**
  - `s03-02`: với $b_b=5$ thì $p$ thành 2 và số lần truyền thành 2 000, nhưng dòng "$200+272\cdot4$" không cho biết 200 ms từ đâu.
  - Listing không ghi $K$ trong SẮP-XẾP-NGOÀI cũng đổi.

**(e) Chọn thay thế** — `s03-05` … `s03-09`
- Ý tưởng: heap giữ $m$ bản ghi, mỗi lần xuất bản ghi nhỏ nhất rồi đọc một bản ghi mới thế chỗ. Bản ghi mới nhỏ hơn bản ghi vừa xuất thì để dành cho đoạn sau.
- Các bước: xuất đỉnh heap; đọc $y$; nhận $y$ vào heap hoặc để dành; khi heap rỗng thì mở đoạn mới từ ngăn để dành.
- Vì sao giải được: đoạn dài hơn $M$, nên ít đoạn hơn và có thể ít lượt hơn.
- Khác TẠO-ĐOẠN: đoạn không bị cắt cứng ở $M$ khối.
- Kể lại được các bước nhờ hai trang chạy tay.
- **Không rút ra được:**
  - **Lợi ích trên bảng mẫu.** Ví dụ trên trang cho 3 đoạn mà *vẫn 2 lượt* (`s03-07`). Con số "$M=3$: 7 lượt thay cho 8" chỉ nằm ở ghi chú diễn giả (`s03-09`). Sinh viên rời mạch 3 với ấn tượng chọn thay thế không bớt lượt nào.
  - **Chi phí của chính thuật toán** (khoảng $2b_r$ lần truyền, như TẠO-ĐOẠN) không có trên trang nào.
  - **Chỗ ghép vào SẮP-XẾP-NGOÀI** (thay TẠO-ĐOẠN) không được viết.
  - **Vì sao trung bình $2M$** (`s03-09`): hình chỉ có nhãn "mỗi vòng: 2m", không có nhãn "lớp tuyết trên đường = m (bộ nhớ)", nên không suy ra được hệ số 2.

**(f) Kết nối theo khối** — `s04-01` … `s04-10`
- Ý tưởng: một lần quét $s$ phục vụ cả nhóm $M-2$ khối của $r$.
- Các bước: nạp nhóm $j$; định vị về đầu $s$; với mỗi khối của $s$, ghép mọi bản ghi của nhóm với mọi bản ghi của khối; sang nhóm kế.
- Vì sao giải được: số lần quét $s$ giảm từ $n_r$ xuống $\ell=\lceil b_r/(M-2)\rceil$, và vẫn đúng với mọi $\theta$.
- Khác (b): quét theo nhóm khối chứ không theo từng bản ghi.
- Kể lại tốt nhờ `bo-nho-theo-khoi-slide.svg` và lưới chạy tay.
- **Không rút ra được** ở `s04-02`: "2 nhóm và 3 khối" sinh ra thế nào. Cách xếp mỗi khối 2 bản ghi và $M=4$ chỉ xuất hiện ở `s04-05`.

**(g) Kết nối dùng chỉ mục** — `s05-01` … `s05-04`
- Ý tưởng: thay việc quét $s$ bằng một lần tra chỉ mục cho mỗi $t_r$.
- Kể lại được nhờ hình và bảng vết.
- Vì sao thắng: quan hệ ngoài chỉ còn 2 bản ghi.
- **Không rút ra được:**
  - $c_s=6\cdot4{,}1$: số 6 là 4 nút cộng 2 khối bản ghi.
  - Hàng "2 sinh viên … 24,6" không khớp công thức trên cùng trang (cộng $b_r(t_T+t_S)$ thì thành 28,7 ms), vì trang không nói $r$ đã nằm sẵn trong bộ nhớ.
  - Ngưỡng thắng ($n'\le3$) không có trên trang.

**(h) Kết nối trộn** — `s05-05` … `s05-09`
- Ý tưởng: hai quan hệ đã sắp thì đi một lượt song song như TRỘN, mỗi giá trị ghép nhóm $r$ với nhóm $G_s$.
- Kể lại được nhờ hình con trỏ và bảng vết.
- **Không rút ra được:**
  - Listing không gọi SẮP-XẾP-NGOÀI khi quan hệ chưa sắp.
  - Các số 7 200, 6 668, 1 400, 1 268 ở `s05-09` không truy được (sắp cộng ghi; $p=6$ của bảng sinh viên).
  - **Trường hợp thắng** (đã sắp: 2 050 ms so với 4 810 ms) không có trên trang. Sinh viên chỉ thấy 34 654 ms.

**(i) Kết nối băm** — `s05-10` … `s05-14`
- Ý tưởng: chia hai quan hệ bằng cùng một hàm băm $h$, chỉ ghép $r_i$ với $s_i$.
- Các bước: phân hoạch $s$ rồi $r$ ra đĩa; với mỗi $i$, dựng bảng băm từ $s_i$ rồi dò bằng $r_i$.
- Vì sao giải được: không cần sắp, mỗi khối đọc ghi khoảng ba lần.
- **Không rút ra được:**
  - **Hàm $h$ không có trên trang** (`s05-10`, `s05-12`). Sinh viên không tự kiểm được $s_1$ = {aA, dN, mB}.
  - Dòng giới hạn của cách trước (9 100 lần truyền, phần lớn cho việc sắp) không có trên trang `s05-10`.
  - Vì sao cần $h'\ne h$ (`s05-11`).
  - Điều kiện "$M$ cỡ $\sqrt{b_s b_b}$" và vì sao $b_b=3$ khi $M=20$ (`s05-13`).
  - **Vì sao kết nối băm thua kết nối theo khối trên bảng mẫu** (`s05-14`), xem mục 3.2.

**(j) Kết nối băm lai** — `s05-15` … `s05-17`
- Ý tưởng: dùng bộ nhớ dư giữ $s_0$; $r_0$ dò ngay khi đọc.
- Kể lại được nhờ hình bộ nhớ.
- **Không rút ra được:** `s05-15` ngầm dùng $n_h=5$, $b_b=1$, mỗi $s_i$ 20 khối, trong khi trang liền trước `s05-14` dùng $M=25$ với $n_h=4$, $b_b=5$. Các số $b_{r_0}=80$, $b_{s_0}=20$ không có nguồn trên trang.

### 1.3 Từng công thức chính

| Công thức (trang) | Kể lại từng thành phần | Chỗ không rút ra được |
|---|---|---|
| $b\,t_T+S\,t_S$ (`s01-08`) | (1) số khối đọc ghi nhân 0,1 ms; (2) số lần di đầu đọc nhân 4 ms; khối liền nhau dùng chung một lần định vị | Quy tắc đếm $S$ trong thuật toán: đọc ghi xen kẽ thì mỗi khối hay mỗi lô một lần định vị (`s01-06`, `s02-10`) |
| $p=\lceil\log_{M-1}D\rceil$ (`s02-03`) | $D$ là số đoạn sau bước tạo đoạn; mỗi lượt chia số đoạn cho $M-1$; $p$ là số lần chia tới khi còn một đoạn | — |
| $b_r(2p+1)$; $2\lceil b_r/M\rceil+b_r(2p-1)$ (`s02-10`) | Tạo đoạn đọc và ghi mọi khối; mỗi lượt giữa đọc và ghi mọi khối; lượt cuối chỉ đọc. Mỗi đoạn tạo ra tốn 2 lần định vị | Vì sao lượt trộn tốn $2b_r$ lần định vị: chỉ có cụm từ "đọc ghi xen kẽ" |
| $K=\lfloor M/b_b\rfloor-1$ (`s03-01`) | Số lô vừa bộ nhớ, trừ một lô ra | — |
| $2\lceil b_r/M\rceil+\lceil b_r/b_b\rceil(2p-1)$ (`s03-02`) | (1) số lô mỗi lượt, mỗi lô một lần định vị | Giá trị $p=2$, 2 000 lần truyền; công thức cho 2 728 ms ở $b_b=2$ trong khi lời giải `s03-04` ghi 2 768 ms |
| $\bigcup_j\bigcup_k(B_j\bowtie C_k)$ (`s04-02`) | Mỗi cặp bản ghi nằm trong đúng một ô (nhóm, khối) | Cách chia nhóm của ví dụ nhỏ |
| $\ell b_s+b_r$; $2\ell$ (`s04-08`) | (1) $s$ bị quét $\ell$ lần; (2) $r$ được đọc một lần; mỗi nhóm 2 lần định vị (nạp nhóm, về đầu $s$) | Trường hợp tốt nhất ($\ell=1$) |
| $b_r(t_T+t_S)+n_r c_s$ (`s05-04`) | (1) đọc mỗi khối của $r$ với một lần định vị; (2) mỗi bản ghi ngoài một lần tra | Cấu tạo $c_s$; hàng "2 sinh viên" không khớp công thức |
| Chi phí kết nối trộn (`s05-09`) | Sắp, ghi, rồi trộn một lượt | Không có dạng ký hiệu $b_r+b_s$ trên trang; số thành phần không truy được |
| $3(b_r+b_s)+4n_h$ (`s05-13`) | Đọc, ghi phân hoạch, đọc lại | $2n_h$ là khối chưa đầy (mỗi phân hoạch tối đa một khối); điều kiện $\sqrt{b_s b_b}$ |
| $3(b_r+b_s)-2(b_{r_0}+b_{s_0})$ (`s05-16`) | $r_0$, $s_0$ không ghi ra rồi đọc lại | Nguồn của 80 và 20 |

Vì ý 2 và ý 3 của mục này có nhiều chỗ "không rút ra được", ba tiêu chí "Ý đồ", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" đều dưới 9.

---

## 2. Nhận xét kế hoạch chung

### 2.1 Thứ tự các mạch

Thứ tự 1 → 7 hợp lý:
- Sắp xếp đi trước kết nối, vì kết nối trộn dùng lại SẮP-XẾP-NGOÀI.
- Thuật toán chính đi trước cải tiến.
- Bài tập trên lớp đứng sau Tổng kết.

Hai chỗ người học thấy khó theo:

1. **Bài toán kết nối (`s01-09`, `s01-10`) cách mạch 4 khoảng 55 phút.** `s04-03` có nhắc 220 410 ms, nhưng `s04-01` mở thẳng bằng ba tính chất. Đề xuất: đặt một dòng "**Nhắc lại:** $r\bowtie_\theta s$" kèm hình thu nhỏ `ket-noi-hai-quan-he-slide.svg` ở đầu `s04-01`.
2. **Mạch 5 dài 18 trang, 35 phút, với bốn thuật toán khác bản chất.**
   - Kết nối dùng chỉ mục là cải tiến của vòng lặp lồng.
   - Kết nối trộn và kết nối băm là hai lối khác: sắp và băm.
   - Kết nối băm lai là cải tiến của kết nối băm.

   Mặt trang không có bản đồ chung. Mệnh đề 13.19 là sợi chỉ nối ba cách đầu ("kết nối bằng chỉ cần ghép các bản ghi cùng giá trị của một hàm $g(A)$"), nhưng hiện chỉ nằm ở ghi chú diễn giả `s04-01`. Đề xuất ở mục 4, hình H5.

### 2.2 Câu hỏi và đầu ra của từng mạch

| Mạch | Câu hỏi của mạch | Đầu ra theo bảng mạch có trên mặt trang không | Nhận xét |
|---|---|---|---|
| 1 | Đọc theo lá: mấy lần định vị (`s01-07`) | **Thiếu 58 ms** (trường hợp tốt nhất của vòng lặp lồng): `s01-10` chỉ có hai hàng | Câu hỏi tốt nhưng thiếu dữ kiện 10 000 bản ghi |
| 2 | Bốn đoạn, $K=2$: mấy lượt (`s02-06`) | Có | Đáp án lộ ở fragment 3 ("lượt cuối"), trước fragment "Lời giải". Nên yêu cầu sinh viên chọn trước fragment 2 |
| 3 | $b_b=2$ nhanh hay chậm hơn (`s03-03`) | **Thiếu kết luận "$M=3$: 7 lượt"**; có "đoạn trung bình $2M$" | Lời giải 2 768 ms lệch con số sinh viên tính bằng công thức `s03-02` (2 728 ms) |
| 4 | $M=3$: bảng nào làm quan hệ ngoài (`s04-09`) | Có | `s04-10` chỉ cho ms, trong khi hiểu nhầm cần bác là "số lần truyền gần bằng nhau". Cần cột lần truyền (40 100 so với 40 400) và lần định vị (200 so với 800) |
| 5 | Phân hoạch nào phải vừa bộ nhớ (`s05-12`) | **Thiếu 2 050 ms**, dù bảng mạch ghi là đầu ra | Không trang nào cho thấy kết nối trộn hay kết nối băm thắng kết nối theo khối |
| 6 | Ba câu tự kiểm tra (`s06-05`) | Có | `s06-03` trả lời câu hỏi trung tâm bằng một dạng khác câu hỏi (xem 2.3) |
| 7 | Bài tập 13.7–13.9 | Có | `s07-10`: $q$ chỉ được định nghĩa ở ghi chú diễn giả |

### 2.3 Liên kết giữa các mạch

Chuỗi số nối mạch rất tốt: 41 000 → 25 752 và 1 848 → 1 288; 220 410 → 4 810 và 298 → … Bốn chỗ cần sửa:

- **2 → 3.** Giới hạn "$M=3$ cần 8 lượt" mở mạch 3 nhưng không được khép lại trên mặt trang. Cải tiến $b_b$ không dùng được khi $M=3$ (`s03-04`), còn lợi ích của chọn thay thế (7 lượt, 6 000 so với 6 800 lần truyền) chỉ có ở ghi chú diễn giả.
- **3 → 4.** "Bài toán sắp xếp xong với 1 288 ms" chỉ đúng với $M=25$. Câu hỏi trung tâm hỏi cả $M=3$.
- **5 → 6.** Bảng mạch hứa "mỗi cải tiến thắng trong một trường hợp riêng". Trên mặt trang mạch 5 chỉ kết nối dùng chỉ mục có trường hợp thắng. Ví dụ hai quan hệ gấp 100 lần, nơi kết nối băm thắng, xuất hiện lần đầu ở Tổng kết (`s06-03`). Tổng kết vì thế mang một ví dụ mới, trái nguyên tắc không đưa nội dung mới vào Tổng kết.
- **Câu hỏi trung tâm và câu trả lời.** `s01-05` hỏi "bao nhiêu lần đọc ghi đĩa" cho $M=3$ hay 25. `s06-03` trả lời bằng ms, chỉ với $M=25$ cho phép sắp, và không quay lại luận đề ở bìa: "đọc mỗi khối vài lần".

---

## 3. Đối chiếu trình tự NT-DSFA-14

### 3.1 Bảng lệch trình tự

| Mạch / thuật toán | Bước | Lệch | Trang |
|---|---|---|---|
| 1, bài toán sắp xếp | 2 ví dụ | Ví dụ là chi phí của một cách làm thô, không phải một bộ đầu vào/đầu ra của bài toán. Mười hai bản ghi chữ–số (có sẵn ở ghi chú §1.2) chỉ xuất hiện lần đầu ở `s02-02` | `s01-06` → `s01-07` |
| 1, bài toán sắp xếp | 3 ứng dụng | Ứng dụng của sắp xếp tách khỏi bài toán, đứng sau bài toán kết nối; nội dung dùng thuật ngữ chưa học, chỉ nêu tên hệ thống chứ không nêu vai trò | `s01-11` |
| 2, 4, 5 (từng thuật toán) | 3 ứng dụng (vai trò trong hệ thống thật) | Ghi chú có Nhận xét 13.17 (`tuplesort.c` đọc trước theo lô; `replacement_sort_tuples`), 13.24 (bộ đệm kết nối của MySQL), 13.36 (`nodeHashjoin.c` dựa trên kết nối băm lai), 13.37 (kết nối thích ứng); không cái nào lên mặt trang | `s02-08`, `s03-02`, `s04-06`, `s05-17` |
| 2, sắp xếp–trộn | 4 tính chất có chứng minh | Mệnh đề 13.6 không có lý do một dòng ("heap luôn giữ bản ghi nhỏ nhất chưa lấy của mỗi đoạn"), dù bảng "Kết quả chính" của storyboard hứa có | `s02-05` |
| 2, sắp xếp–trộn | 6 chạy tay ngay sau mã giả | Chạy tay `s02-06` của SẮP-XẾP-NGOÀI bị listing `s02-05` chen giữa | `s02-04` → `s02-05` → `s02-06` |
| 2, sắp xếp–trộn | 7 cài đặt | Ba dòng mô tả mã, không phải điểm cần lưu ý; "Mục đích" ghi bốn điểm, trang chỉ có ba | `s02-08` |
| 2, sắp xếp–trộn | 8 đánh giá | Thiếu bộ nhớ ($M$ khối), tốt nhất/xấu nhất/trung bình (chi phí I/O không phụ thuộc thứ tự đầu vào, Nhận xét 13.11), chi phí CPU của heap | `s02-10`, `s02-11` |
| 3, khối đệm | 6 mã giả đầy đủ | Listing dạng "giữ mọi dòng, đổi hai chỗ"; không ghi $K\leftarrow\lfloor M/b_b\rfloor-1$ trong SẮP-XẾP-NGOÀI | `s03-02` |
| 3, chọn thay thế | Vòng rút gọn: độ phức tạp | Không có chi phí ($\approx2b_r$ lần truyền; $O(n_r\log m)$ thao tác heap); không có lời gọi lại (SẮP-XẾP-NGOÀI dùng CHỌN-THAY-THẾ thay TẠO-ĐOẠN) | `s03-05`, `s03-09` |
| 4, kết nối theo khối | 4 tính chất | Tính chất 3 (kết nối bằng) không có công thức: Mệnh đề 13.19 chỉ ở ghi chú diễn giả | `s04-01` |
| 4, kết nối theo khối | 7 cài đặt | Không nêu bẫy chính: mỗi nhóm phải quét $s$ từ khối đầu (phi ví dụ của ghi chú); nhóm cuối có thể ít hơn $M-2$ khối | `s04-06` |
| 4, kết nối theo khối | 8 đánh giá | Thiếu tốt nhất ($b_r\le M-2$: $b_r+b_s$, 2 lần định vị), xấu nhất ($M=3$), số lần tính $\theta$ luôn là $n_r n_s$ | `s04-08` |
| 5, dùng chỉ mục | Độ phức tạp | Kết quả chính hứa "một dòng tính đúng" ở `s05-04`, mặt trang không có | `s05-04` |
| 5, kết nối trộn | Mã giả (gọi lại) | Không gọi SẮP-XẾP-NGOÀI cho quan hệ chưa sắp; công thức chỉ dưới dạng số | `s05-06`, `s05-09` |
| 5, kết nối băm | Mở bằng giới hạn | Phần giới thiệu mạch 5 nói "mỗi cụm mở bằng giới hạn có số", nhưng `s05-10` không có dòng giới hạn | `s05-10` |
| 5, kết nối băm lai | Mã giả đầy đủ | Listing dạng "như PHÂN-HOẠCH, nhưng…" (chấp nhận được cho vòng rút gọn) | `s05-16` |
| 6 | Không khái niệm mới | Ví dụ gấp 100 lần xuất hiện lần đầu | `s06-03` |

Các phần đúng trình tự: mạch 4 đủ mười bước; bốn vòng rút gọn ở mạch 5 và vòng $b_b$ ở mạch 3 đều theo ý tưởng → mã giả → (chạy tay) → chi phí → ví dụ.

### 3.2 Một lời giải thích sẽ dẫn tới kết luận sai

Storyboard ghi sản phẩm của `s05-14` là lý do "6 lần quét so với 3 lần đọc ghi". Nhưng trên hai bảng mẫu với $M=20$, số liệu như sau:

| | Lần truyền | Lần định vị | Thời gian |
|---|---|---|---|
| Kết nối theo khối | 2 500 | 12 | 298 ms |
| Kết nối băm | ≤ 1 520 | ≤ 356 | ≤ 1 576 ms |

Kết nối băm truyền **ít** khối hơn. Nó thua vì ghi phân hoạch xen kẽ tốn nhiều lần định vị. Nếu trang chỉ nói "6 lần so với 3 lần", sinh viên sẽ kết luận ngược với số liệu.

Nên viết trên mặt trang: "**Diễn giải:** băm ít lần truyền hơn (1 520 so với 2 500) nhưng nhiều lần định vị hơn (356 so với 12)." Câu này đồng thời nối lại với tính chất "khối liền nhau rẻ hơn" của cả bài.

---

## 4. Đề xuất, theo thứ tự ưu tiên

### A. Sửa để sinh viên tự kể lại được (ưu tiên cao nhất)

1. **Thêm "thẻ hai bảng mẫu" vào `s01-02` hoặc `s01-05`** (hình H1 ở mục C).
2. **Nêu quy tắc đếm lần định vị một lần trên mặt trang.** Đặt ở `s01-06` (dòng "Mô hình:") hoặc `s02-10`: "Đọc ghi xen kẽ nhiều tệp: mỗi khối, hay mỗi lô liền nhau, một lần định vị; đọc trọn một đoạn liền một mạch: một lần."
3. **`s02-05`:** thêm lý do một dòng cho Mệnh đề 13.6. **`s01-02`:** ghi tên VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO, vì listing `s02-05` dùng chúng.
4. **`s03-02`:** thêm dòng "$K=4$, $p=\lceil\log_4 16\rceil=2$: $400\cdot5=2\,000$ lần truyền". **`s03-04`:** ghi chú cạnh biểu đồ "$b_b=2,4,6,8$: số đếm trên đĩa mô phỏng; công thức cho 2 728 ms vì đoạn 25 khối không chia hết cho 2".
5. **`s03-07` hoặc `s03-09`:** đưa lên mặt trang "$M=3$, khóa ngẫu nhiên: khoảng 67 đoạn, 7 lượt thay cho 8; 6 000 thay cho 6 800 lần truyền". Thêm dòng chi phí "đọc $r$ một lần, ghi các đoạn một lần: khoảng $2b_r$ lần truyền, như TẠO-ĐOẠN". Thêm vào listing `s03-05` dòng "SẮP-XẾP-NGOÀI: $L\leftarrow$ CHỌN-THAY-THẾ($r$, $Mf_r$) thay TẠO-ĐOẠN".
6. **`s04-02`:** đặt lớp 0 của lưới `luoi-theo-khoi` (2 nhóm × 3 khối, ô trống) cạnh công thức, kèm dòng "mỗi khối 2 bản ghi, $M=4$". Mỗi ô của lưới chính là một tập $B_j\bowtie C_k$.
7. **`s05-04`:** "$c_s=(h_i+2)(t_S+t_T)$: 4 nút và 2 khối bản ghi". Với hàng "2 sinh viên", ghi rõ "$r$ đã ở bộ nhớ: $2\cdot12{,}3=24{,}6$ ms so với quét 44 ms; thắng khi $n_r\le3$".
8. **`s05-06`, `s05-09`:**
   - thêm dòng đầu listing "nếu $r$, $s$ chưa sắp: SẮP-XẾP-NGOÀI";
   - đổi bảng chi phí sang dạng ký hiệu kèm số, ví dụ "sắp (Định lý 13.10) + ghi $b_r$: $6\,800+400$";
   - thêm hàng "đã sắp: 500 lần truyền, 500 lần định vị, 2 050 ms, thắng 4 810 ms của kết nối theo khối".
9. **`s05-10`:**
   - mở bằng dòng giới hạn "Kết nối trộn, $M=3$: 8 600 trong 9 100 lần truyền là để sắp";
   - ghi hàm băm "$h(v)$ = thứ tự chữ cái mod 3: $h(a)=1$, $h(b)=2$, $h(c)=0$";
   - thêm dòng "kết nối bằng chỉ cần cặp cùng giá trị gặp nhau, không cần thứ tự".
10. **`s05-13`:**
    - chú giải "$2n_h$: mỗi phân hoạch nhiều nhất một khối chưa đầy";
    - dẫn điều kiện bộ nhớ bằng một dòng "$n_h\ge b_s/M$ và $(n_h+1)b_b\le M$ ⇒ $M^2\gtrsim b_s b_b$";
    - "$b_b=\lfloor20/6\rfloor=3$".
11. **`s05-14`:** thêm hàng hay cột "theo khối, $M=20$: 2 500 lần truyền, 12 lần định vị, 298 ms" và câu diễn giải ở mục 3.2. Chuyển Ví dụ 13.18 (gấp 100 lần, $M=400$: 105 208 so với 42 082 ms) từ `s06-03` về đây làm trường hợp kết nối băm thắng (hình H6).
12. **`s05-15`:** ghi "$n_h=5$, $b_b=1$: mỗi $s_i$ 20 khối, mỗi $r_i$ 80 khối; 20 + 1 vào + 4 ra = 25" và lý do chọn 5 phân hoạch thay vì 4 (để $s_0$ vừa phần bộ nhớ còn trống).
13. **`s07-10`:** đưa định nghĩa "$q$ = số lượt phân hoạch" lên mặt trang.
14. **`s01-11`:** đổi cột thành `Hệ thống | Sắp xếp ngoài dùng cho | Kết nối dùng cho`, ghi bằng ngôn ngữ của truy vấn: `ORDER BY`, `GROUP BY`, `DISTINCT`, nạp hàng loạt B+-Tree; mọi truy vấn nhiều bảng, bộ tối ưu chọn thuật toán theo chi phí ước lượng. Rải các nhận xét "trong thực hành" về trang của từng thuật toán:
    - `s03-02`: `tuplesort.c` đọc trước theo lô;
    - `s04-06`: `join_buffer_size`;
    - `s05-17`: `nodeHashjoin.c` dựa trên kết nối băm lai;
    - `s06-02`: kết nối thích ứng.

### B. Sửa trình tự và các trang đánh giá

15. **Đổi thứ tự mạch 2** thành `s02-04` (listing chính) → `s02-06` (chạy tay các lượt) → `s02-05` (listing TRỘN-NHIỀU-ĐƯỜNG) → `s02-07` (chạy tay trộn), để mỗi chạy tay đứng ngay sau listing của nó.
16. **`s02-08`, `s04-06`:** viết lại thành bẫy cài đặt.
    - Sắp xếp: lượt cuối không ghi ra đĩa; nhóm cuối có thể ít hơn $K$ đoạn, kể cả một đoạn; $b_r\le M$ thì sắp một lần; chỉ số đoạn trong bộ heap vừa để biết nạp lại đoạn nào vừa để không phải so hai bản ghi.
    - Kết nối theo khối: mỗi nhóm phải quét $s$ từ khối đầu (phi ví dụ bỏ sót d8N, d13N); nhóm cuối ngắn hơn.
17. **`s02-11`, `s04-08`:** thêm một dòng đánh giá.
    - Sắp xếp: "Bộ nhớ $M$ khối; chi phí không phụ thuộc thứ tự đầu vào: tốt nhất = xấu nhất."
    - Kết nối theo khối: "Tốt nhất $b_r\le M-2$: $b_r+b_s$, 2 lần định vị; xấu nhất $M=3$; luôn $n_r n_s$ lần tính $\theta$."
18. **`s04-01`:** đưa Mệnh đề 13.19 lên mặt trang ở hàng tính chất 3, hoặc mở mạch 5 bằng hình H5.
19. **`s04-10`:** thêm cột lần truyền và lần định vị; thêm dòng đối chiếu "vòng lặp lồng: bảng đăng ký học ngoài nhanh hơn; theo khối: ngược lại".
20. **`s06-02`:** khôi phục cột "Chọn khi" của Bảng 2 trong ghi chú thay cho "Bảo đảm" (hiện cột này chứa chi phí như "$n_r$ lần tra", "đọc ghi ba lần"). Thêm hàng vòng lặp lồng.
21. **`s06-03`:** trả lời đúng dạng câu hỏi `s01-05` bằng bảng 2 × 2 (hình H7).

### C. Hình đề xuất

- **H1 — Thẻ hai bảng mẫu** (`s01-05`).
  - Hai dải ngang cùng tỉ lệ: "bảng sinh viên: 5 000 bản ghi, 50 mỗi khối, 100 khối" và "bảng đăng ký học: 10 000 bản ghi, 25 mỗi khối, 400 khối, thứ tự chèn".
  - Trên dải 400 khối là một tam giác B+-Tree "cao 4, không phân cụm" với vài mũi tên tỏa tới các khối rải rác.
  - Bên phải hai hộp bộ nhớ cùng tỉ lệ: 3 ô ("0,75 % bảng") và 25 ô ("6,25 %").
  - Chú thích: "trung bình 2 lượt đăng ký mỗi sinh viên".
- **H2 — Bảng điểm chạy suốt bài.**
  - Biểu đồ thanh ngang, trục logarit từ 10 tới 300 000 ms, hai cột "sắp" và "kết nối".
  - Xuất hiện ở trang cuối của mỗi mạch thuật toán (`s02-11`, `s03-09`, `s04-10`, `s05-17`); mỗi lần thêm một thanh mới viền đậm.
  - Sắp: 41 000 → 25 752 ($M=3$) và 1 848 ($M=25$) → 1 288.
  - Kết nối: 220 410 → 4 810 ($M=3$) và 298 ($M=20$) → các cải tiến.
  - Mỗi thanh chia hai phần "định vị" và "truyền" kèm nhãn chữ.
  - Hình này nối các mạch và trả lời dần câu hỏi trung tâm.
- **H3 — Đường đi của đầu đọc** (`s02-10` hoặc `s03-01`).
  - Một dải đĩa có ba vùng "đoạn 1", "đoạn 2", "đoạn mới".
  - Hàng trên, $b_b=1$: mũi tên zíc zắc đoạn 1 → đoạn 2 → đoạn mới → đoạn 1…, mỗi bước đánh số, nhãn "mỗi khối: 1 lần định vị".
  - Hàng dưới, $b_b=5$: mũi tên nhảy theo lô 5 khối, nhãn "mỗi lô: 1 lần định vị".
  - Hình làm quy tắc đếm ở đề xuất 2 thành thứ nhìn thấy được.
- **H4 — Xe ủi tuyết bản mở** (`s03-09`, thay hoặc bổ sung hình tròn).
  - Trục ngang là vị trí trên vòng, đã duỗi thẳng; trục dọc là độ dày tuyết.
  - Hình tam giác từ 0 (ngay sau xe) tới đỉnh (ngay trước xe), nhãn "lớp tuyết = $m$ (bộ nhớ)".
  - Hình chữ nhật viền đứt cùng đáy, cùng chiều cao, nhãn "tuyết rơi mỗi vòng = $2m$ = một đoạn".
  - Chú thích "tam giác bằng nửa hình chữ nhật".
- **H5 — Ba cách tìm cặp khớp mà không quét lại $s$** (`s05-01` hoặc trang tiêu đề mạch 5). Ba ô ngang dùng chung $r$, $s$ nhỏ, cùng dòng chân "cặp khớp ⇒ cùng giá trị $g(A)$" (Mệnh đề 13.19):
  - *tra chỉ mục* ($g(v)=v$, đi qua cây), cần "chỉ mục";
  - *sắp rồi trộn* (các giá trị bằng nhau nằm liền), cần "thứ tự";
  - *băm* ($g=h$, ba thùng), cần "phép so bằng, $M\gtrsim\sqrt{b_s b_b}$".
- **H6 — Khi nào kết nối băm thắng** (`s05-14`).
  - Hai nhóm cột theo cặp quan hệ: "bảng mẫu, $M=20$" (theo khối 298 ms, băm 1 576 ms) và "gấp 100 lần, $M=400$" (theo khối 105 208 ms, băm 42 082 ms).
  - Mỗi cột chia hai phần định vị và truyền.
  - Nhãn: "$\ell=6$: theo khối thắng nhờ ít định vị" và "$\ell=26$: băm thắng nhờ ít truyền".
- **H7 — Trả lời câu hỏi trung tâm** (`s06-03`).
  - Bảng 2 × 2: hàng "sắp", "ghép"; cột $M=3$, $M=25$.
  - Mỗi ô ghi thuật toán tốt nhất, ms và "số lần mỗi khối được truyền".
  - Ví dụ: sắp với $M=25$, $b_b=5$ là 2 000/400 = 5 lần; ghép theo khối với $M=25$ là 2 100/500 ≈ 4,2 lần.
  - Dòng kết luận nối về luận đề ở bìa: "vài lần".
- **H8 — Chạy tay kết nối trộn bằng hình** (`s05-07`).
  - Biến `ket-noi-tron-slide.svg` thành chồng lớp: mỗi fragment dời hai con trỏ $u_r$, $u_s$, tô nhóm $G_s$ hiện tại, vẽ đường ghép mới.
  - Bảng vết giữ thu nhỏ bên dưới.
  - Tương tự, `s02-07` có thể dùng hình hai đoạn có con trỏ, hộp heap hai phần tử và đoạn ra dài dần.
- **H9 — Đồ thị cho `s07-12`.**
  - Hai đường theo $M=3..8$: theo khối (126 480 → 21 252 ms) và băm (169 970 → 56 810 ms).
  - Vạch ngang nhãn "băm $\ge$ 19 090 ms".
  - Cho thấy hai đường không cắt nhau: kết luận theo lần truyền đảo chiều khi tính thời gian.

### D. Sửa cho nhất quán giữa kế hoạch và mặt trang

- Bảng mạch ghi đầu ra mạch 1 có 58 ms, mạch 5 có 2 050 ms; không trang nào có hai số này. Đưa lên trang hoặc sửa bảng mạch.
- Bảng thuật ngữ ghi VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO ở `s01-02`; mặt trang không có.
- Bảng kết quả chính hứa lý do một dòng cho Mệnh đề 13.6 và một dòng tính đúng cho Mệnh đề 13.26; mặt trang không có.
- `s02-08` ghi "bốn điểm", trang có ba.
- `s06-01` hàng "chọn thay thế": giả thiết "khóa ngẫu nhiên" chỉ cần cho kết quả "trung bình $2M$"; kết quả "đoạn $\ge M$ khối" không cần giả thiết này.
- `s06-04` lời giải (c) "$b_b$ có thời gian nhỏ nhất" là câu lặp nghĩa. Nên viết "thử các $b_b$ có cùng $p$, chọn $b_b$ lớn nhất trước khi $p$ tăng".

---

## 5. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

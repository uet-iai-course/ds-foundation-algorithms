# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Bài tập trên lớp", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 7,0; Trực quan hóa 5,0; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Bài tập trên lớp", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 7 "Bài tập trên lớp" (Bài 13)

Tôi đã đọc `storyboard-mach.md`, phần chung `storyboard-chung.md` và các mục của `ghi-chu.md` mà mạch này dùng: ĐL 13.10, MĐ 13.13, MĐ 13.22, HQ 13.23, MĐ 13.28, MĐ 13.32 và NX 13.33. Tôi tính lại mọi số trên mặt trang và tất cả đều khớp, kể cả bảng sáu hàng ở `s07-12` và bảng $M=30$ ở `s07-13`. Vì vậy các góp ý dưới đây chỉ nói về cách trình bày, không có lỗi số học. Mã trang viết tắt `s07-xx` là `lec13-s07-xx`.

---

## 1. Kể lại như sinh viên

*Tôi đóng vai một sinh viên học phần lần đầu và chỉ đọc mục "Mặt trang" cùng hình dự kiến.*

### 1.1. Ý đồ của phần này

"Phần này cho em ba bài tính. Bài đầu tính thời gian sắp một quan hệ 40 GB trên đĩa từ với hai cỡ lô, $b_b=1$ và $b_b=100$. Bài hai tính lại phép sắp đó trên bộ nhớ flash. Bài ba so ba cách kết nối hai quan hệ $r_1$, $r_2$ khi bộ nhớ $M$ thay đổi. Phần này đi từ sắp xếp sang kết nối và từ đĩa từ sang flash."

- **Vì sao cần giải quyết:** không rút ra được từ trang chiếu (`s07-00`). Trang tiêu đề chỉ nói "tính chi phí… và so…". Các từ khóa ở đó ("đổi dữ kiện · số lượt trộn · đĩa từ và flash · ngưỡng bộ nhớ") kể ra thao tác, không nêu câu hỏi.
- Mãi tới `s07-03` ("định vị chiếm 94%") và `s07-06` ("$t_S/t_T=2$, đĩa từ: 50") em mới đoán ra sợi chỉ chung: **chỉ đếm lần truyền thì chưa đủ, tỉ lệ $t_S/t_T$ mới quyết định nên chọn gì.**
- Đến `s07-12` em thấy kết luận đổi chiều nhưng không có trang nào nói ra ý chung này. Ba bài vì thế giống ba bài rời nhau.

### 1.2. Từng phương pháp

**(1) Sắp xếp–trộn ngoài bộ nhớ, $b_b=1$ (`s07-02`, `s07-03`)**
- **Ý tưởng:** "Chia quan hệ thành $D=1\,000$ đoạn rồi trộn các đoạn lại." Câu này lấy được từ dòng "số đoạn $D$" ở `s07-02`.
- **Từng bước bằng lời:** không rút ra được từ trang chiếu (`s07-02`, `s07-03`).
  - Trang không nói mỗi đoạn dài $M$ khối và được sắp trong bộ nhớ.
  - Trang không nói mỗi lượt trộn $K$ đoạn một lúc.
  - `s07-03` viết "$K=9\,999\ge D$" nhưng không định nghĩa $K=M-1$. Em không biết vì sao $K\ge D$ lại cho $p=1$.
- **Vì sao giải được vấn đề:** không rút ra được (`s07-03`).
- **Khác cách trước ở đâu:** không áp dụng, vì đây là thuật toán đầu tiên của mạch.

**(2) Sắp với lô $b_b=100$ (`s07-04`)**
- **Ý tưởng:** "Đọc mỗi lần 100 khối liền nhau, nên ít lần định vị hơn." Em chỉ đoán được ý này nhờ hình hai thanh, trong đó phần định vị co lại.
- **Từng bước:** em thấy $K=\lfloor10^4/100\rfloor-1=99$ và $p=2$, tức thêm một lượt. Phần còn lại không rút ra được từ trang chiếu (`s07-04`):
  - vì sao chia cho $b_b$ rồi trừ 1, tức lô ra chiếm một phần bộ nhớ;
  - vì sao số lần định vị mỗi lượt là $\lceil b_r/b_b\rceil$;
  - trang không nêu tên MĐ 13.13. Dòng "Nhắc lại" ở `s07-03` chỉ nhắc ĐL 13.10, mà định lý này giả thiết $b_b=1$.
- **Khác cách (1):** ít định vị hơn và nhiều lượt hơn. Em kể được điều này nhờ hình `sap-40gb-slide.svg`.

**(3) Cùng phép sắp trên flash (`s07-05`, `s07-06`)**
- Em kể lại được: thuật toán không đổi, chỉ $t_T$, $t_S$ đổi. Lần này $b_b=1$ lại nhanh hơn khoảng 1,2%.
- **Vì sao đổi chiều:** em chỉ có gợi ý "$t_S/t_T=2$ (đĩa từ: 50)". Trang không nói thẳng cơ chế "thêm một lượt tốn 200 s truyền, chỉ bớt được 194 s định vị" (`s07-06`).

**(4) Kết nối vòng lặp lồng theo khối (`s07-08`)**
- **Ý tưởng, từng bước, ý nghĩa của $\ell$, vì sao chia cho $M-2$, vì sao $2\ell$ lần định vị:** không rút ra được từ trang chiếu (`s07-08`). Trang chỉ có bảng công thức.
- **Ý câu "$M=8$: đặt $r_2$ ngoài ít hơn":** không rút ra được (`s07-08`). Mục đích của trang là cho thấy HQ 13.23 cần giả thiết chia hết, nhưng mặt trang không nhắc quy tắc "quan hệ ít khối hơn làm ngoài". Em không biết vì sao kết quả này đáng chú ý.

**(5) Kết nối trộn khi chưa sắp (`s07-09`)**
- **Ý tưởng:** "Sắp cả hai quan hệ, ghi bản đã sắp ra, rồi trộn." Em rút ra được từ ba hàng của bảng.
- **Vì sao hàng "sắp và ghi $r_1$" là $1\,600p_1+1\,600$:** không rút ra được (`s07-09`). Em không tách được phần sắp, $800(2p_1+1)$, với phần ghi bản đã sắp, $800$.

**(6) Kết nối băm (`s07-10`)**
- **Ý tưởng:** "Băm $r_1$ thành $n_h$ phần cho mỗi phần vừa bộ nhớ." Em rút ra được một phần từ "$n_h=\lceil800/M\rceil$".
- Những chỗ sau không rút ra được từ trang chiếu (`s07-10`):
  - vì sao điều kiện là $n_h+1\le M$, tức một khối vào và $n_h$ khối ra;
  - phân hoạch đệ quy là gì;
  - $q$ nghĩa là gì. Storyboard ghi rõ "nói ở ghi chú diễn giả";
  - vì sao chi phí có dấu "$\le$".
- **Khác kết nối theo khối:** không quét lại $r_2$ nhiều lần, nhưng mỗi khối bị đọc, ghi, rồi đọc lại. Ý này không có trên trang (`s07-10`).

**(7) So sánh ở câu (d) (`s07-11`, `s07-12`)**
- Em kể lại được kết quả: tính theo số lần truyền thì băm ít hơn khi $M\le201$. Tính theo thời gian thì theo khối nhanh hơn ở mọi $M$.
- **Vì sao kết luận đảo chiều:** em chỉ thấy "băm: ít nhất 4 600 lần định vị". Con số 4 600 lấy ở đâu thì không rút ra được (`s07-12`). Lập luận kẹp "băm luôn $\ge19\,090$ ms, theo khối từ $M=9$ đã $\le18\,250$ ms" cũng không được nói ra.

### 1.3. Từng công thức chính

| Công thức (trang) | Em kể được gì | Phần không rút ra được |
|---|---|---|
| $\tC p=\lceil\log_{M-1}(b_r/M)\rceil$ (`s07-03`) | "số lượt trộn" | Mỗi thành phần đo gì: $b_r/M$ là số đoạn, cơ số $M-1$ là số đoạn trộn một lúc. Trang thiếu dòng "mỗi lượt chia số đoạn cho $M-1$" (`s07-03`) |
| $b_r(2p+1)$ lần truyền (`s07-03`) | "khoảng 3 lần số khối" | Trang không tách thành tạo đoạn $2b_r$, các lượt giữa $2b_r(p-1)$ và lượt cuối $b_r$ (`s07-03`) |
| $2D+b_r(2p-1)$ lần định vị (`s07-03`) | — | $2D$ là đọc, ghi mỗi đoạn liền một mạch. $b_r(2p-1)$ là mỗi khối trong lượt trộn tốn một lần định vị (`s07-03`) |
| $K=\lfloor M/b_b\rfloor-1$ (`s07-04`) | — | Phần "$-1$" là lô ra (`s07-04`) |
| $\lceil b_r/b_b\rceil(2p-1)$ (`s07-04`) | — | Mỗi lô một lần định vị (`s07-04`) |
| truyền $\cdot t_T$ + định vị $\cdot t_S$ (`s07-03`, `s07-04`, `s07-06`) | kể được, nhờ màu và dòng thay số | — |
| $\ell=\lceil800/(M-2)\rceil$; $1\,500\ell_1+800$; $2\ell_1$ (`s07-08`) | — | $\ell$ là số nhóm, cũng là số lần quét $r_2$. $800$ là đọc $r_1$ một lần. $2\ell$ là mỗi nhóm một lần định vị khi nạp nhóm và một lần khi quét (`s07-08`) |
| $1\,600p_1+1\,600$; $2\lceil800/M\rceil+1\,600p_1$ (`s07-09`) | "sắp và ghi" | Cách tách thành phần (`s07-09`) |
| $\lceil800/M\rceil+1\le M$ (`s07-10`) | "ngưỡng" | Vì sao cộng 1 (`s07-10`) |
| $6\,900+4\lceil800/M\rceil$; $4\,600+4\lceil800/M\rceil$ (`s07-10`) | — | $3(b_1+b_2)$ là đọc, ghi, đọc lại. $4n_h$ là các khối chưa đầy. Dấu "$\le$" (`s07-10`) |
| $4\,600q+2\,300$; $q=\lceil\log_{M-1}(800/M)\rceil$ (`s07-10`) | — | Toàn bộ (`s07-10`) |
| $158\ell_1+80$ (`s07-12`) | kể được, vì có dòng thay số | — |

**Tổng kết phần kể lại:** sinh viên kể được *kết quả*. Sinh viên không kể được *vì sao* ba bài đứng cạnh nhau, cũng không kể được từng số hạng chi phí đến từ bước nào của thuật toán. Mạch đang dựa hoàn toàn vào trí nhớ về mạch 2–5. Trên mặt trang chỉ còn công thức, không còn ý tưởng và tên bước.

---

## 2. Kiểm trình tự NT-DSFA-14

Mạch 7 là recitation. Bước 10 "bài tập cuối mạch" của trình tự chính là nó, nên các bước 2–9 không áp dụng đầy đủ. Dù vậy, mỗi bài tập vẫn cần đi lại một vòng thu gọn: bài toán, nhắc ý tưởng và tên bước, tính, đánh giá, kết luận. Các chỗ lệch:

| # | Bước NT-DSFA-14 | Chỗ lệch | Trang |
|---|---|---|---|
| L1 | Bài toán (vì sao cần) | Mạch không có câu hỏi chung, và không nối với câu hỏi trung tâm "đọc ghi đĩa bao nhiêu lần, và tốn bao lâu". Trang tiêu đề nêu thao tác, không nêu vấn đề | `s07-00` |
| L2 | Ứng dụng thực tế | Không trang nào nối kết quả với hệ thống thật. Ghi chú có sẵn hai nguồn dùng được: `tuplesort.c` đọc trước cho mỗi đoạn khoảng `work_mem` chia cho số đoạn, đúng vai của $b_b$ (ghi chú §3.2); MySQL 8.0.20 thay vòng lặp lồng theo khối bằng kết nối băm (ghi chú §1.3) | `s07-04`, `s07-13` |
| L3 | Ý tưởng (nhắc lại) | Chỉ `s07-03` có "Nhắc lại", và chỉ nhắc ĐL 13.10. Các kết quả sau được dùng mà không nêu tên hay ý: MĐ 13.13 (`s07-04`), MĐ 13.22 và HQ 13.23 (`s07-08`), MĐ 13.28(c) (`s07-09`), MĐ 13.32 và NX 13.33 (`s07-10`) | `s07-04`, `s07-08` … `s07-10` |
| L4 | Mã giả: tên bước, gọi lại | Không số hạng chi phí nào gắn với tên bước của listing (*tạo đoạn*, *lượt trộn j*, *lượt cuối*, *nạp nhóm*, *quét s*, *phân hoạch*, *dựng*, *dò*). Mạch 2–5 đã đặt các tên này để gọi lại | `s07-03`, `s07-04`, `s07-08` … `s07-10` |
| L5 | Số liệu hiện dần theo lượt bấm | Mục 0, điểm 5 cấm fragment ngoài trang ▶, nên mọi trang lời giải hiện đáp án cùng lúc với phép tính. Tệ nhất là `s07-11`: đề câu (d) và lời giải nằm chung một trang, trái mẫu "trang đề, rồi trang lời giải" của chính mạch này | `s07-11` (và mọi trang lời giải) |
| L6 | Ví dụ trước, tổng quát sau | Câu (a)–(c) viết theo $M$ tổng quát nhưng thay số ở những $M$ khác nhau: $M=8$ ở `s07-08`, không thay số ở `s07-09` dù "việc của sinh viên" là thay $M=30$, $M=28/29$ ở `s07-10`. Trường hợp cụ thể $M=30$ cho cả ba cách lại chỉ đến ở cuối (`s07-13`), sau phần tổng quát (d) | `s07-08` … `s07-13` |
| L7 | Đánh giá: tốt nhất, xấu nhất, giả thiết | Dấu "$\le$" ở chi phí băm (`s07-10`, `s07-11`, `s07-13`) không được giải thích là do khối chưa đầy. Chi phí phân hoạch đệ quy bỏ qua khối chưa đầy và lần định vị của *dựng*, *dò* (NX 13.33) mà mặt trang không ghi giả thiết. Giả thiết chia hết của MĐ 13.13 ở 13.7 ($10^4/100$) cũng không được kiểm | `s07-04`, `s07-10` |
| L8 | Cải tiến | `s07-13` chỉ có một dòng về $b_b=11$, không giải thích vì sao chọn 11: $(n_h+1)b_b=9\cdot11=99\le100$ | `s07-13` |
| L9 | Kết thúc mạch | Không có câu kết luận chung cho ba bài. Mạch dừng ở bảng kiểm tra $M=30$ | `s07-13` |

---

## 3. Vấn đề và đề xuất theo thứ tự ưu tiên

### Ưu tiên 1: đặt câu hỏi chung cho mạch và đóng lại ở cuối (L1, L9)

- **`s07-00`:** đổi `p.strand-lead` thành câu hỏi, chẳng hạn: "Đếm lần truyền có đủ để chọn cỡ lô và chọn cách kết nối không?" Đổi `strand-keys` thành "đĩa từ: định vị đắt · flash: định vị rẻ · lần truyền hay thời gian".
- **`s07-13`:** thêm một dòng cuối "**Kết luận:**", ví dụ: "Cả ba bài: số lần truyền chọn một đằng, thời gian chọn một nẻo khi $t_S/t_T$ lớn. Chọn $b_b$ và thuật toán theo $t_S/t_T$." Nếu vượt trần chữ, bỏ dòng $b_b=11$ xuống ghi chú diễn giả.

### Ưu tiên 2: một hình "sơ đồ lượt" cho 13.7 (L3, L4, kể lại 1.2(1)(2))

**Hình mới `sap-40gb-luot-slide.svg`**, đặt ở `s07-03`. Trang này hiện không có hình. Hình có hai hàng cùng trục ngang:
- **Hàng "$b_b=1$":** hộp "10⁷ khối" → mũi tên *tạo đoạn* → hộp "1 000 đoạn, mỗi đoạn 10⁴ khối" → mũi tên *lượt cuối* với nhãn "trộn 1 000 đường" → "kết quả".
  - Dưới mũi tên đầu ghi "đọc + ghi". Dưới mũi tên sau ghi "chỉ đọc".
  - Một hộp nhỏ "bộ nhớ 10⁴ khối" tô đậm 1 001 ô và để trống phần còn lại, nhãn "9 000 khối rỗi". Đây chính là lý do để thử lô lớn hơn.
- **Hàng "$b_b=100$":** "1 000 đoạn" → *lượt trộn 1*, nhãn "trộn 99 đường" → "11 đoạn" ($\lceil1\,000/99\rceil=11$) → *lượt cuối* → "kết quả".
  - Mũi tên của lượt giữa viền đậm, nhãn "thêm 1 lượt".

Sinh viên nhìn hình là kể được ba điều: các bước, vì sao $p$ tăng từ 1 lên 2, và vì sao dùng lô lớn hợp lý.

Mặt trang `s07-03` cũng cần sửa dòng "Nhắc lại" để nhắc cả hai kết quả:
- "Nhắc lại: $\tC p=\lceil\log_K D\rceil$, $K=\lfloor M/b_b\rfloor-1$ (MĐ 13.13; $b_b=1$ cho ĐL 13.10)."
- Thêm chú giải dưới khối `aligned`: "định vị: $2D$ *tạo đoạn* · $b_r(2p-1)$ một lần mỗi khối ở *lượt trộn*". Chú giải này dùng đúng tên bước của listing ở `s02-04`.

Trang sẽ thành trang có hình, trần 30 chữ. Hiện khoảng 24 chữ, nên cần rút dòng "Lời giải" về "53 010 s; định vị chiếm 94%".

### Ưu tiên 3: hình "được, mất" thay cho phần chỉ ghi số ở `s07-06` (kể lại 1.2(3))

Hình `sap-40gb-flash-slide.svg` hiện chỉ vẽ lại hai thanh cho flash. Nếu vẽ cùng tỉ lệ với `s07-04` thì thanh flash (500 s) gần như vô hình bên cạnh 53 010 s. Đề xuất đổi thành **biểu đồ thác hai nhóm** "đổi $b_b=1$ sang $b_b=100$":

| Thiết bị | Thêm 1 lượt truyền | Bớt định vị | Chênh |
|---|---|---|---|
| đĩa từ | +2 000 s | −48 500 s | −46 500 s (nhanh hơn) |
| flash | +200 s | −194 s | +6 s (chậm hơn) |

Mỗi nhóm có ba thanh. Thanh "thêm lượt" màu `term-a`, thanh "bớt định vị" màu `term-b`, thanh "chênh" viền đậm. Hai nhóm vẽ trên hai trục riêng, ghi rõ đơn vị. Nhãn "thêm lượt", "bớt định vị", "chênh" đều ≤ 5 âm tiết.

Dòng lời giải đổi thành: "Thêm một lượt tốn $2\cdot10^7$ lần truyền. Đĩa từ: bù được vì $t_S/t_T=50$. Flash: không bù được vì $t_S/t_T=2$." Câu này đưa cơ chế vào chữ chứ không để sinh viên tự suy.

### Ưu tiên 4: 13.9 có 7 trang, 26 phút mà không có hình nào

**(a) Hình chính cho câu (d)**, đề xuất đặt ở `s07-12`, có thể kèm bản rút gọn ở `s07-11`. Gồm hai bảng con xếp chồng, cùng trục ngang $M$ thang log từ 3 đến 799.

- **Bảng con trên, "lần truyền"** (trục dọc thang log):
  - Đường bậc thang "theo khối": 1 200 800 ($M=3$), 201 800 ($M=8$), 44 300 ($M=30$), 14 300 ($M=100$), 6 800 ($M=202$), 3 800 ($M=799$).
  - Đường "băm": 43 700 ($M=3$), 16 100 ($M=8$), 11 500 ($M=28$). Đường tụt xuống 7 012 tại $M=29$, chỗ này đánh dấu vạch đứng đứt nét "hết đệ quy", rồi gần như phẳng ở khoảng 6 900–6 932.
  - Hai đường cắt nhau tại vạch đứng "$M=202$", có nhãn "đổi chỗ".
- **Bảng con dưới, "thời gian (ms)":**
  - Đường "theo khối": 126 480, 21 252 ($M=8$), 18 250 ($M=9$), 4 662 ($M=30$), 1 502 ($M=100$).
  - Đường "băm": 169 970 ($M=3$), 56 810 ($M=8$), 37 950 ($M=28$), 19 549 ($M=29$).
  - Thêm một đường ngang đứt nét "băm ≥ 19 090".
  - Hai đường không cắt nhau. Nhãn "không đổi chỗ".

Câu khẳng định trên mặt trang: "Theo lần truyền, hai cách đổi chỗ ở $M=202$. Theo thời gian, theo khối luôn nhanh hơn." Bảng sáu hàng chuyển xuống ghi chú diễn giả, hoặc giữ ba hàng $M=3, 8, 9$ để trang không vượt trần 30.

**(b) Hình nhỏ cho câu (a)**, đặt ở `s07-08`, giải thích phản ví dụ HQ 13.23 bằng phép chia nhóm. Hai dải ngang cùng tỉ lệ:
- dải "$r_1$: 800 khối" cắt thành 133 nhóm 6 khối cộng một nhóm cuối "2 khối", viền đậm, nhãn "nhóm thiếu";
- dải "$r_2$: 1 500 khối" cắt thành 250 nhóm đủ.

Dưới mỗi dải ghi "quét $r_2$: 134 lần" và "quét $r_1$: 250 lần". Thêm dòng chữ: "Quy tắc 'ít khối làm ngoài' (HQ 13.23) cần $M-2$ chia hết $b_1$; $M=8$: 6 không chia hết 800." Thêm một dòng chú giải: "$\ell$ = số nhóm = số lần *quét s*; $2\ell$: mỗi nhóm một lần định vị khi *nạp nhóm* và một lần khi *quét s*."

**(c) Hình ngưỡng bộ nhớ cho câu (c)**, đặt ở `s07-10`. Hai hàng ô vuông:
- "$M=28$": cần 29 ô "ra" cộng 1 ô "vào", tức 30 ô, vượt khung 28 ô, nhãn "thiếu 2";
- "$M=29$": 28 ô "ra" cộng 1 ô "vào" vừa khung 29 ô.

Hình này trả lời câu "vì sao cộng 1". Định nghĩa của $q$ chuyển từ ghi chú diễn giả lên mặt trang: "$M\le28$: phân hoạch nhiều lượt, mỗi lượt chia mỗi phần thành $M-1$ phần; $q$ = số lượt."

Thêm chú giải cho hàng $M\ge29$: "$3(b_1+b_2)$: *phân hoạch* đọc, ghi; *dựng*/*dò* đọc lại · $4n_h$: khối chưa đầy (nên '$\le$')." Thêm một dòng "Giả thiết:" cho hàng đệ quy: "bỏ qua khối chưa đầy và định vị của *dựng*/*dò*."

### Ưu tiên 5: tách thành phần chi phí ở `s07-09` (kể lại 1.3)

Tách mỗi hàng "sắp và ghi" thành hai hàng: "sắp $r_1$ (ĐL 13.10)" là $800(2p_1+1)$, và "ghi bản đã sắp" là $800$. Bảng có năm hàng, như Ví dụ 13.14 của ghi chú. Thêm dòng "$M=30$: $p_1=1$, $p_2=2$; 14 500 lần truyền, 10 054 lần định vị" để "việc của sinh viên" (thay $M=30$) có đáp án ngay trên trang (L6).

### Ưu tiên 6: trình tự trong 13.9 (L5, L6)

- **Giữ một giá trị $M$ chạy suốt.** Mỗi trang (a), (b), (c) kết bằng một dòng "$M=30$: …" lấy từ `s07-13`. Như vậy câu (d) đến sau một ví dụ cụ thể chung. Riêng `s07-08` giữ thêm dòng $M=8$ cho phản ví dụ.
- **Tách đề câu (d) khỏi lời giải.** Cách tôi khuyên: rút đề (d) về một câu ngắn trên `s07-07`, khoảng 8 chữ, ví dụ "(d) so (a) với (c): lần truyền, rồi thời gian." Muốn vậy, bảng dữ kiện $r_1$, $r_2$ đổi sang dạng một dòng "$b_1=800$, $b_2=1\,500$ khối", dù như thế mất bước đổi dữ kiện của sinh viên. Nếu không được, đặt "**Câu hỏi (d):**" ở đầu `s07-11` và để giảng viên dừng trước khi chỉ vào bảng. Khi đó ghi quyết định này vào mục 12 như một ngoại lệ có chủ ý.
- **Đổi vai `s07-13`.** Trang này đang là "kiểm tra $M=30$". Khi số $M=30$ đã nằm sẵn trên từng trang (a)–(c), `s07-13` có thể đổi thành trang tổng hợp: bảng $M=30$ ba cách, dòng $b_b=11$ (giải thích $9\cdot11\le100$) và dòng "Kết luận:" (Ưu tiên 1).

### Ưu tiên 7: ứng dụng thực tế (L2)

- **`s07-04`:** thêm một dòng "Trong PostgreSQL, `tuplesort.c` đọc trước cho mỗi đoạn khoảng `work_mem`/số đoạn: đó là $b_b$." Nguồn: ghi chú §3.2.
- **`s07-13`, ghi chú diễn giả:** đặt câu hỏi thảo luận "MySQL 8.0.20 bỏ vòng lặp lồng theo khối để dùng băm (ghi chú §1.3). Kết quả của 13.9(d) có mâu thuẫn không?" Gợi ý trả lời: với $M=100$, băm tốn 6 932 lần truyền, theo khối tốn 14 300. Băm thắng khi lần định vị rẻ hoặc $b_b$ lớn, đúng kết luận ở Ví dụ 13.16 (băm thắng khi $\ell\gg3$).

### Ưu tiên 8 (tùy chọn): câu hỏi mở rộng nối với mạch 3

Hình `thoi-gian-theo-bb-slide.svg` ở `s03-04` cho thấy thời gian theo $b_b$ có dạng chữ U. Có thể hỏi thêm ở ghi chú diễn giả `s07-04`: "Có $b_b$ nào tốt hơn 100 không?"

Tôi tính tay $b_b=250$:
- $K=39$; $39^2=1\,521\ge1\,000$ nên $p=2$;
- định vị: $2\,000+40\,000\cdot3=122\,000$ lần, tức 610 s;
- truyền: 5 000 s;
- tổng 5 610 s, nhanh hơn 6 510 s;
- giả thiết chia hết của MĐ 13.13 đều thỏa: $10^4/250=40$, $390\,000/250=1\,560$.

Số này không có trong `exercises.md`. Cần chạy lại bằng `chi_phi.py` trước khi dùng.

---

## 4. Ghi chú nhỏ

- `s07-03`: "$K=9\,999$" xuất hiện mà chưa được định nghĩa. Thêm "$K=M-1$" vào dòng "Nhắc lại" (đã gộp vào Ưu tiên 2).
- `s07-04`: thêm nhãn "×8,1" giữa hai thanh của `sap-40gb-slide.svg` để hình tự nói kết luận.
- `s07-08` và `s07-12`: "việc của sinh viên" (thay $M=8$, tính hàng $M=4$) bị lộ đáp án ngay trên trang. Hoặc chấp nhận và ghi vào mục 12, hoặc để trống ô đáp án của một hàng rồi điền ở ghi chú diễn giả.
- `s07-12`: viết rõ lập luận kẹp, ví dụ "Băm: *phân hoạch* tốn một lần định vị mỗi khối, nên ≥ 4 600 lần, ≥ 19 090 ms ở mọi $M$. Theo khối: ≤ 18 250 ms từ $M=9$." Thiếu câu này, kết luận "mọi $M$" dựa trên bảng sáu hàng chỉ là quan sát.
- Màu `\tD` cho $\ell$ ở `s07-08` chỉ hợp lệ theo NT32 khi trang có biểu diễn thứ hai của $\ell$. Hình đề xuất ở Ưu tiên 4(b) đáp ứng điều kiện này.

---

## 5. Chấm điểm

Điểm "Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9 vì phần Kể lại như sinh viên có nhiều chỗ "không rút ra được từ trang chiếu": lý do của mạch, và các bước của sáu thuật toán được dùng. Điểm "Liên kết ví dụ–toán" dưới 9 vì ý 3 không làm được đầy đủ: phần lớn số hạng chi phí không gắn với bước của thuật toán. Các phép thay số thì đúng và trình bày từng dòng rõ ràng, nên các tiêu chí tính toán không thấp.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 6,5 |

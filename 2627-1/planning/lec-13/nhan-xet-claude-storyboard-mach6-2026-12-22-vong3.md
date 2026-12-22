# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 7,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà lần 3: storyboard Bài 13, mạch 6 "Tổng kết" (`lec13-s06-00` … `lec13-s06-07`)

Bản này sửa được ba chỗ lớn mà lần trước còn thiếu:

- **Câu hỏi trung tâm đã có trên mặt trang.** Nó nằm ở tiêu đề `s06-03`.
- **Đã có hình giải thích vì sao thuật toán thắng thay đổi.** Hình mới `chon-ket-noi-slide.svg` vẽ thanh chồng hai phần truyền và định vị, có ô "gấp 100 lần" và dải thời gian sắp.
- **Câu sai "theo khối thắng khi $\ell$ nhỏ" đã bỏ.** Mâu thuẫn giữa `s06-02` và `s06-05` câu 3 nay thành một phép đối chiếu nhất quán.

Còn bốn chỗ hổng:

1. **Chưa có quy tắc chọn thuật toán.** Mạch hứa ở `s06-00` là "chọn thuật toán… theo kích thước, bộ nhớ, chỉ mục và điều kiện kết nối", nhưng chưa trang nào giữ lời hứa đó.
2. **Hai bảng vẫn thiếu đơn vị và còn ký hiệu chưa định nghĩa**: $c_s$, $n_h$, $b_{r_0}$, $m$.
3. **Không câu tự kiểm tra nào kiểm bài học chính của `s06-03`.**
4. **Lời giải 13.6 hiện cùng lúc với đề**, nên sinh viên không thể "trả lời trước khi xem lời giải".

Bản sửa còn sinh thêm một chỗ lùi và lộ ra một chỗ sai nội dung:

- *Việc của sinh viên* ở `s06-01` hỏi về khóa lệch, nhưng giả thiết "không lệch" đã chuyển sang `s06-02`.
- Ô "Bảo đảm" của băm ghi "đúng khi $s_i$ vừa bộ nhớ". Đây là sai nội dung (xem ưu tiên 1).

---

## Kể lại như sinh viên

*Em là sinh viên lần đầu học phần này. Em chỉ đọc mục "Mặt trang" và hình dự kiến của mạch 6.*

### 1. Ý đồ của phần này

Phần này trả lời câu hỏi của cả bài: sắp xếp và ghép hai bảng tốn bao nhiêu lần đọc ghi đĩa (tiêu đề `s06-03`). Từ đó suy ra nên chọn thuật toán nào theo kích thước, bộ nhớ, chỉ mục và điều kiện kết nối (`s06-00`).

Vì sao cần giải quyết: em thấy được từ dải sắp trong hình `s06-03`. Cùng một việc sắp mà thời gian đi từ 41 000 ms xuống 1 288 ms. Ở ô "gấp 100", hai thuật toán kết nối chênh nhau 2,5 lần. Chọn sai thì chậm hàng chục lần. Trang không nói thẳng "đĩa là phần đắt", nhưng hình cho em thấy điều đó.

Mạch đi theo thứ tự: hai bảng công thức (`s06-01`, `s06-02`), trang so thời gian (`s06-03`), bài tập $b_b$ (`s06-04`), ba câu tự kiểm tra (`s06-05`), rồi bài tập về nhà và tài liệu.

Mạch kết thúc ở đâu thì **không rút ra được từ trang chiếu** (`s06-02`, `s06-03`). Em chỉ biết hai trường hợp: trên bảng mẫu theo khối thắng, trên bảng gấp 100 lần băm thắng. Khi nào chọn dùng chỉ mục, khi nào chọn trộn, và "bảng lớn" là lớn đến đâu thì không trang nào nói.

### 2. Từng phương pháp

| Phương pháp (trang) | Ý tưởng một câu | Làm gì, từng bước | Vì sao giải được | Khác cách trước |
|---|---|---|---|---|
| Sắp xếp–trộn (`s06-01`) | Không rút ra được từ trang chiếu. Em chỉ đoán từ "$2p+1$ lần đọc ghi" (`s06-00`) rằng mỗi khối qua đĩa $2p+1$ lần. | Không rút ra được: trang không có "tạo đoạn $M$ khối, trộn $M-1$ đường" | Rút được một phần từ dải sắp: 41 000 (qua chỉ mục), 25 752 ($M=3$), 1 848 ($M=25$). Nhiều bộ nhớ thì ít lượt hơn. | So với sắp qua chỉ mục: đọc liền thay vì rải rác. Em đoán, trang không nói. |
| Khối đệm (`s06-01`, `s06-04`) | Đọc mỗi đoạn theo lô $b_b$ khối để bớt định vị | Mỗi lượt bớt định vị, nhưng số đường $K$ giảm nên có thể thêm lượt. Rút được từ (a), (b) của `s06-04`. | Rút được: "lô 5" cho 1 288 ms trên dải sắp; lời giải (c) "mỗi $p$: $b_b$ lớn nhất" | Thêm tham số $b_b$ vào sắp–trộn |
| Chọn thay thế (`s06-01`) | Không rút ra được từ trang chiếu | Không rút ra được | Đọc được "đoạn ≥ $m$ bản ghi" và "trung bình $2M$ khối", nhưng không biết $m$ là gì. Trang trộn hai đơn vị. Không suy ra được "đoạn dài thì ít đoạn, ít lượt". | Không rút ra được |
| Phân rã theo nhóm khối (`s06-01`) | Chia $r$ thành nhóm, $s$ thành khối, mỗi cặp nằm trong đúng một ô. Em đoán từ tên hàng. | $B_j$, $C_k$ không được định nghĩa trên trang | Đúng với mọi $\theta$ | — |
| Vòng lặp lồng (`s06-02`) | Mỗi bản ghi của $r$ quét toàn bộ $s$ | Rút được từ $n_r\,b_s+b_r$ | Đúng với mọi $\theta$ | Cách làm thô |
| Theo khối (`s06-02`) | Chia $r$ thành nhóm $M-2$ khối, mỗi nhóm quét $s$ một lần. **Mới rút được** nhờ công thức $\lceil b_r/(M-2)\rceil\,b_s+b_r$. | Nạp nhóm, quét $s$, lặp lại. Vì sao là $M-2$ thì không rút ra được. | Đúng với mọi $\theta$. Trên bảng mẫu thắng "vì bảng sinh viên chỉ 100 khối" (`s06-03`). | So với vòng lặp lồng: $n_r$ đổi thành số nhóm. Nhưng nối "số nhóm" với $\ell$ của `s06-03` là em tự đoán. |
| Dùng chỉ mục (`s06-02`) | Mỗi bản ghi của $r$ tra chỉ mục trên $s$ | Đọc $r$, tra $n_r$ lần. **$c_s$ không rút ra được từ trang chiếu.** | Rẻ khi $r$ ít bản ghi: em chỉ đoán | Không quét $s$, nhưng cần chỉ mục |
| Trộn (`s06-02`) | Hai quan hệ đã sắp thì mỗi bên đọc một lần | Duyệt song song: em đoán. $G_s$ là gì thì không rút ra được. | Kết quả ra đã sắp theo $A$ | Cần so bằng và dữ liệu đã sắp |
| Phân hoạch băm, kết nối băm (`s06-01`, `s06-02`, hình `s06-03`) | Chia $r$, $s$ theo cùng $h$, rồi ghép từng cặp | Rút được nhờ "đọc ghi ba lần" (`s06-00`) và nhãn "3 lần" trong hình: đọc, ghi phân hoạch, đọc lại. Bước dựng và dò không rút ra được. | Ít lần truyền khi bảng lớn. Hình ô 3: 15 010 ms truyền so với 105 000 ms. | Chỉ dùng được cho so bằng |
| Băm lai (`s06-02`) | Không rút ra được: $b_{r_0}$ chưa định nghĩa | Không rút ra được | — | — |

**Vì sao thuật toán thắng đổi theo kích thước** (việc ở `s06-03`). **Lần này em kể được phần lớn từ hình:**

- Ở ô bảng mẫu, phần định vị của băm (1 424) nhấn chìm cả thanh băm.
- Ở ô gấp 100 lần, phần truyền của theo khối phình lên (105 000, 205 000).

Hai chỗ em vẫn không kể được:

- **Vì sao băm định vị nhiều thế.** Lý do là phân hoạch được ghi theo lô nhỏ. Không rút ra được từ trang chiếu (`s06-03`).
- **Nhãn "$\ell+1$ lần" đếm cái gì.** Em hiểu nó là "mỗi khối qua đĩa $\ell+1$ lần". Theo cách hiểu đó, ở ô bảng mẫu theo khối đọc 7 lần, băm 3 lần, mà theo khối lại thắng. Em suy được "do định vị", nhưng giá trị $\ell$ của từng ô (6, 51, 26) không có trong hình (`s06-03`).

**Việc ở `s06-01`** (giả thiết nào bị vi phạm khi khóa lệch): **lần này em làm không được.** Không hàng nào của `s06-01` có "không lệch". Em đoán nhầm sang "khóa ngẫu nhiên" của chọn thay thế (`s06-01`).

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời được không |
|---|---|
| $p=\lceil\log_{M-1}(b_r/M)\rceil$ (`s06-01`) | Một phần: mỗi lượt chia cho $M-1$. Không rút ra được rằng $b_r/M$ là số đoạn và $M-1$ là số đường. |
| $b_r(2p+1)$; $2\lceil b_r/M\rceil+b_r(2p-1)$ (`s06-01`) | Một phần. Hai công thức đứng chung một ô, cách nhau dấu ";". Không ghi cái nào là lần truyền, cái nào là lần định vị. "$2p+1$ lần đọc ghi" ở `s06-00` giúp em hiểu công thức đầu. Công thức sau không rút ra được. |
| $K=\lfloor M/b_b\rfloor-1$ (`s06-01`, `s06-04`) | Được: mỗi đoạn chiếm một lô, trừ một lô làm khối ra |
| $2\lceil b_r/M\rceil+\lceil b_r/b_b\rceil(2p-1)$ (`s06-01`) | **Được nhiều hơn lần trước**: nay đủ số hạng, khớp lời giải (a) của `s06-04`. Tuy vậy vẫn không ghi đó là số lần định vị. |
| đoạn ≥ $m$ bản ghi; trung bình $2M$ khối (`s06-01`) | Không rút ra được: $m$ chưa định nghĩa, hai vế khác đơn vị |
| $\bigcup_j\bigcup_k B_j\bowtie_\theta C_k$ (`s06-01`) | Một phần: $B_j$, $C_k$ chưa định nghĩa |
| $\bigcup_i r_i\bowtie s_i$ (`s06-01`) | Được: hai bản ghi bằng nhau thì có cùng $h$ |
| $n_r\,b_s+b_r$ (`s06-02`) | Được |
| $\lceil b_r/(M-2)\rceil\,b_s+b_r$ (`s06-02`) | **Được (mới)**: số nhóm nhân số lần quét $s$, cộng một lần đọc $r$. Lý do có $M-2$ thì không rút ra được. |
| $b_r(t_T+t_S)+n_r\,c_s$ (`s06-02`) | Một phần: $c_s$ không rút ra được, đơn vị ms khác các hàng còn lại. Con số 73,8 ms của câu 3 (`s06-05`) không tính được từ trang. |
| $\le3(b_r+b_s)+4n_h$ (`s06-02`) | Một phần: "3" kể được, "$4n_h$" thì không |
| $M$ cỡ $\sqrt{b_s b_b}$ (`s06-02`) | Không rút ra được từ trang chiếu |
| $2(b_{r_0}+b_{s_0})$ (`s06-02`) | Không rút ra được |
| Số trong hình `s06-03`: 250 + 48 = 298; 152 + 1 424 = 1 576 | Được: phần truyền cộng phần định vị (ms). Em không biết 250 ms đến từ 2 500 lần truyền: $t_T$, $t_S$ không nhắc lại trong mạch. |
| "$\ell=26$, băm nhanh hơn 2,5 lần" (`s06-03`) | Được nếu em tự lấy $10\,000/398$ (bảng sinh viên gấp 100 là 10 000 khối). Trang không viết $\ell=\lceil b_r/(M-2)\rceil$ ở đâu cả. |

**Kết luận của bước kể lại:** so với lần trước, em kể thêm được ba điều:

- theo khối làm gì;
- vì sao bảng mẫu thì theo khối thắng (nhờ hình);
- câu hỏi trung tâm là gì.

Em vẫn chưa kể được ba điều:

- quy tắc chọn đầy đủ cho cả năm thuật toán;
- vì sao băm định vị nhiều;
- ý nghĩa của khoảng nửa số ký hiệu trong hai bảng.

---

## Đối chiếu với nhận xét trước

| Trang | Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|---|
| `s06-03` | Câu hỏi trung tâm trên mặt trang | **Đã làm** | Đưa vào tiêu đề, không tốn số đếm. Nhưng tiêu đề hỏi "bao nhiêu lần", còn hình trả lời bằng ms; chỉ hai nhãn "3 lần", "$\ell+1$ lần" trả lời bằng lần. |
| `s06-03` | Bỏ câu sai "theo khối thắng khi $\ell$ nhỏ"; nêu lý do định vị | **Đã làm, tốt** | Câu mới đúng với ghi chú §6. Nhưng bỏ mất "ở mọi $M$", mà hình chỉ có $M=20$, nên sinh viên không biết kết luận còn đúng ở $M=3$ hay không. Số lần định vị 12 và 356 vẫn vắng. |
| `s06-03` | Hình ba ô cột chồng, trục tuyến tính, thanh thắng viền đậm | **Đã làm, khá tốt** | Đúng cấu trúc, số khớp ghi chú. Còn thiếu bốn thứ: tổng ms ở ô 2 và 3; $\ell$ từng ô; giá trị đầu trục; nhãn "thắng". Nhãn "$\ell+1$ lần" sai nghĩa (xem dưới). |
| `s06-03` | Dải nấc thời gian sắp | **Đã làm** | Có thêm $M=3$ (25 752), hay hơn đề xuất. Thiếu nhãn tên dải và điều kiện "$M=25$" cho "lô 5". |
| `s06-03` | Ứng dụng thực tế (NX 13.37) | Chưa làm | — |
| `s06-02` | Cột "Chọn khi" hoặc cây quyết định | Chưa làm | Vẫn không ghi lý do (P4? số đếm?) |
| `s06-02` | Theo khối viết $\lceil b_r/(M-2)\rceil$ | **Đã làm** | Chỗ hổng $\ell$ được lấp một nửa |
| `s06-02` | Đơn vị thống nhất; định nghĩa $c_s$ | Chưa làm | — |
| `s06-02` | Trộn "$G_s$ vừa bộ nhớ"; băm "không lệch" | **Đã làm** | Nhưng việc chuyển "không lệch" gây hồi quy ở *Việc* của `s06-01` |
| `s06-02` | Sửa *Việc của sinh viên* mâu thuẫn với `s06-05` câu 3 | **Đã làm, tốt** | Nay là một đối chiếu có chủ ý |
| `s06-02` | In đậm thuật toán chính, in nghiêng cách thô | Chưa làm | — |
| `s06-01` | Bỏ hai hàng trùng với `s06-02` | **Đã làm** | Hai hàng thay thế chưa mang ý tưởng ($\ell$, băm lai) |
| `s06-01` | Thêm số hạng $2\lceil b_r/M\rceil$ | **Đã làm** | — |
| `s06-01` | Ghi đơn vị ở tiêu đề cột; thêm $D=\lceil b_r/M\rceil$ | Chưa làm | — |
| `s06-01` | Chọn thay thế "≥ $M$ khối" | Chưa làm | Vẫn "$m$ bản ghi" cạnh "$2M$ khối" |
| `s06-01` | Cột "Kết quả" có ý tưởng ≤ 6 âm tiết | Chưa làm | — |
| `s06-05` | Thay câu 1 bằng câu theo khối so với băm | Chưa làm | Câu 1 vẫn ôn sắp xếp, trùng `s06-04` |
| `s06-04` | Đề có $M=25$ | Chưa làm | Đề ghi "giữ $M$"; $M=25$ chỉ xuất hiện trong lời giải (c) |
| `s06-04` | Lời giải (b) có số | Chưa làm | — |
| `s06-04` | Lời giải (c) có số | **Đã làm** | "$b_b=5$, 1 288 ms", khớp VD 13.7 |
| `s06-04` | Xử lý chuyện lời giải cùng trang với đề | Chưa làm | *Việc* vẫn hứa "trước khi xem lời giải" |
| `s06-00` | Khóa mạch "$\ell$ so với 3 lần" | Chưa làm | Ít quan trọng (xem lưu ý về "$\ell$ so với 3" ở dưới) |
| `s06-07` | Thêm "điều kiện kết nối phức hợp" | Chưa làm | Mục này nối thẳng với câu 2 ($r.A<s.B$) |

Tổng cộng: khoảng 11 trên 23 đề xuất đã làm, gồm cả ba thay đổi cách trình bày quan trọng nhất (câu hỏi trung tâm, hình, câu sai). Còn lại chủ yếu là quy tắc chọn, đơn vị và ký hiệu, và hai trang bài tập.

---

## Kiểm trình tự NT-DSFA-14

Mạch 6 không có thuật toán mới. Phần "Chọn thuật toán kết nối" của ghi chú §6 là một bài toán quyết định, nên đi vòng rút gọn: bài toán → ví dụ → ứng dụng → tính chất (vì sao) → quy tắc (đóng vai mã giả) → đánh giá → bài tập.

| Bước | Hiện trạng | Lệch | Trang |
|---|---|---|---|
| 1. Bài toán | Câu hỏi ở tiêu đề `s06-03` | **Đạt một phần.** Câu hỏi đứng sau hai bảng công thức (khung NT15). Câu hỏi đo bằng "lần", câu trả lời đo bằng ms. | `s06-01`…`s06-03` |
| 2. Ví dụ | Hình ba ô: bảng mẫu; gấp 100 lần, $M=200$ và $M=400$ | **Đạt** | `s06-03` |
| 3. Ứng dụng thực tế | Không có | **Lệch.** NX 13.37 (SQL Server chọn lúc chạy) và Tình huống 13.3 vắng, dù câu 3 của `s06-05` chính là Tình huống 13.3 | cả mạch |
| 4. Tính chất, lý giải | "theo khối thắng vì 100 khối; băm thua ở lần định vị" cùng hình cột chồng | **Đạt phần lớn.** Thiếu lý do băm định vị nhiều (lô $b_b=3$) và thiếu tách "so lần truyền" với "so thời gian" | `s06-03` |
| 5–6. Ý tưởng, quy tắc chọn | Không có | **Lệch, chỗ lớn nhất.** Không cột "Chọn khi", không cây quyết định | `s06-02`, `s06-03` |
| 7. Cài đặt | — | Hợp lý với mạch tổng kết | — |
| 8. Đánh giá | Hai bảng công thức | **Lệch.** Không ghi đơn vị. Không phân tốt nhất, xấu nhất: theo khối tốt nhất là $b_r+b_s$ khi $r$ vừa bộ nhớ; chỉ băm có "≤". Chi phí dùng chỉ mục phụ thuộc bộ đệm mà bảng không ghi. Ô "Bảo đảm" của băm ghi sai. | `s06-01`, `s06-02` |
| Thuật toán chính và phụ | Mọi hàng ngang hàng | **Lệch.** Sắp–trộn và theo khối không được đánh dấu là thuật toán chính | `s06-01`, `s06-02` |
| 10. Bài tập cuối mạch | `s06-04`, `s06-05`, `s06-06` | **Lệch.** Lời giải 13.6 hiện cùng đề. Hai trên ba câu tự kiểm tra (câu 1 và đề 13.6) ôn sắp xếp. Không câu nào kiểm "theo khối hay băm khi bảng lớn". | `s06-04`, `s06-05` |

---

## Vấn đề và đề xuất theo trang (ưu tiên giảm dần)

### `lec13-s06-03` — Vấn đề trung tâm (ưu tiên 1)

**Vấn đề:**

1. **Nhãn "$\ell+1$ lần" sai nghĩa.** Theo khối đọc $r$ một lần và quét $s$ $\ell$ lần. Tổng lần truyền là $\ell b_s+b_r$, không phải $(\ell+1)(b_r+b_s)$. Đặt cạnh nhãn "3 lần" của băm (mỗi khối của cả hai bảng), sinh viên sẽ hiểu là mỗi khối qua đĩa $\ell+1$ lần.
2. **Không có giá trị $\ell$ của từng ô (6, 51, 26)**, nên sinh viên không tự so được "$\ell$ với 3".
3. **Không có lý do băm định vị nhiều.** Ở $M=20$ và $M=200$, băm ghi phân hoạch theo lô $b_b=3$; ở $M=400$ là $b_b=15$. Lần định vị giảm từ 33 536 xuống 6 768 chính vì thế. Thiếu nhãn này, ô 2 gây khó hiểu: băm vẫn thắng dù 90 % thời gian là định vị.
4. **Câu "Bảng mẫu: theo khối thắng…" bỏ mất "ở mọi $M$"**, mà hình chỉ có $M=20$.
5. **Lưu ý về nội dung cho cả mạch.** Quy tắc "$\ell$ lớn hơn nhiều 3 thì băm thắng" (VD 13.18) chỉ đúng khi so lần truyền, hay khi bảng lớn đến mức lần truyền lấn át. Trên bảng mẫu với $M=3$, $\ell=100$ mà theo khối vẫn thắng (4 810 so với 24 650 ms). Vì vậy không nên đưa "$\ell$ so với 3" thành quy tắc trơn, kể cả trong khóa `s06-00` (đề xuất của lần trước cần điều chỉnh). Trang nên tách hai phép so: so lần truyền thì $\ell$ với 3; so thời gian thì cộng thêm lần định vị.
6. **Ô 2 và 3 không ghi tổng ms; các ô không ghi giá trị đầu trục.** Mỗi ô có trục riêng, nên dễ đọc nhầm khi so giữa các ô.

**Đề xuất:**

- **Mặt trang**, khoảng 28 số đếm (trần 30):
  - "So lần truyền: theo khối quét $s$ $\ell$ lần, băm đọc ghi 3 lần."
  - "Bảng mẫu, mọi $M$: băm định vị 356 lần, thua; gấp 100, $M=400$: $\ell=26$, băm nhanh 2,5 lần."
- **Hình `chon-ket-noi-slide.svg`**, giữ khung hiện tại và sửa nhãn (mọi nhãn ≤ 5 âm tiết):
  - **Theo khối:** đổi "$\ell+1$ lần" thành "quét s: 6 lần", "quét s: 51 lần", "quét s: 26 lần" theo từng ô.
  - **Băm:** giữ "mỗi khối: 3 lần", thêm trên phần định vị "lô 3" (ô 1, 2) và "lô 15" (ô 3), cùng số lần định vị "356", "33 536", "6 768".
  - **Theo khối, phần định vị:** ghi "12", "102", "52".
  - **Tổng ms trên đầu mỗi thanh:** 298, 1 576; 205 408, 149 164; 105 208, 42 082. Thêm nhãn "thắng" cạnh viền đậm.
  - **Trục:** mỗi ô ghi giá trị đầu trục (ví dụ "0–2 000 ms", "0–210 000 ms").
  - **Dải sắp:** nhãn đầu dải "sắp bảng đăng ký"; nhãn thanh cuối "M = 25, lô 5".
- **Quy tắc chọn đặt trong hình, ở phần trái**, nếu `s06-02` không thêm được cột. Cây quyết định có nhãn ≤ 5 âm tiết nên không tốn số đếm:
  - gốc "so bằng?": nhánh "không" dẫn tới lá "theo khối";
  - nhánh "có" dẫn tới nút "ngoài vài bản ghi?": "có" thì lá "dùng chỉ mục", kèm nhãn phụ "chọn lúc chạy" (NX 13.37, chi tiết ở ghi chú diễn giả);
  - nhánh "không" dẫn tới nút "đã sắp?": "có" thì lá "trộn";
  - nhánh "không" dẫn tới nút "bảng lớn?": "không" thì lá "theo khối", nối nét đứt tới ô 1; "có" thì lá "băm", nối nét đứt tới ô 2, 3.

  Để có chỗ, chuyển dải sắp sang cột số của `s06-01` (xem dưới).

### `lec13-s06-02` — Bảng thuật toán kết nối (ưu tiên 1)

**Vấn đề:**

1. **Không có quy tắc chọn.** Cột "Chọn khi" của Bảng 2 trong ghi chú vẫn bị bỏ, và storyboard không ghi lý do.
2. **"Bảo đảm" của băm ghi "đúng khi $s_i$ vừa bộ nhớ" là sai nội dung.** Kết nối băm vẫn đúng khi $s_i$ tràn: phân hoạch đệ quy, hay kết nối theo khối cho phân hoạch lệch (Tình huống 13.2). Điều kiện "vừa bộ nhớ" chỉ cần cho cận chi phí. Sinh viên đọc ô này sẽ nghĩ băm cho kết quả sai khi khóa lệch.
3. **$c_s$, $n_h$, $b_{r_0}$ chưa định nghĩa; hàng dùng chỉ mục tính bằng ms.** Con số 73,8 ms mà *Việc của sinh viên* nhắc tới không tính được từ trang.
4. **Không đánh dấu thuật toán chính.**

**Đề xuất** (giữ bốn cột của P4):

- **"Bảo đảm" của băm:** đổi thành "đúng". Chuyển điều kiện sang cột "Chi phí": "$\le3(b_r+b_s)+4n_h$ khi $s_i$ vừa bộ nhớ".
- **"Chi phí" của dùng chỉ mục:** viết "$b_r(t_T+t_S)+n_r\,c_s$, $c_s=(h_i+2)(t_T+t_S)$", tiêu đề cột ghi "(lần truyền; dùng chỉ mục: ms)". Chỉ thêm một biểu thức KaTeX, và sinh viên tự tính được $3\cdot24{,}6=73{,}8$ ms.
- **Thêm cột số "ms, $M=20$"**: 141 640; 298; 123 410; 9 730; 1 576 (Bảng 1 của ghi chú). Theo quy ước số đếm, ô bảng chỉ tính từ có chữ cái, nên cột này gần như không tốn số đếm. Nó nối mỗi công thức với một con số, và cho thấy theo khối thắng trên bảng mẫu.
- **"Chọn khi":** nếu P4 không cho cột thứ năm, ghi lý do vào storyboard và dùng cây quyết định ở hình `s06-03` như trên. Nếu được thêm, mỗi ô ≤ 4 từ: "$s$ vừa bộ nhớ", "$\theta$ không bằng", "ngoài vài bản ghi", "đã sắp", "hai bảng lớn". Bù số đếm bằng cách rút ô "Bảo đảm" của dùng chỉ mục ("$\theta$ chỉ mục trả lời được" chuyển về cột "Đầu vào", gộp với "chỉ mục trên $s$").
- **Đánh dấu:** in đậm **theo khối**, in nghiêng *vòng lặp lồng*.

### `lec13-s06-01` — Bảng tổng kết (ưu tiên 2)

**Vấn đề:**

1. **Hồi quy ở *Việc của sinh viên*.** Hỏi "khóa lệch" nhưng trang không còn "không lệch".
2. **Không có đơn vị.** Ô sắp–trộn chứa ba công thức cách nhau dấu ";" mà không nói cái nào đếm gì.
3. **Chọn thay thế lẫn đơn vị**: "$m$ bản ghi" cạnh "$2M$ khối", và $m$ chưa định nghĩa.
4. **$B_j$, $C_k$ chưa định nghĩa**; cột "Kết quả" chỉ có tên.

**Đề xuất:**

- ***Việc của sinh viên*:** "chỉ ra giả thiết bị vi phạm khi đầu vào đã sắp ngược, hay khi điều kiện là $r.A<s.B$". Hai trường hợp đều trả lời được trên trang này: "khóa ngẫu nhiên" của chọn thay thế, và "so bằng" của phân hoạch. Chuyển câu khóa lệch sang *Việc* của `s06-02`, nơi có "không lệch".
- **Tiêu đề cột:** "Công thức (lần truyền; lần định vị)". Ô sắp–trộn tách $p$ ra dòng riêng.
- **Chọn thay thế:** "đoạn ≥ $M$ khối; trung bình $2M$ khối".
- **Phân rã:** "$B_j$: nhóm $M-2$ khối của $r$" ghi trong cột "Kết quả" hay "Giả thiết".
- **Cột số "Bảng đăng ký học (ms)"** (gần như không tốn số đếm): sắp–trộn "25 752 ($M=3$); 1 848 ($M=25$)", khối đệm "1 288 ($b_b=5$)". Dải sắp của hình `s06-03` chuyển về đây, nhường chỗ cho cây quyết định.
- **Cột "Kết quả" kèm ý tưởng** (mỗi ô ≤ 6 âm tiết): "tạo đoạn, trộn", "đọc theo lô", "đoạn dài hơn", "chỉ ghép cùng $h$". Người viết deck đo lại số đếm (trang đang khoảng 50/60).

### `lec13-s06-05` — Câu hỏi tự kiểm tra (ưu tiên 2)

Câu 2 và câu 3 tốt. Chỗ thiếu là không câu nào kiểm bài học chính của `s06-03`, trong khi câu 1 ôn lại sắp xếp, trùng với `s06-04`.

- **Đề xuất:** bỏ câu 1. Thêm, ngay sau câu 2 hiện tại, câu ôn 3 của ghi chú: "Cùng $r$, $s$, nhưng $r.A=s.A$, $M=40$: theo khối hay băm, mấy lần truyền?". Đáp án là 28 000 so với 6 000, vì $\ell=27$ so với 3 lần.
- **Lý do:** hai câu dùng cùng hai quan hệ, chỉ đổi điều kiện và $M$, nên sinh viên thấy ngay điều kiện kết nối quyết định thuật toán. Câu 3 (chỉ mục) kiểm nhánh "ngoài vài bản ghi".
- **Số đếm:** giữ khoảng 37.

### `lec13-s06-04` — Bài tập 13.6 (ưu tiên 3)

- **Đề:** "Giữ $M=25$, tăng $b_b$: …". Lời giải (c) bỏ được "$M=25$:", nên không tốn thêm số đếm.
- **Lời giải (b) có số:** "$b_b=2$: $K=11<16$ đoạn, thêm lượt, 2 768 ms" (VD 13.7). Bù số đếm bằng cách rút (a) của đề thành "(a) một lượt trộn".
- **Lời giải (c):** viết rõ hơn là "lấy $b_b$ lớn nhất mà $p$ chưa tăng". Cách viết "mỗi $p$: $b_b$ lớn nhất" quá nén.
- **Lời giải hiện cùng đề:** xin ngoại lệ fragment cho riêng trang này. Khi hiện hết, trang vẫn đủ lời giải, nên không phạm NT15 hay NT23. Nếu không được ngoại lệ, đổi *Việc* thành "dự đoán chiều tăng giảm ở (a)–(c), rồi đối chiếu lời giải".

### `lec13-s06-00`, `s06-06`, `s06-07` (ưu tiên 4)

- **`s06-00`:** giữ "$\ell$ lần quét · đọc ghi ba lần". Không đổi thành "$\ell$ so với 3", vì quy tắc đó chỉ đúng khi so lần truyền (vấn đề 5 của `s06-03`).
- **`s06-06`:** đạt.
- **`s06-07`:** đổi dòng cuối thành "Đọc thêm: trộn lai, điều kiện phức hợp, bộ lọc bit." Bỏ "(ghi chú)" để bù số đếm (57 lên khoảng 59). Mục "điều kiện phức hợp" nối thẳng với câu $r.A<s.B$ của `s06-05`.

---

## Tóm tắt hình đề xuất

1. **`chon-ket-noi-slide.svg`** (`s06-03`, sửa đặc tả v4):
   - **Phần phải**, ba ô cột chồng truyền và định vị, mỗi ô ghi giá trị đầu trục, tổng ms trên đầu thanh, nhãn "thắng" ở thanh viền đậm:
     - bảng mẫu, $M=20$: theo khối 250 + 48 = 298 ms, "quét s: 6 lần", định vị "12"; băm 152 + 1 424 = 1 576 ms, "mỗi khối: 3 lần", "lô 3", định vị "356";
     - gấp 100, $M=200$: theo khối 205 000 + 408 = 205 408 ms, "quét s: 51 lần", định vị "102"; băm 15 020 + 134 144 = 149 164 ms, "lô 3", định vị "33 536";
     - gấp 100, $M=400$: theo khối 105 000 + 208 = 105 208 ms, "quét s: 26 lần", định vị "52"; băm 15 010 + 27 072 = 42 082 ms, "lô 15", định vị "6 768", nhãn "nhanh 2,5 lần".
   - **Phần trái:** cây quyết định bốn nút "so bằng?", "ngoài vài bản ghi?", "đã sắp?", "bảng lớn?" với năm lá "theo khối", "dùng chỉ mục" (nhãn phụ "chọn lúc chạy"), "trộn", "theo khối", "băm". Hai lá cuối nối nét đứt tới ô 1 và ô 2, 3.
   - **Dải sắp:** chuyển sang cột số của `s06-01`. Nếu giữ trong hình, thêm nhãn đầu dải "sắp bảng đăng ký" và nhãn thanh cuối "M = 25, lô 5".
2. **Không cần hình mới ở `s06-01`, `s06-02`.** Hai cột số (ms) trong bảng làm thay vai trò minh họa, gần như không tốn số đếm.

---

## Chấm điểm

Mục Kể lại làm được phần lớn ý đồ, nhưng chưa kể được quy tắc chọn, và khoảng nửa số ký hiệu ở hai bảng không rút ra được từ trang chiếu. Vì vậy không tiêu chí nào đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6,5 |

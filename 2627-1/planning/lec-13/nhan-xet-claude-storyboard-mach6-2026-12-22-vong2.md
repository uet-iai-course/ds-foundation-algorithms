# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 5,0; Mạch dẫn dắt 6,5; Trực quan hóa 4,5; Liên kết ví dụ–toán 5,0; Cân bằng trực giác–chứng minh 5,5; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Rà lần 2: storyboard Bài 13, mạch 6 "Tổng kết" (`lec13-s06-00` … `lec13-s06-07`)

Bản sửa làm được phần dễ: hai câu tự kiểm tra có đủ dữ kiện, `s06-02` có thêm vòng lặp lồng, cột "Bảo đảm" gọn hơn. Ba sửa đổi quan trọng nhất của lần trước vẫn chưa làm:
- câu hỏi trung tâm chưa có trên mặt trang;
- chưa có hình giải thích vì sao thuật toán thắng thay đổi theo kích thước;
- chưa có quy tắc chọn thuật toán.

Câu mới thêm vào `s06-03` còn tạo ra một khẳng định sai so với chính hình của trang đó (mục Vấn đề, ưu tiên 1).

---

## Kể lại như sinh viên

*Em là sinh viên lần đầu học phần này. Em chỉ đọc mục "Mặt trang" và hình dự kiến của mạch 6.*

### 1. Ý đồ của phần này

Phần này tổng kết cả bài: chọn thuật toán sắp xếp và kết nối dựa vào kích thước, bộ nhớ, chỉ mục và điều kiện kết nối (`s06-00`). Mạch đi qua bốn chặng:
1. Hai bảng tổng kết công thức và đòi hỏi (`s06-01`, `s06-02`).
2. Trang so sánh thời gian (`s06-03`): sắp 1 288 ms thay cho 41 000 ms; khi hai quan hệ gấp 100 lần thì kết nối băm nhanh hơn 2,5 lần.
3. Một bài tập về $b_b$ (`s06-04`) và ba câu tự kiểm tra (`s06-05`).
4. Bài tập về nhà, tài liệu (`s06-06`, `s06-07`).

- **Vì sao phải giải quyết vấn đề này:** không rút ra được từ trang chiếu (`s06-00`, `s06-03`). Câu "đọc ghi đĩa bao nhiêu lần" vẫn chỉ nằm ở trường *Mục đích* của `s06-03`. Không trang nào nhắc rằng đĩa là phần đắt.
- **Mạch kết thúc ở đâu:** quy tắc chọn duy nhất trên mặt trang là "theo khối thắng khi $\ell$ nhỏ" (`s06-03`). Không trang nào định nghĩa $\ell$, nên em không dùng được quy tắc này. Không rút ra được từ trang chiếu (`s06-01`, `s06-02`, `s06-03`).

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Làm gì, từng bước | Vì sao giải được | Khác cách trước |
|---|---|---|---|---|
| Sắp xếp–trộn (`s06-01`) | Không rút ra được từ trang chiếu. Có $p$ và $b_r(2p+1)$, nhưng không có "tạo đoạn rồi trộn $M-1$ đường". | Không rút ra được | "1 288 thay cho 41 000 ms" (`s06-03`). Em không biết 41 000 là cách nào, cũng không biết $M$ bằng mấy. | Không rút ra được |
| Khối đệm (`s06-01`, `s06-04`) | Đọc mỗi đoạn theo lô $b_b$ khối, để bớt lần định vị. Em rút được từ lời giải (a). | Định vị mỗi lượt giảm, nhưng số đường $K$ giảm nên có thể thêm lượt. Em rút được từ (a), (b). | Rút được: đổi bớt định vị lấy nguy cơ thêm lượt. Lời giải (c) "mỗi $p$: $b_b$ lớn nhất" là quy tắc đúng, nhưng không có số để kiểm. | Thêm tham số $b_b$ vào sắp–trộn |
| Chọn thay thế (`s06-01`) | Không rút ra được từ trang chiếu | Không rút ra được | Em tách được hai ý: "≥ m bản ghi" đúng với mọi đầu vào, "trung bình $2M$" cần khóa ngẫu nhiên. Em không suy ra được rằng đoạn dài thì ít đoạn, ít đoạn thì ít lượt. Trang trộn đơn vị "m bản ghi" với "$2M$ khối". | Không rút ra được |
| Vòng lặp lồng (`s06-02`, mới) | Mỗi bản ghi của $r$ quét toàn bộ $s$. Em đoán được từ $n_r\,b_s$. | Rút được một phần | Đúng với mọi $\theta$ | — (cách làm thô) |
| Theo khối (`s06-01`, `s06-02`) | Không rút ra được từ trang chiếu: không có $\ell$, không có "nhóm $M-2$ khối của $r$" | Không rút ra được | Đúng với mọi $\theta$, cần $M\ge3$ | So với vòng lặp lồng, $n_r$ đổi thành $\ell$. Nhưng $\ell$ là gì thì không rút ra được. |
| Dùng chỉ mục (`s06-02`) | Mỗi bản ghi của $r$ tra chỉ mục trên $s$ | Đọc $r$, tra $n_r$ lần. $c_s$ không rút ra được. | Rẻ khi $r$ ít bản ghi: em chỉ đoán từ *Việc của sinh viên* | Không quét $s$, nhưng cần chỉ mục |
| Trộn (`s06-02`) | Hai quan hệ đã sắp thì mỗi bên đọc một lần | Duyệt song song: em đoán được, trang không nói | Kết quả ra đã sắp theo $A$ | Cần so bằng và dữ liệu đã sắp |
| Phân hoạch băm, băm (`s06-01`, `s06-02`) | Chia $r$, $s$ theo cùng $h$, rồi ghép từng cặp. Em rút được nhờ "cùng $h$" và công thức hợp. | "Đọc ghi ba lần" (`s06-00`): đọc, ghi phân hoạch, đọc lại. Đây là em đoán. Bước dựng và dò không rút ra được. | Cần $s_i$ vừa bộ nhớ, không lệch | Chỉ dùng được cho so bằng |
| Băm lai (`s06-02`) | Bớt $2(b_{r_0}+b_{s_0})$. $b_{r_0}$ là gì thì không rút ra được. | Không rút ra được | — | — |

Hai việc trang giao cho em:
- **Việc ở `s06-01`** (giả thiết nào bị vi phạm khi khóa lệch, hay khi điều kiện là $r.A<s.B$): **em làm được**. Khóa lệch phạm "không lệch" của băm; $r.A<s.B$ phạm "so bằng". Đây là chỗ sửa tốt.
- **Việc ở `s06-02`** (chỉ mục trên $s$, $r$ còn vài bản ghi): em chọn "dùng chỉ mục". Sang `s06-05` câu 3 (3 sinh viên, bộ đệm rỗng), theo ghi chú §6, đáp án lại là **theo khối**: 73,8 ms so với 44 ms. Hai trang liền nhau dẫn em tới hai đáp án ngược nhau, và không trang nào cho mốc để phân xử. Không rút ra được từ trang chiếu (`s06-02`, `s06-05`).

**Vì sao thuật toán thắng đổi theo kích thước** (việc ở `s06-03`): em đọc được "theo khối thắng khi $\ell$ nhỏ". Hình lại cho thấy theo khối thắng ở cả $M=3$. Nếu em biết $\ell=\lceil b_r/(M-2)\rceil$ thì ở đó $\ell=100$. Hình và câu chữ mâu thuẫn nhau. Lý do thật là lần định vị, và lý do này không rút ra được từ trang chiếu (`s06-03`).

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời được không |
|---|---|
| $p=\lceil\log_{M-1}(b_r/M)\rceil$ (`s06-01`) | Một phần: "mỗi lượt chia cho $M-1$". Rằng $b_r/M$ là số đoạn và $M-1$ là số đường thì không rút ra được. |
| $b_r(2p+1)$ (`s06-01`) | Một phần. Trang không ghi đơn vị (lần truyền). Cách chia "tạo đoạn, $p-1$ lượt giữa, lượt cuối" không rút ra được. |
| $K=\lfloor M/b_b\rfloor-1$ (`s06-01`, `s06-04`) | Được: mỗi đoạn chiếm một lô, trừ một lô làm khối ra |
| $\lceil b_r/b_b\rceil(2p-1)$ (`s06-01`) | Một phần. Vẫn thiếu số hạng $2\lceil b_r/M\rceil$ nên em tưởng đó là toàn bộ số lần định vị. Lời giải (a) của `s06-04` ghi "$2\lceil b_r/b_b\rceil$ mỗi lượt" thì khớp. |
| $\ell\,b_s+b_r$; $2\ell$ (`s06-01`, `s06-02`) | Không rút ra được từ trang chiếu: $\ell$ không được định nghĩa |
| $n_r\,b_s+b_r$ (`s06-02`) | Được: mỗi bản ghi ngoài quét $s$ một lần, cộng một lần đọc $r$ |
| $b_r(t_T+t_S)+n_r\,c_s$ (`s06-02`) | Một phần: đọc $r$, tra $n_r$ lần. $c_s$ và đơn vị ms (khác các hàng còn lại) không rút ra được. |
| $r\bowtie s=\bigcup_i r_i\bowtie s_i$ (`s06-01`) | Được: hai bản ghi bằng nhau thì có cùng $h$ |
| $\le3(b_r+b_s)+4n_h$ (`s06-01`, `s06-02`) | Một phần: "ba lần" thì kể được, $4n_h$ thì không |
| $M$ cỡ $\sqrt{b_s b_b}$ (`s06-02`) | Không rút ra được từ trang chiếu |
| $2(b_{r_0}+b_{s_0})$ (`s06-02`) | Không rút ra được: $b_{r_0}$ chưa định nghĩa |

**Kết luận của bước kể lại:** so với lần trước, em kể thêm được vòng lặp lồng, việc của `s06-01` và quy tắc chọn $b_b$. Em vẫn không kể được lời đáp bằng số cho câu "đọc ghi bao nhiêu lần", vì sao thuật toán thắng thay đổi, và cách chọn thuật toán kết nối.

---

## Đối chiếu với nhận xét trước

| Trang | Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|---|
| `s06-03` | Câu hỏi trung tâm trên mặt trang | Chưa làm | Vẫn chỉ ở trường *Mục đích* |
| `s06-03` | Lý do "theo khối quét $\ell$ lần, băm 3 lần"; tách truyền với định vị | Làm một phần | Thêm "khi $\ell$ nhỏ" và "$\ell=26$". Nhưng "theo khối thắng khi $\ell$ nhỏ" sai với hình: ở $M=3$, $\ell=100$ mà theo khối vẫn thắng (4 810 so với 24 650 ms). Phần lần định vị (12 so với 356) vẫn vắng. |
| `s06-03` | Hình mới: cột chồng truyền và định vị, ba ô, có số | Chưa làm | Vẫn là `so-sanh-ket-noi.svg` trục logarit, không số, không có trường hợp gấp 100 lần. Câu "2,5 lần" không có hình đỡ. |
| `s06-03` | Dòng nấc sắp 41 000, 25 752, 1 848, 1 288 ms | Chưa làm | "1 288 thay cho 41 000" vẫn thiếu điều kiện |
| `s06-03` | Ứng dụng thực tế (NX 13.37, phép kết nối thích ứng) | Chưa làm | — |
| `s06-02` | Cột "Chọn khi" hoặc cây quyết định | Chưa làm | Có thể vướng khung P4, nhưng storyboard không ghi lý do từ chối |
| `s06-02` | Làm sạch cột "Bảo đảm" | **Đã làm, tốt** | Nay chỉ còn tính đúng và tính chất ("kết quả sắp theo $A$") |
| `s06-02` | Thêm vòng lặp lồng | **Đã làm** | Có điểm tựa thô để so |
| `s06-02` | Đơn vị thống nhất (ms và lần truyền) | Chưa làm | — |
| `s06-02` | Trộn: "mỗi $G_s$ vừa bộ nhớ"; băm: "không lệch" | Chưa làm | "Không lệch" có ở `s06-01`, không có ở `s06-02` |
| `s06-02` | Sửa *Việc của sinh viên* mâu thuẫn với `s06-05` câu 3 | Chưa làm, nay nặng hơn | Câu 3 giờ ghi rõ "bộ đệm rỗng", nên mâu thuẫn hiện ra trên mặt trang |
| `s06-01` | Câu hỏi trung tâm ở đầu trang; cột "Mỗi khối qua đĩa mấy lần" | Chưa làm | — |
| `s06-01` | Định nghĩa $\ell$, $n_h$, $c_s$, $b_{r_0}$; ghi đơn vị | Chưa làm | — |
| `s06-01` | Bổ sung số hạng $2\lceil b_r/M\rceil$ | Chưa làm | — |
| `s06-01` | Bỏ bốn màu | Đã làm | Mặt trang không còn ghi màu |
| `s06-01` | Tách "≥ M" (luôn đúng) khỏi "2M" (khóa ngẫu nhiên) | **Đã làm** | Lại lẫn đơn vị: "$m$ bản ghi" và "$2M$ khối" |
| `s06-01` | Đổi tên hàng "phân rã" | Làm một phần | Thêm "cùng $h$" vào giả thiết, tên hàng giữ nguyên |
| `s06-01` | Bỏ hàng trùng với `s06-02`; in đậm thuật toán chính | Chưa làm | Hai hàng theo khối và băm vẫn lặp lại |
| `s06-01` | (mới) *Việc của sinh viên* | **Tốt** | Làm được chỉ từ mặt trang |
| `s06-05` | Câu 3: thêm $h_i=4$, bộ đệm rỗng | **Đã làm** | Đủ dữ kiện để tính |
| `s06-05` | Câu 2: thêm kích thước, $M$ | **Đã làm** | — |
| `s06-05` | Thêm câu kiểm "$\ell$ so với 3" | Chưa làm | Bảng mạch đã sửa thành ba câu, nhất quán, nhưng không câu nào kiểm điều `s06-03` dạy |
| `s06-04` | Đề rõ hơn, có $M=25$ | Làm một phần | Đề rõ hơn, nhưng vẫn không có $M$ cụ thể |
| `s06-04` | Lời giải (a) theo từng lượt | **Đã làm** | "Một lượt trộn" đã nằm trong đề |
| `s06-04` | Lời giải (c) thành câu, có số | Làm một phần | "Mỗi $p$: $b_b$ lớn nhất" là quy tắc đúng và hay, nhưng thiếu số $b_b=5$, 1 288 ms |
| `s06-04` | Tách lời giải; câu (d) nối sang kết nối | Chưa làm | — |
| `s06-06` | Ghi "13.6 (trên lớp)" | **Đã làm** | — |
| `s06-07` | Thêm "điều kiện kết nối phức hợp" | Chưa làm | — |
| `s06-00` | Đổi một mục `strand-keys` thành "chọn thuật toán" | Chưa làm | — |

Tổng cộng: khoảng 8 trên 26 đề xuất đã làm trọn. Phần làm trọn chủ yếu là sửa dữ kiện và nhãn. Phần thay đổi cách trình bày (hình, quy tắc chọn, câu hỏi trung tâm) chưa làm.

---

## Kiểm trình tự NT-DSFA-14

Mạch 6 không có thuật toán mới. §6 của ghi chú tự nó là một bài toán quyết định: chọn thuật toán kết nối. Bài toán này nên đi vòng rút gọn: bài toán → ví dụ → ứng dụng → tính chất (vì sao) → quy tắc chọn (đóng vai mã giả) → đánh giá → bài tập.

| Bước | Hiện trạng | Lệch | Trang |
|---|---|---|---|
| 1. Bài toán | Chỉ có câu dẫn của `s06-00` | **Lệch.** Câu hỏi "đọc ghi đĩa bao nhiêu lần, chọn cách nào" không có trên mặt trang | `s06-00`, `s06-03` |
| Thứ tự chung | Hai bảng đánh giá đứng trước vấn đề trung tâm | **Lệch** (do khung NT15). Cách sửa rẻ nhất: đưa câu hỏi vào tiêu đề `s06-03` và giữ nguyên thứ tự trang. | `s06-01`…`s06-03` |
| 2. Ví dụ | Hình Bảng 1; một câu về VD 13.18 | **Lệch một phần.** VD 13.18 chỉ có một con số kết luận, không có trong hình | `s06-03` |
| 3. Ứng dụng thực tế | Không có | **Lệch.** NX 13.37 và Tình huống 13.3 vắng mặt | cả mạch |
| 4. Tính chất, lý giải | "theo khối thắng khi $\ell$ nhỏ" | **Lệch và sai.** Vế này mâu thuẫn với cột $M=3$ của hình. Lý do thật (lần định vị trên bảng nhỏ; $\ell$ so với 3 trên bảng lớn) vắng mặt. | `s06-03` |
| 5–6. Ý tưởng, "mã giả" của quy tắc chọn | Không có | **Lệch.** Không có cột "Chọn khi" hay cây quyết định, dù `s06-00` hứa "chọn theo…" | `s06-02` |
| 7. Cài đặt | — | Hợp lý với mạch tổng kết | — |
| 8. Đánh giá | Hai bảng công thức | **Lệch.** Không phân tốt nhất, xấu nhất, trung bình (chỉ băm có "≤"; chọn thay thế có "≥" và "trung bình" nhưng lẫn đơn vị). Không nhắc lại bất biến nào. Chi phí dùng chỉ mục phụ thuộc trạng thái bộ đệm mà bảng không ghi. | `s06-01`, `s06-02` |
| Thuật toán chính và phụ | Mọi hàng ngang hàng | **Lệch.** Sắp–trộn và theo khối (thuật toán chính) không được đánh dấu. Vòng lặp lồng (cách thô) không in nghiêng. | `s06-01`, `s06-02` |
| 10. Bài tập cuối mạch | `s06-04` có lời giải, `s06-05`, `s06-06` | **Lệch.** Lời giải hiện cùng đề. 13.6 chỉ ôn sắp xếp. Không câu nào kiểm quy tắc "$\ell$ so với 3". `s06-02` và `s06-05` câu 3 cho hai đáp án ngược nhau. | `s06-02`, `s06-04`, `s06-05` |

---

## Vấn đề và đề xuất theo trang (ưu tiên giảm dần)

### `lec13-s06-03` — Vấn đề trung tâm (ưu tiên 1)

**Vấn đề:**

1. **Câu "theo khối thắng khi $\ell$ nhỏ" sai so với hình của chính trang.** Trên hai bảng mẫu với $M=3$, $\ell=\lceil100/1\rceil=100$, mà theo khối vẫn thắng: 4 810 ms so với 24 650 ms của băm. Ghi chú §6 nói đúng lý do: "vì bảng sinh viên chỉ có 100 khối". Với $M=20$, băm đọc ít khối hơn (1 520 so với 2 500 lần truyền) nhưng định vị 356 lần so với 12 lần, nên thua (1 576 so với 298 ms). Quy tắc "$\ell$ lớn hơn nhiều 3 thì băm thắng" chỉ đúng khi quan hệ lớn, lúc lần truyền lấn át (VD 13.18).
2. Câu hỏi trung tâm không có trên trang. Trang chỉ trả lời bằng ms.
3. Hình logarit không có số, không có ô "gấp 100 lần", nên câu "2,5 lần" không có hình đỡ.
4. "Sắp: 1 288 thay cho 41 000 ms" thiếu điều kiện ($M=25$, $b_b=5$; 41 000 ms là sắp qua chỉ mục).

**Đề xuất:**

- **Tiêu đề:** "Vấn đề trung tâm: đọc ghi đĩa bao nhiêu lần?". Tiêu đề không tính vào số đếm, và câu hỏi lên được mặt trang mà không tốn chữ.
- **Mặt trang**, khoảng 26 số đếm (trần 30):
  - "Bảng mẫu, $M=20$: theo khối định vị 12 lần, băm 356 lần."
  - "Gấp 100 lần: theo khối quét $\ell$ lần, băm đọc ghi 3 lần; $\ell=26$: băm nhanh 2,5 lần."
- **Hình `chon-ket-noi-slide.svg`** thay `so-sanh-ket-noi.svg`. Hình gồm ba ô, mỗi ô có trục tuyến tính riêng, ghi rõ thang.
  - Mỗi ô có hai cột chồng: phần dưới là lần truyền (nhãn chữ "truyền"), phần trên là lần định vị (nhãn "định vị"). Tổng ms ghi trên đầu cột. Cột thắng viền đậm, nhãn "thắng".
  - Ô 1, "Bảng mẫu, $M=20$":
    - theo khối $250+48=298$, nhãn dưới cột "quét $s$: 6 lần";
    - băm $152+1\,424=1\,576$, nhãn "mỗi khối: 3 lần", phần định vị có nhãn "356 lần".
  - Ô 2, "Gấp 100, $M=200$":
    - theo khối $205\,000+408=205\,408$, nhãn "quét: 51 lần";
    - băm $15\,020+134\,144=149\,164$.
  - Ô 3, "Gấp 100, $M=400$":
    - theo khối $105\,000+208=105\,208$, nhãn "quét: 26 lần";
    - băm $15\,010+27\,072=42\,082$, nhãn "nhanh 2,5 lần".
  - Dải mảnh trên cùng, "Sắp bảng đăng ký học": ba vạch 41 000 / 1 848 / 1 288 ms, nhãn "qua chỉ mục", "$M=25$", "thêm $b_b=5$". Nhãn đều ≤ 5 âm tiết nên không tính số đếm. Câu "Sắp: …" bỏ khỏi chữ.

  Nhìn hình, sinh viên tự kể lại được: trên bảng nhỏ, phần định vị nhấn chìm băm; trên bảng lớn, phần truyền của theo khối lớn lên theo $\ell$.
- **Ứng dụng thực tế:** đưa NX 13.37 vào ghi chú diễn giả. Nếu còn chỗ, thêm nhãn trong hình: "SQL Server: chọn lúc chạy".

### `lec13-s06-02` — Bảng thuật toán kết nối (ưu tiên 1)

**Vấn đề:**

1. Không có quy tắc chọn: cột "Chọn khi" của Bảng 2 ghi chú vẫn bị bỏ.
2. *Việc của sinh viên* dẫn tới "dùng chỉ mục", trong khi `s06-05` câu 3 (bộ đệm rỗng) có đáp án "theo khối".
3. $\ell$, $c_s$ không được định nghĩa. Hàng dùng chỉ mục tính bằng ms, các hàng khác bằng lần truyền.
4. Trộn thiếu "mỗi $G_s$ vừa bộ nhớ". Băm thiếu "không lệch".

**Đề xuất** (giữ khung P4, trần 60):

- **Cột "Chi phí":** viết như Bảng 2.
  - Theo khối: $\lceil b_r/(M-2)\rceil\,b_s+b_r$. Cách viết này định nghĩa $\ell$ ngay trong ô, giải quyết chỗ hổng lớn nhất của phần Kể lại.
  - Dùng chỉ mục: "$b_r$, cộng $n_r$ lần tra, mỗi lần $h_i+2$ khối". Hàng này cùng đơn vị lần truyền với các hàng khác và không cần ký hiệu $c_s$.
- **Cột "Bảo đảm":** rút ngắn ("mọi $\theta$", "$\theta$ của chỉ mục", "kết quả sắp", "$s_i$ vừa bộ nhớ") để lấy chỗ cho cột thứ năm "Chọn khi". Mỗi ô ≤ 6 từ:
  - vòng lặp lồng: "$s$ vừa bộ nhớ";
  - theo khối: "$\theta$ không bằng; $r$ nhỏ";
  - dùng chỉ mục: "$r$ ≤ 3 bản ghi, nút trong ở đệm";
  - trộn: "đã sắp; cần kết quả sắp";
  - băm: "hai bảng lớn, chưa sắp".
- **Nếu cột thứ năm vượt 60:** giữ bốn cột P4 và đưa "Chọn khi" vào hình `s06-03` dưới dạng nhãn lá. Hoặc thay câu 1 của `s06-05` (xem dưới).
- ***Việc của sinh viên*:** đổi thành "chọn hàng cho 3 sinh viên đã ở bộ nhớ: nút trong ở đệm thì sao, bộ đệm rỗng thì sao?". Đáp án là 36,9 ms (chỉ mục thắng) và 73,8 ms (theo khối thắng 44 ms). Như vậy mâu thuẫn với `s06-05` câu 3 thành một đối chiếu có chủ ý.
- **Đánh dấu loại thuật toán:** in đậm **theo khối** (thuật toán chính), in nghiêng *vòng lặp lồng* (cách thô).

### `lec13-s06-01` — Bảng tổng kết (ưu tiên 2)

**Vấn đề:**

1. $\ell$, $n_h$ chưa định nghĩa. Không ô nào ghi đơn vị.
2. Hàng khối đệm vẫn thiếu số hạng định vị $2\lceil b_r/M\rceil$.
3. Hàng chọn thay thế lẫn đơn vị: "$m$ bản ghi" và "$2M$ khối".
4. Hai hàng theo khối và băm lặp lại `s06-02`.
5. Cột "Kết quả" chỉ có tên, không có ý tưởng.

**Đề xuất:**

- **Sửa nhỏ từng hàng:**
  - Tiêu đề cột: "Công thức (lần truyền; lần định vị)".
  - Sắp–trộn: thêm "$D=\lceil b_r/M\rceil$ đoạn".
  - Khối đệm: viết đủ "$2\lceil b_r/M\rceil+\lceil b_r/b_b\rceil(2p-1)$".
  - Chọn thay thế: "đoạn ≥ $M$ khối (mọi đầu vào); trung bình $2M$ (khóa ngẫu nhiên)".
- **Thay hai hàng trùng bằng hai mệnh đề mang ý tưởng:**
  - "phân rã theo nhóm khối | mọi $\theta$ | $r\bowtie s=\bigcup_{j,k}B_j\bowtie C_k$, $\ell=\lceil b_r/(M-2)\rceil$ nhóm" (MĐ 13.18);
  - "băm lai | dư bộ nhớ | $s_0$ không ra đĩa: bớt $2(b_{r_0}+b_{s_0})$".
- **Cột "Kết quả" có ý tưởng ≤ 6 âm tiết:** "sắp–trộn: tạo đoạn, trộn", "khối đệm: đọc theo lô", "chọn thay thế: đoạn dài hơn", "phân hoạch: chỉ ghép cùng $h$". Phần chữ thêm bù bằng hai hàng chi phí vừa bỏ. Người viết deck đo lại số đếm.

### `lec13-s06-05` — Câu hỏi tự kiểm tra (ưu tiên 2)

Câu 2 và câu 3 đã tốt. Chỗ thiếu là không câu nào kiểm bài học chính của `s06-03`.

- **Đề xuất:** thay câu 1 (sắp $M=10$, trùng phần ôn sắp xếp của `s06-04`) bằng câu ôn 3 của ghi chú: "$r.A=s.A$, $b_r=b_s=1\,000$, $M=40$: theo khối hay băm, số lần truyền?". Đáp án: 28 000 so với 6 000 lần truyền, vì $\ell=27$ so với 3 lần. Số đếm giữ khoảng 37.

### `lec13-s06-04` — Bài tập 13.6 (ưu tiên 3)

**Đề xuất:**

- **Đề:** "Giữ $M=25$, tăng $b_b$: …".
- **Lời giải có số:**
  - (b): "$b_b=2$: $K=11<16$ đoạn, thêm một lượt, 2 768 ms";
  - (c): "mỗi $p$ lấy $b_b$ lớn nhất: $b_b=5$, 1 288 ms".
- **Bù số đếm** (trang đang 39/40): rút gọn đề thành "Giữ $M=25$, tăng $b_b$: (a) một lượt trộn; (b) $K$, $p$; (c) chọn $b_b$."
- **Lời giải cùng trang:** NT15 bắt lời giải nằm trên mặt trang, mạch lại không còn trang trống. Vì vậy đổi *Việc của sinh viên* thành "dự đoán (a)–(c) trước khi đọc lời giải", hoặc xin ngoại lệ fragment cho riêng trang này. Hiện *Việc của sinh viên* hứa điều mà trang không cho làm.

### `lec13-s06-00`, `s06-06`, `s06-07` (ưu tiên 4)

- **`s06-00`:** đổi "đọc ghi ba lần" thành "$\ell$ so với 3 lần", để khóa của mạch là chính quy tắc chọn.
- **`s06-06`:** đạt.
- **`s06-07`:** viết gọn dòng cuối thành "Đọc thêm: trộn lai, điều kiện phức hợp, bộ lọc bit." Dòng này thêm mục mở rộng cho $r.A<s.B$ mà không vượt 60.

---

## Tóm tắt hình đề xuất

1. **`chon-ket-noi-slide.svg`** (`s06-03`, thay `so-sanh-ket-noi.svg`):
   - ba ô cột chồng truyền/định vị: bảng mẫu $M=20$; gấp 100 lần $M=200$; gấp 100 lần $M=400$. Số như bảng ở phần `s06-03`;
   - nhãn "quét: $\ell$ lần" dưới cột theo khối, "mỗi khối: 3 lần" dưới cột băm, viền đậm và nhãn "thắng" ở cột thắng;
   - dải nấc sắp 41 000 / 1 848 / 1 288 ms ở trên cùng.
2. *(Phương án tối thiểu, nếu phải giữ hình cũ)* **`so-sanh-ket-noi.svg`**:
   - ghi số trên đầu 15 cột, viền đậm cột thắng mỗi nhóm;
   - thêm nhãn "định vị: 12 / 356" ở nhóm $M=20$;
   - sửa câu chữ thành "bảng nhỏ: theo khối thắng ở mọi $M$".

---

## Chấm điểm

Storyboard tự miễn tiêu chí "Hiểu trực quan thuật toán" cho mạch 6. Điểm vẫn chấm theo yêu cầu. Mục Kể lại chưa làm được đầy đủ, nên không tiêu chí nào đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 4,5 |
| Liên kết ví dụ–toán | 5 |
| Cân bằng trực giác–chứng minh | 5,5 |
| Từ lý thuyết đến thuật toán | 6 |

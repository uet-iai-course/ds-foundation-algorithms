# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,0; Hiểu trực quan thuật toán 4,5; Mạch dẫn dắt 6,0; Trực quan hóa 4,5; Liên kết ví dụ–toán 4,5; Cân bằng trực giác–chứng minh 5,0; Từ lý thuyết đến thuật toán 5,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo rà storyboard Bài 13, mạch 6 "Tổng kết" (`lec13-s06-00` … `lec13-s06-07`)

## Kể lại như sinh viên

*Phần này viết như một sinh viên lần đầu học phần. Tôi chỉ dùng mục "Mặt trang" và hình dự kiến của mạch 6.*

### 1. Ý đồ của phần này

Phần này tổng kết cả bài. Nó muốn em biết chọn thuật toán sắp xếp và kết nối dựa vào kích thước, bộ nhớ, chỉ mục và điều kiện kết nối (`s06-00`). Mạch đi từ hai bảng tổng kết (`s06-01`, `s06-02`), qua so sánh thời gian trên hai bảng mẫu và trên hai quan hệ lớn gấp 100 lần (`s06-03`), rồi tới bài tập và câu hỏi (`s06-04`, `s06-05`).

- **Vì sao phải giải quyết vấn đề này:** không rút ra được từ trang chiếu (`s06-00`, `s06-03`). Câu hỏi trung tâm "đọc ghi đĩa bao nhiêu lần" chỉ có ở trường *Mục đích* của `s06-03`, không có trên mặt trang nào. Em cũng không thấy lý do "đĩa là phần đắt" được nhắc lại.
- **Mạch kết thúc ở đâu:** em đoán là "biết chọn", nhưng không trang nào cho một quy tắc chọn. Không rút ra được từ trang chiếu (`s06-02`, `s06-03`).

### 2. Từng phương pháp

| Phương pháp | Ý tưởng trong một câu | Làm gì, từng bước | Vì sao giải được vấn đề | Khác cách trước ở đâu |
|---|---|---|---|---|
| Sắp xếp–trộn (`s06-01`) | Không rút ra được từ trang chiếu. Trang có công thức số lượt $p$, nhưng không nói "tạo đoạn đã sắp rồi trộn nhiều đường". Chữ "đoạn" không được giải thích. | Không rút ra được từ trang chiếu (`s06-01`) | Chỉ có $1\,288$ ms so với $41\,000$ ms ở `s06-03`, mà không biết $41\,000$ là cách nào và $1\,288$ ứng với $M$ bao nhiêu | Không rút ra được từ trang chiếu |
| Khối đệm $b_b$ (`s06-01`, `s06-04`) | Đọc nhiều khối liền nhau một lần, để bớt lần định vị. Phần này rút được nhờ lời giải (a). | Rút được một phần: mỗi đoạn được đọc theo lô, nên số lần định vị giảm. Số đường $K$ cũng giảm, nên số lượt có thể tăng. | Có: đổi bớt lần định vị lấy khả năng thêm lượt | Rút được: thêm tham số $b_b$ vào sắp xếp–trộn. Riêng cách chọn $b_b$ không rút ra được, vì câu (c) "$b_b$ có thời gian nhỏ nhất" chưa thành câu và không có số. |
| Chọn thay thế (`s06-01`) | Không rút ra được từ trang chiếu | Không rút ra được từ trang chiếu | Trang chỉ ghi "đoạn ≥ M khối; trung bình 2M". Em không suy ra được rằng đoạn dài thì ít đoạn, ít đoạn thì ít lượt. | Không rút ra được từ trang chiếu |
| Vòng lặp lồng (chỉ có trong hình `s06-03`) | Không rút ra được từ trang chiếu. Cách này vắng ở cả hai bảng. | Không rút ra được | Không rút ra được | Không rút ra được |
| Theo khối (`s06-01`, `s06-02`) | Đúng với mọi $\theta$, cần $M\ge3$. Phần còn lại không rút ra được: $\ell$ là gì và "nhóm khối của $r$" không có trên trang. | Không rút ra được từ trang chiếu | Rút được một phần: đây là cách duy nhất ghi "đúng mọi $\theta$" | Không rút ra được |
| Dùng chỉ mục (`s06-02`) | Với mỗi bản ghi của $r$, tra chỉ mục trên $s$ ("$n_r$ lần tra"). Em kể được. | Đọc $r$, rồi mỗi bản ghi tra một lần. Một lần tra tốn bao nhiêu ($c_s$) thì không rút ra được. | Rẻ khi $r$ ít bản ghi. Em chỉ đoán được từ *Việc của sinh viên*, mặt trang không nói. | Cần chỉ mục, không cần quét cả $s$ |
| Trộn (`s06-02`) | Hai quan hệ đã sắp thì đọc mỗi bên một lần ($b_r+b_s$). Em kể được một phần. | Duyệt song song hai dãy đã sắp. Em đoán được, trang không nói. | Mỗi khối chỉ đọc một lần | Cần so bằng và dữ liệu đã sắp. Kết quả ra đã sắp. |
| Phân rã và băm (`s06-01`, `s06-02`) | Chia $r$, $s$ theo cùng hàm $h$, rồi ghép từng cặp $r_i$, $s_i$. Em kể được nhờ công thức hợp. | "Đọc ghi ba lần": em không biết ba lần ấy là đọc, ghi phân hoạch rồi đọc lại. Không rút ra được bước dựng và dò. | Cần $s_i$ vừa bộ nhớ và không lệch, nhưng vì sao lại cần thì không rút ra được | Chỉ dùng được cho so bằng |
| Băm lai (`s06-02`) | Giữ phân hoạch $s_0$ trong bộ nhớ, không ghi ra đĩa | Không rút ra được, kể cả $b_{r_0}$ là gì | Bớt $2(b_{r_0}+b_{s_0})$ lần truyền | So với băm: phân hoạch 0 không ra đĩa |

Ngoài ra còn hai việc trang giao mà em không làm được:

- **Vì sao thuật toán thắng thay đổi theo kích thước** (việc của sinh viên ở `s06-03`): không rút ra được từ trang chiếu. Trang chỉ báo kết quả "theo khối thắng" và "băm nhanh hơn 2,5 lần". Nó không có lý do (theo khối quét $s$ đúng $\ell$ lần, còn băm đọc ghi mỗi khối 3 lần) và không tách lần truyền khỏi lần định vị.
- **Chọn hàng cho truy vấn có chỉ mục trên $s$ mà $r$ chỉ còn vài bản ghi** (`s06-02`): em sẽ chọn "dùng chỉ mục". Câu tự kiểm tra 3 ở `s06-05`, nếu bộ đệm rỗng như câu tương ứng ở §6 ghi chú, lại có đáp án "theo khối" (44 ms so với 73,8 ms). Bảng không cho em đủ dữ kiện để chọn đúng.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời được không |
|---|---|
| $p=\lceil\log_{M-1}(b_r/M)\rceil$ (`s06-01`) | Được một phần. Em đoán "mỗi lượt chia số đoạn cho $M-1$". Không rút ra được rằng $b_r/M$ là số đoạn và $M-1$ là số đường trộn. |
| $b_r(2p+1)$ (`s06-01`) | Được một phần. Đây là số lần truyền, nhưng em chỉ biết nhờ màu. Không rút ra được "tạo đoạn đọc ghi một lần, mỗi lượt trộn đọc ghi một lần, lượt cuối chỉ đọc". |
| $K=\lfloor M/b_b\rfloor-1$ (`s06-01`) | Được: mỗi đoạn chiếm $b_b$ khối, trừ một lô cho khối ra |
| $\lceil b_r/b_b\rceil(2p-1)$ (`s06-01`) | Được một phần: số lô nhân số lượt. Trang thiếu số hạng $2\lceil b_r/M\rceil$ nên em tưởng đây là toàn bộ số lần định vị. |
| $\ell\,b_s+b_r$; $2\ell$ (`s06-01`, `s06-02`) | Không rút ra được từ trang chiếu. Trang không định nghĩa $\ell$ và không có $\ell=\lceil b_r/(M-2)\rceil$. |
| $r\bowtie s=\bigcup_i r_i\bowtie s_i$ (`s06-01`) | Được: ghép từng cặp phân hoạch là đủ, vì hai bản ghi bằng nhau thì có cùng $h$ |
| $\le3(b_r+b_s)+4n_h$ (`s06-01`, `s06-02`) | Được một phần, ở phần "ba lần". Số hạng $4n_h$ thì không rút ra được. |
| $b_r(t_T+t_S)+n_r\,c_s$ (`s06-02`) | Được một phần: đọc $r$ rồi tra $n_r$ lần. Biểu thức này tính bằng ms, các hàng khác tính bằng lần truyền, và trang không ghi đơn vị. |
| $M$ cỡ $\sqrt{b_s b_b}$ (`s06-02`) | Không rút ra được từ trang chiếu |
| $2(b_{r_0}+b_{s_0})$ (`s06-02`) | Được một phần: ghi và đọc lại phân hoạch 0 được miễn |

**Kết luận của bước kể lại:** em kể được *tên* và *đòi hỏi* của từng thuật toán. Em không kể được *ý tưởng*, *vì sao chọn cái này thay cái kia*, và lời đáp bằng số cho câu "đọc ghi đĩa bao nhiêu lần". Phải sửa trước nhất ba trang `s06-03`, `s06-02` và `s06-01`.

---

## Kiểm trình tự NT-DSFA-14

Mạch 6 là mạch tổng kết, không có thuật toán mới. Dù vậy, §6 của ghi chú ("Chọn thuật toán kết nối theo kích thước, bộ nhớ và chỉ mục") tự nó là một bài toán quyết định đủ vòng: bài toán, ví dụ (Bảng 1, VD 13.18), ứng dụng (NX 13.37, Tình huống 13.1–13.3), tính chất (khi nào $\ell>3$), đánh giá (Bảng 2), rồi bài tập. Đối chiếu storyboard với vòng này:

| Bước | Storyboard | Lệch | Trang |
|---|---|---|---|
| 1. Bài toán | Chỉ có câu dẫn của `s06-00`. Câu hỏi trung tâm không có trên mặt trang. | **Lệch.** Không trang nào phát biểu "chọn thuật toán nào để ít lần đọc ghi đĩa nhất, khi biết kích thước, $M$, chỉ mục và $\theta$". | `s06-00`, `s06-03` |
| Thứ tự chung | Hai bảng tổng kết (đánh giá) đứng trước vấn đề trung tâm (ví dụ) | **Lệch:** đánh giá đi trước bài toán và ví dụ. Khung NT15 xếp như vậy, nhưng có thể sửa mà vẫn giữ NT15 (xem đề xuất `s06-01`). | `s06-01`, `s06-02`, `s06-03` |
| 2. Ví dụ | Có hình Bảng 1 và một câu về VD 13.18 | Ví dụ gấp 100 lần chỉ có một câu kết luận, không có số và không có hình | `s06-03` |
| 3. Ứng dụng thực tế | Không có | **Lệch.** NX 13.37 (bộ tối ưu chọn lúc chạy; phép kết nối thích ứng của SQL Server 2017) và Tình huống 13.1–13.3 vắng mặt. Đây chính là vai trò của bước "chọn thuật toán" trong hệ thật. | cả mạch |
| 4. Tính chất, có lý giải | Không có | **Lệch.** Lý giải của VD 13.18 vắng mặt: theo khối quét $s$ đúng $\ell\approx b_r/(M-2)$ lần, còn băm đọc ghi 3 lần, nên băm thắng khi $\ell\gg3$. Trên hai bảng mẫu, theo khối thắng vì lần định vị (12 so với 356), không phải vì lần truyền. | `s06-03` |
| 5–7. Ý tưởng, mã giả, chạy tay, cài đặt | Không có | Hợp lý với mạch tổng kết. Tuy vậy không có "mã giả" cho quy tắc chọn (cây quyết định), dù `s06-00` hứa "chọn theo…". | `s06-02` |
| 8. Đánh giá | Hai bảng, mỗi thuật toán một chi phí | **Lệch:** không phân tốt nhất, xấu nhất, trung bình. Chỉ băm có "≤". Chọn thay thế trộn kết quả luôn đúng (≥ M) với kết quả trung bình (2M) trong cùng một ô. Chi phí dùng chỉ mục phụ thuộc bộ đệm (24,6 hay 12,3 ms mỗi lần tra) mà bảng không ghi. Không nhắc lại bất biến nào. | `s06-01`, `s06-02` |
| Thuật toán chính và phụ | Bảng không đánh dấu | Sắp xếp–trộn và theo khối (thuật toán chính) đứng ngang hàng các cải tiến. Vòng lặp lồng (cách làm thô) có trong hình nhưng không có trong bảng. | `s06-01`, `s06-02`, `s06-03` |
| 10. Bài tập cuối mạch | `s06-04` có lời giải, `s06-05`, `s06-06` | Lời giải `s06-04` hiện cùng lúc với đề, nên sinh viên không thể "trả lời trước khi xem". Bài 13.6 chỉ ôn sắp xếp (mạch 2–3), không chạm vào việc chọn thuật toán kết nối, mà đó là ý đồ của mạch. Bảng mạch ghi "bốn câu tự kiểm tra" nhưng `s06-05` chỉ có ba. Bài 13.6 vừa có lời giải trên trang vừa nằm trong bài tập về nhà (`s06-06`). | `s06-04`, `s06-05`, `s06-06` |

---

## Vấn đề và đề xuất theo trang (ưu tiên giảm dần)

### `lec13-s06-03` — Vấn đề trung tâm (ưu tiên 1)

**Vấn đề:**

1. Câu hỏi "đọc ghi đĩa bao nhiêu lần" không có trên trang, và trang chỉ trả lời bằng ms.
2. "Theo khối thắng" không kèm lý do. Lý do thật trên hai bảng mẫu với $M=20$ là:
   - theo khối: $2\,500$ lần truyền, $12$ lần định vị, $250+48=298$ ms;
   - băm: chỉ $1\,520$ lần truyền nhưng $356$ lần định vị, $152+1\,424=1\,576$ ms.

   Băm đọc ít khối hơn mà vẫn thua, vì lần định vị. Sinh viên đọc trang hiện tại sẽ hiểu sai rằng theo khối "đọc ít hơn".
3. "Sắp: $1\,288$ ms thay cho $41\,000$ ms" thiếu điều kiện ($M=25$, $b_b=5$; $41\,000$ là sắp qua chỉ mục) và thiếu các nấc ở giữa.
4. Hình dùng trục logarit, nên cột $298$ và $1\,576$ trông gần nhau. Không cột nào ghi số, không có dấu cột thắng.

**Đề xuất:**

- **Câu đầu trang:** "Câu hỏi: mỗi thuật toán đọc ghi đĩa bao nhiêu lần?"
- **Thay `so-sanh-ket-noi.svg` bằng hình mới `theo-khoi-va-bam-slide.svg`** (hoặc đặt cạnh, nếu trần chữ cho phép). Hình gồm ba ô, mỗi ô có trục tuyến tính riêng và ghi rõ thang. Mỗi ô có hai cột chồng: phần dưới là lần truyền (`term-a`, kèm nhãn chữ "truyền"), phần trên là lần định vị (`term-b`, nhãn "định vị"). Tổng ghi trên đầu cột.

  | Ô | Kết nối theo khối | Kết nối băm | Nhãn |
  |---|---|---|---|
  | "Hai bảng mẫu, $M=20$" | $250+48=298$ | $152+1\,424=1\,576$ | "băm: nhiều lần định vị" |
  | "Gấp 100 lần, $M=200$" | $205\,000+408=205\,408$ | $15\,020+134\,144=149\,164$ | |
  | "Gấp 100 lần, $M=400$" | $105\,000+208=105\,208$ | $15\,010+27\,072=42\,082$ | "nhanh hơn 2,5 lần" |

  Dưới mỗi cột theo khối có nhãn "quét $s$: $\ell$ lần" ($\ell=6$, $51$, $26$). Dưới mỗi cột băm có nhãn "mỗi khối: 3 lần".

  Nhìn hình, sinh viên kể lại được: theo khối trả bằng lần truyền và tăng theo $\ell$; băm trả bằng lần định vị và giảm khi $M$ (cùng $b_b$) tăng.
- **Dòng chữ** (khoảng 20 âm tiết), dạng "Kết luận:": "theo khối quét $s$ đúng $\ell$ lần; băm đọc ghi mỗi khối 3 lần; khi $\ell$ lớn hơn nhiều 3, băm thắng."
- **Phần sắp xếp:** chuyển thành một dòng nấc. Chỉ thêm một dòng ngắn thôi, vì trang đang ở 27/30.
  - Qua chỉ mục: 41 000 ms.
  - Sắp–trộn, $M=3$: 25 752 ms.
  - $M=25$: 1 848 ms.
  - Thêm $b_b=5$: 1 288 ms.

  Nếu vượt trần, dời dòng này lên `s06-01` (xem dưới).
- **Ứng dụng thực tế (một dòng):** bộ tối ưu chỉ biết $n_r$ thật lúc chạy, nên SQL Server từ bản 2017 hoãn việc chọn giữa băm và vòng lặp lồng tới khi đọc xong đầu vào thứ nhất (NX 13.37).

### `lec13-s06-02` — Bảng thuật toán kết nối (ưu tiên 1)

**Vấn đề:**

1. Trang bỏ cột "Chọn khi" của Bảng 2 ghi chú, mà đó là cột trả lời đúng lời hứa của `s06-00`.
2. Cột "Bảo đảm" lẫn ba loại thông tin: "$n_r$ lần tra" là chi phí, "đọc ghi ba lần" là chi phí, "kết quả sắp" là tính chất.
3. Đơn vị lẫn lộn: dùng chỉ mục tính bằng ms, các hàng khác bằng lần truyền.
4. Trang thiếu vòng lặp lồng. Trộn thiếu "mỗi $G_s$ vừa bộ nhớ". Băm thiếu "không lệch". Dùng chỉ mục thiếu "chỉ mục trả lời được $\theta$ (bằng; khoảng với B+-Tree)".
5. *Việc của sinh viên* dẫn tới đáp án sai so với `s06-05` câu 3 (xem phần Kể lại).

**Đề xuất:** đổi trang này thành hình cây quyết định `chon-ket-noi-slide.svg` (trang có hình, trần 30) và dời chi phí sang `s06-01`. Mọi nhãn trên cây ≤ 5 âm tiết. Gốc là "$\theta$ so bằng?".

- **Nhánh "không":**
  - "chỉ mục trả lời $\theta$, $r$ vài bản ghi?"
    - có → lá **dùng chỉ mục**;
    - không → lá **theo khối**.
- **Nhánh "có":**
  - "$r$ vài bản ghi?" → so "$n_r\cdot c_s$" với "một lượt quét $s$".

    Hai số ví dụ ghi dưới lá:
    - "3 sinh viên: 73,8 ms (bộ đệm rỗng), 36,9 ms (nút trong ở bộ đệm)";
    - "quét: 44 ms".
  - "đã sắp, hoặc cần kết quả sắp?" → lá **trộn**.
  - "$\ell$ nhỏ?" (quan hệ nhỏ vừa vài nhóm $M-2$ khối) → lá **theo khối**, kèm "mẫu, $M=20$: 298 ms".
  - còn lại → lá **băm**, kèm "gấp 100, $M=400$: 42 082 ms".
  - "dư bộ nhớ giữ $s_0$?" → lá **băm lai**.

Mỗi lá ghi một đòi hỏi không được bỏ, chữ nghiêng: "$M\ge3$", "mỗi $G_s$ vừa bộ nhớ", "$s_i$ vừa bộ nhớ, không lệch".

Cây này đóng vai "mã giả" của bài toán chọn. Sinh viên đi theo được, và nó giải luôn mâu thuẫn ở `s06-05` câu 3.

### `lec13-s06-01` — Bảng tổng kết (ưu tiên 2)

**Vấn đề:**

1. Công thức dày đặc ký hiệu mà trang không định nghĩa ($\ell$, $n_h$, $c_s$, $b_{r_0}$). Không công thức nào ghi đơn vị.
2. $\tB{\lceil b_r/b_b\rceil(2p-1)}$ chỉ là một phần của số lần định vị.
3. Tô bốn màu `\tA`…`\tD` trên một trang không có biểu diễn thứ hai là trái NT32 của chính storyboard (mục 2).
4. Hàng "phân rã" mơ hồ: nó trùng tên với phân rã theo nhóm khối của MĐ 13.18, trong khi ý ở đây là phân hoạch băm.
5. Hàng chọn thay thế gộp giả thiết "khóa ngẫu nhiên", vốn chỉ cần cho $2M$, với kết quả "$\ge M$", vốn luôn đúng trừ đoạn cuối.
6. Hai hàng "theo khối" và "băm, băm lai" trùng với `s06-02`.

**Đề xuất:** đổi thành một bảng chung cho câu hỏi trung tâm: `Thuật toán | Giả thiết không được bỏ | Mỗi khối qua đĩa mấy lần | Công thức`. Bảng có tám hàng, cách làm thô in nghiêng, thuật toán chính in đậm:

| Thuật toán | Mỗi khối qua đĩa mấy lần |
|---|---|
| **sắp–trộn** | $2p+1$ lần, $p=\lceil\log_{M-1}D\rceil$, $D=\lceil b_r/M\rceil$ đoạn |
| khối đệm | như trên; định vị chia cho $b_b$, nhưng $K$ giảm |
| chọn thay thế | đoạn ≥ $M$ (luôn đúng), trung bình $2M$ (khóa ngẫu nhiên), nên ít đoạn hơn |
| *vòng lặp lồng* | $s$: $n_r$ lần |
| **theo khối** | $s$: $\ell=\lceil b_r/(M-2)\rceil$ lần; $r$: 1 lần |
| dùng chỉ mục | $r$: 1 lần, cộng $n_r$ lần tra |
| trộn | mỗi bảng 1 lần, cộng chi phí sắp |
| băm, băm lai | 3 lần; phân hoạch 0: 1 lần |

Cột "mỗi khối qua đĩa mấy lần" trả lời thẳng câu hỏi trung tâm và gộp được cả sắp xếp lẫn kết nối. Bỏ màu, ghi "lần truyền" và "lần định vị" bằng chữ. Nếu vượt trần 60, chỉ giữ công thức số lần truyền và đưa số lần định vị vào ghi chú diễn giả. Đặt dòng câu hỏi trung tâm làm câu đầu trang: cách này giữ thứ tự NT15 mà vẫn để bài toán đứng trước bảng.

### `lec13-s06-05` — Câu hỏi tự kiểm tra (ưu tiên 2)

**Vấn đề:**

1. Câu 3 "3 sinh viên sau phép chọn: chỉ mục hay theo khối?" thiếu dữ kiện quyết định là trạng thái bộ đệm và $h_i=4$. Đáp án đổi chiều:
   - bộ đệm rỗng: 73,8 ms so với 44 ms, chọn theo khối (câu tự kiểm tra §6);
   - nút trong ở bộ đệm: 36,9 ms so với 44 ms, chọn chỉ mục (Tình huống 13.3).
2. Câu 2 thiếu kích thước và $M$, nên không "tính" được, chỉ "chọn" được.
3. Bảng mạch ghi bốn câu, trang có ba.

**Đề xuất:**

- Câu 3 thêm "B+-Tree $h_i=4$, bộ đệm rỗng".
- Câu 2 thêm "$b_r=b_s=1\,000$, $M=12$: số lần truyền?".
- Thêm câu 4 lấy từ câu ôn 3 hoặc câu tự kiểm tra 1 của §6 ("$r.A=s.A$, $M=40$: theo khối hay băm?"). Đây là câu duy nhất kiểm đúng điều `s06-03` dạy: $\ell=27$ so với 3 lần.

### `lec13-s06-04` — Bài tập 13.6 (ưu tiên 3)

**Vấn đề:**

1. Đề quá cô đọng: "(a) một lượt trộn" không nói hỏi gì.
2. Lời giải (a) "truyền không đổi" chỉ đúng cho *mỗi lượt*. Tổng số lần truyền tăng khi $p$ tăng.
3. Lời giải (c) "$b_b$ có thời gian nhỏ nhất" chưa thành câu và không có số.
4. Lời giải hiện cùng đề, trái với *Việc của sinh viên*. Mạch 3 đã tách trang lời giải khỏi câu hỏi, nên ở đây là không nhất quán.
5. Bài chỉ ôn sắp xếp, không phải bài "tổng hợp" cho ý đồ chọn thuật toán kết nối.

**Đề xuất:**

- **Đề:** "Giữ $M=25$, tăng $b_b$: (a) một lượt trộn tốn bao nhiêu lần truyền, lần định vị? (b) $K$, $p$ đổi ra sao? (c) chọn $b_b$ thế nào?"
- **Lời giải:**
  - (a) mỗi lượt vẫn $2b_r$ lần truyền; định vị $2\lceil b_r/b_b\rceil$, giảm;
  - (b) $K=\lfloor M/b_b\rfloor-1$ giảm; $p$ tăng khi $K$ nhỏ hơn số đoạn ($b_b=2$: $K=11<16$, thêm một lượt, 2 768 ms);
  - (c) tính thời gian mỗi $b_b$, lấy nhỏ nhất: $b_b=5$, 1 288 ms.
- **Tách lời giải** sang một trang dọc ngay sau, hoặc xin ngoại lệ fragment cho đúng trang này.
- **Nối sang kết nối** bằng một câu (d): "kết nối trộn hai bảng mẫu chưa sắp với $M=25$: phần sắp dùng $b_b$ nào?". Câu này nối mạch 2, 3 và 5.

### `lec13-s06-06`, `lec13-s06-07` (ưu tiên 4)

- `s06-06`: Bài 13.6 đã giải trên lớp ở `s06-04`, nên ghi "(trên lớp)" như 13.7–13.9.
- `s06-07`: dòng "Đọc thêm" nên thêm "điều kiện kết nối phức hợp". Mục này trực tiếp mở rộng câu hỏi $r.A<s.B$ của `s06-05`.

### `lec13-s06-00`

Trang ổn. Nên đổi một mục trong `p.strand-keys` thành "chọn thuật toán kết nối" để khớp với cây quyết định đề xuất cho `s06-02`.

---

## Tóm tắt hình đề xuất

1. **`theo-khoi-va-bam-slide.svg`** (`s06-03`): ba ô, mỗi ô hai cột chồng (truyền ở dưới, định vị ở trên, nhãn chữ trên mỗi phần). Số liệu như bảng ở phần `s06-03`. Dưới cột có nhãn "quét $s$: $\ell$ lần" và "mỗi khối: 3 lần". Ô thứ ba có nhãn "nhanh hơn 2,5 lần".
2. **`chon-ket-noi-slide.svg`** (`s06-02`): cây quyết định gốc "$\theta$ so bằng?", năm loại lá, mỗi lá một đòi hỏi và một số ví dụ lấy từ hai bảng mẫu hoặc VD 13.18. Nhánh "$r$ vài bản ghi?" ghi hai mốc 36,9 ms và 73,8 ms so với 44 ms.
3. *(Tùy chọn, nếu giữ hình cũ)* **`so-sanh-ket-noi.svg`**: ghi số trên đầu mỗi cột và viền đậm cột thắng trong mỗi nhóm $M$, kèm nhãn "thắng". Như vậy không còn phụ thuộc vào cách đọc trục logarit.

---

## Chấm điểm

Storyboard tự miễn tiêu chí "Hiểu trực quan thuật toán" cho mạch 6. Điểm dưới đây vẫn chấm theo yêu cầu: phần Kể lại cho thấy sinh viên không kể lại được ý tưởng và cách chạy từ mặt trang của mạch này.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6 |
| Hiểu trực quan thuật toán | 4,5 |
| Mạch dẫn dắt | 6 |
| Trực quan hóa | 4,5 |
| Liên kết ví dụ–toán | 4,5 |
| Cân bằng trực giác–chứng minh | 5 |
| Từ lý thuyết đến thuật toán | 5,5 |

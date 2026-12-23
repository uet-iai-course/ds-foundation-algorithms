# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `a46d209` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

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
# Rà soát lần 3: storyboard mạch 6 "Tổng kết", Bài 09

Mã trang viết gọn `s06-xx`, tức `lec09-s06-xx`. Báo cáo này đọc `storyboard-mach.md` và đối chiếu với `nhan-xet-truoc.md`, `storyboard-chung.md` (mục 0–5, H18, H20) và `ghi-chu.md` (Tóm tắt chương, câu hỏi ôn 2, Bổ đề 09.8, Định lý 09.27, Mệnh đề 09.33, lời giải tự kiểm tra §4, Tình huống AMS $r_0=5$, Ví dụ 09.15). Tôi đã tính lại các số trên mặt trang và chúng khớp ghi chú: 147 = 21·7; $2^{32}/147\approx29{,}2$ triệu; $10^9/2\,130\approx469\,484$; 14 000 = 2 000·7; $\varepsilon r/\kappa=0{,}001\,r$; DGIM có 60 thùng, 2 130 bit; phản ví dụ "8 cạnh 1" cho $1+4=5$ so với 2; AMS với 5 vị trí đầu cho 93 so với 59; phần tử $\mathrm a$ có điểm $3/4$ so với $0{,}768$.

---

## Kể lại như sinh viên

Phần này chỉ dựa vào mục "Mặt trang" của `s06-00` … `s06-06`, hình H18 và năm hình nhỏ H20.

### 1. Ý đồ của phần này

Một trang web cần ba con số: số IP khác nhau trong tháng, số lần một IP gửi yêu cầu, và số yêu cầu của một IP trong $10^9$ yêu cầu cuối. Đếm đúng tốn $2^{32}$ bit và $10^9$ bit. Bài học dùng các cấu trúc chỉ tốn 147 bit, 2 130 bit và 14 000 bộ đếm; đổi lại, kết quả sai trong một giới hạn đã chứng minh, có khi theo xác suất, có khi chắc chắn (`s06-01`). Phần tổng kết đi qua bốn chặng: con số trả lời, tự chọn thuật toán cho ba yêu cầu (`s06-02`), bảng "cách chạy, vì sao đúng" của năm cấu trúc (`s06-03`, `s06-04`), rồi các giả thiết không được bỏ (`s06-05`).

Chỗ hở:
- $10^9$ bit và 2 130 bit tính cho **một IP** hay cho cả trang web? Vì sao đếm đúng cần đúng $10^9$ bit (mỗi yêu cầu một bit)? **Không rút ra được từ trang chiếu (`s06-01`)**. Khung dưới của H18 chỉ ghi "10^9 yêu cầu cuối".
- Trong "thừa quá $0{,}001\,r$", $r$ là gì: **không rút ra được (`s06-01`, `s06-03`)**.
- Count-Min không có thanh, nên sinh viên không biết 14 000 bộ đếm rẻ hơn lời giải chính xác bao nhiêu. Việc của sinh viên ("so với ba hàng của bảng giá") vì vậy chỉ làm được cho hai hàng (`s06-01`).
- Trang mạch 1 ghi giá bằng MiB và MB, còn H18 ghi bằng bit. Sinh viên phải tự đổi đơn vị thì mới "so với bảng giá" được (`s06-01`).

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Từng bước, bằng lời | Vì sao giải được | Khác phương pháp trước |
|---|---|---|---|---|
| Flajolet–Martin + trung vị | giữ đuôi dài nhất, trả $2^R$ (`s06-03`) | hình nhỏ cho chuỗi `11100`, đuôi `00`, nhãn "R = 2". Sinh viên đoán được "đếm số 0 cuối, giữ số lớn nhất". Chuỗi bit đến từ việc **băm** phần tử thì **không rút ra được từ hình (`s06-03`)**; chỉ đoán được nhờ "21 hàm băm" ở `s06-01` và "$h$ cố định" ở `s06-05`. Phần "trung vị": 21 giá trị gộp thế nào (trung bình trong nhóm rồi trung vị) thì **không rút ra được (`s06-03`)** | "lặp không đổi $R$" kể được: phần tử lặp lại không làm $R$ tăng. "Đuôi $\ell$ cần $2^\ell$ phần tử" đọc như một điều chắc chắn; chữ "khoảng", chữ "khác nhau" và bước suy ra "$2^R$ gần $d$" thì **không rút ra được (`s06-03`)** | là cấu trúc đầu tiên; 147 bit thay cho $2^{32}$ bit (H18) |
| AMS | chọn một vị trí đều, đếm về sau (`s06-03`) | hình nhỏ: dải 15 ô, ô 6 viền đậm, cung tới ô 9, 13, 14, "v = 4". Kể được: chọn vị trí, đếm phần tử ở đó từ vị trí ấy trở đi. Trả $r(2v-1)$: $r$ là độ dài dòng thì **không rút ra được (`s06-03`)** | "mỗi $u$ góp $1+3+\cdots=f_u^2$" là ý hay. Nhưng $F_2$ nghĩa là "tổng bình phương tần suất" thì không có chữ nào nói, và vì sao chọn đều làm triệt tiêu $r$ cũng không. Hai ý này **không rút ra được (`s06-03`)** | đo $F_2$. Không yêu cầu nào ở `s06-01`, `s06-02` cần $F_2$, nên vì sao cần AMS thì **không rút ra được (`s06-02`)** |
| Count-Min | mỗi hàng một ô, lấy ô nhỏ nhất (`s06-03`) | hình nhỏ: ba cột chồng "f_u + nhiễu", ô 78 viền đậm. Kể được: mỗi hàng băm phần tử vào một ô, ô chứa cả đếm của phần tử khác, nên lấy ô nhỏ nhất. Bước "cộng 1 vào ô ở mỗi hàng" chỉ suy ra gián tiếp. $t$ là số hàng thì **không rút ra được (`s06-03`)** | "không thấp" kể được từ "ô là $f_u$ cộng va chạm". "Mọi hàng lớn: $\le2^{-t}$" kể được nếu biết $t$ | tần suất từng IP. Vì sao không giữ một bộ đếm cho IP cần hỏi (vì IP chỉ được hỏi sau khi dòng đã chạy) thì **không rút ra được (`s06-01`, `s06-02`)** |
| DGIM | thùng cỡ gấp đôi về quá khứ, đoán nửa thùng biên (`s06-04`) | gặp ba thùng cùng cỡ thì gộp hai thùng cũ nhất. Truy vấn trả $T+\lvert b^*\rvert/2$; hình nhỏ cho khung 8, 4, 4, 2, 1, 1, vạch cắt và nhãn "nửa thùng biên". Thùng chứa **bit 1**, và $T$ là tổng các thùng mới hơn: **không rút ra được (`s06-04`)** | "thùng mới hơn đủ mọi cỡ nhỏ hơn, nên phần đoán ≤ nửa đáp số" kể được, và đây là chỗ tốt nhất của bảng | làm việc trên cửa sổ, với dòng bit “IP này” (`s06-02`); 2 130 bit thay cho $10^9$ bit |
| Phần tử phổ biến | điểm giảm theo tuổi, xóa điểm dưới ngưỡng (`s06-04`) | mỗi lượt nhân mọi điểm với $1-c$, cộng 1 cho phần tử vừa đến, xóa điểm dưới $\theta$. Hình nhỏ: cột thấp dần, vạch ngưỡng. $c$, $\theta$ là gì, và "phổ biến" nghĩa là gì: **không rút ra được (`s06-04`)** | "tổng điểm $<1/c$, nên dưới $1/(c\theta)$ điểm" đọc được. Vì sao tổng $<1/c$ thì **không rút ra được** (chỉ có gợi ý "mỗi lượt cộng 1" ở `s06-05`). "Có thể sót" có lời đáp ở ô Bảo đảm | nó sửa giới hạn nào của DGIM (cần một DGIM cho mỗi phần tử, tức 26,6 GB; biên cửa sổ cứng): **không rút ra được (`s06-04`)**. Không yêu cầu nào ở `s06-01`, `s06-02` dùng nó |

### 3. Từng công thức chính

- $2^R$ (`s06-03`): kể được "2 mũ đuôi dài nhất". Vì sao con số này ước lượng $d$ thì chỉ kể được nửa chừng (xem trên).
- $r(2v-1)$ (`s06-03`): đọc được $v$ nhờ hình nhỏ ("v = 4"). $r$ **không rút ra được**. Không có dòng thay số kiểu $15\cdot7=105$.
- $1+3+\cdots=f_u^2$ (`s06-03`): kể được "các số lẻ cộng lại thành bình phương". Nối phép cộng này với $\mathbb E$ và $F_2$ thì **không rút ra được**.
- $2^{-t}$ và "thừa quá $0{,}001\,r$: $\le0{,}01$" (`s06-01`, `s06-03`): $t$ và $r$ **không rút ra được**. Quan hệ $2^{-7}\approx0{,}0078\le0{,}01$ và 14 000 = 2 000 ô × 7 hàng cũng **không rút ra được**.
- $T+\lvert b^*\rvert/2$ (`s06-04`): $\lvert b^*\rvert/2$ kể được nhờ nhãn "nửa thùng biên". $T$ **không rút ra được**.
- $1/(c\theta)$ (`s06-04`): kể được "tổng chia ngưỡng". Không có số của bài: bản trước có $c=10^{-6}$, $\theta=1/2$, dưới $2\cdot10^6$ điểm, bản này **đã bỏ**.
- "$3/4<0{,}768$" (`s06-04`): kể được "điểm giữ nhỏ hơn điểm thật". Điểm của phần tử nào ($\mathrm a$, dòng mười lăm phần tử) thì **không rút ra được**.
- Các ô ở `s06-05`: "kỳ vọng 93, thật 59" và "đoán 5, thật 2" kể được. "Đoán 5" từ đâu ra ($1+8/2$) thì **không rút ra được**. $Y_j$, $h_1$ đứng một mình.

**Kết luận của phần kể lại.** Vòng này tiến bộ rõ nhất ở hai bảng tổng kết. Hình nhỏ H20 cùng cột "Cách chạy" và "Vì sao đúng" giúp sinh viên kể được cơ chế của Count-Min và DGIM, và kể được gần đủ AMS. Chỗ hở còn lại có ba loại:
1. **Ký hiệu chưa nhắc**: $r$, $t$, $T$, $c$, $\theta$, $Y_j$, $h_1$.
2. **Hai bước còn thiếu của Flajolet–Martin**: băm từng phần tử, và gộp 21 giá trị.
3. **Phần tử phổ biến** không gắn với giới hạn nào của DGIM và không gắn với yêu cầu nào của trang web.

---

## Đề xuất vòng trước đã thực hiện đến đâu

| Đề xuất vòng 2 | Trạng thái | Đánh giá |
|---|---|---|
| `s06-01`: thanh H18 có tên cấu trúc | **Đã làm** | Tốt. Nhãn "FM, 21 hàm: 147 bit", "đếm đúng: 2^32 bit" tự đọc được |
| `s06-01`: sửa câu "470 nghìn" | **Đã làm** | Đúng: "hơn 469 nghìn" khớp $469\,484$ |
| `s06-01`: giả thiết lên mặt trang | **Đã làm** | Tốt ("trung vị 21 hàm băm lý tưởng"). Câu này chỉ là giả thiết của FM, nhưng đặt chung trang có Count-Min nên dễ đọc như giả thiết chung |
| `s06-01`: ghi "mỗi URL / mỗi IP" | **Chưa làm** | Vẫn không biết 2 130 bit tính cho cái gì |
| `s06-01`: đủ ba yêu cầu | **Làm một phần** | Count-Min ở dòng chữ, không có thanh, lý do hợp lý. Nhưng trường "Mục đích" vẫn ghi "hai yêu cầu", mâu thuẫn với "Quyết định" |
| `s06-02`: lời giải (c) nêu dòng bit | **Đã làm** | Tốt. Chữ "dòng bit “IP này”" vẫn còn gọn quá: chưa nói bit 1 nghĩa là gì |
| `s06-02`: liệt kê năm tên để chọn | **Làm sai dạng** | Hộp ghi "chọn trong năm thuật toán:" nhưng không kể ra năm tên. Dấu hai chấm treo, và sinh viên quên tên thì không chọn được |
| `s06-02`: (b) "IP bất kỳ, hỏi sau" | **Làm một phần** | Đã bỏ "cho trước", nhưng chưa thêm "hỏi sau". Lý do cần Count-Min vì thế vẫn không có trên trang |
| `s06-02`: cột "Đếm gì" bằng lời | **Chưa làm** | Vẫn chỉ "$F_0$", "$f_u$" kèm phạm vi |
| `s06-03`, `s06-04`: cột "Giữ gì; trả gì" | **Đã làm, vượt đề xuất** | Thêm cột "Vì sao đúng" và hình nhỏ H20 (phương án tùy chọn của vòng 2). Đây là thay đổi giá trị nhất của vòng này |
| `s06-03`, `s06-04`: ghi vai (chính, cải tiến, phụ) | **Chưa làm, không nêu lý do** | Lệch NT-DSFA-14 lần thứ ba |
| `s06-03`, `s06-04`: bộ nhớ và thời gian | **Bỏ cột bộ nhớ, thời gian vẫn không có** | Bộ nhớ của FM và DGIM có trên H18, Count-Min ở dòng chữ `s06-01`. Bộ nhớ AMS ($s$ cặp) và phần tử phổ biến (số của bài $2\cdot10^6$) **mất khỏi deck**. Thời gian mỗi phần tử không có ở đâu |
| `s06-03`: bảo đảm FM bằng số, Count-Min không dùng $\varepsilon r/\kappa$ | **Đã làm** | Tốt ($0{,}0029$; $0{,}001\,r$). $r$ vẫn chưa nhắc |
| `s06-04`: trả lời "vì sao có thể sót" | **Đã làm** | Tốt, nằm ở ô Bảo đảm |
| `s06-05`: cột "Bảo đảm" | **Không làm** (lý do: trần 60) | Lý do chấp nhận được. Nhưng ô "Bỏ đi thì" của FM ("$R$ theo độ dài dòng") và của phần tử phổ biến ("tổng không bị chặn") vẫn không nói bảo đảm nào hỏng |
| `s06-05`: ô có đủ ngữ cảnh | **Đã làm phần lớn** | "kỳ vọng 93, thật 59" và "thùng 8 cạnh 1" tốt. $t$ được thay bằng $h_1$, vẫn là ký hiệu |
| `s06-05`: mục tiêu 1–6 | **Đã làm** | — |
| `s06-06`: ghi thẳng danh sách bài | **Đã làm** | Danh sách đúng (đã kiểm phép trừ). Câu chữ mới lại gây hiểu nhầm, xem `s06-06` |

---

## Kiểm trình tự NT-DSFA-14

Mạch 6 không có thuật toán mới. Các điểm kiểm dưới đây là những bước áp được cho mạch tổng kết.

| Điểm kiểm | Kết quả | Trang |
|---|---|---|
| Không đoạn mã trên mặt trang | đạt | cả mạch |
| Ứng dụng chỉ nêu ở mạch 1 | đạt: không nhắc Redis, BigQuery, Flink | — |
| Không khái niệm mới | đạt | — |
| Fragment chỉ ở trang được phép (NT-DSFA-16 c) | đạt | `s06-02`, `s06-05` |
| Bài tập cuối mạch có lời giải trên mặt trang | đạt về hình thức | `s06-02` |
| Vị trí bài tập cuối mạch | **lệch có chủ ý**: bài tập đứng trước bảng để sinh viên tự nhớ lại. Vòng này lệch thêm một cấp: `s06-01` đứng trước và đã nêu tên cả ba đáp án (FM, DGIM, Count-Min), nên câu "điền trước khi bấm" ở `s06-02` hết tác dụng | `s06-01`, `s06-02` |
| Tổng kết theo vai chính, cải tiến, phụ | **lệch**: không ghi vai. Bảng không cho thấy trung vị sửa giới hạn nào của FM, hay phần tử phổ biến sửa giới hạn nào của DGIM | `s06-03`, `s06-04` |
| Phạm vi "toàn dòng" và "cửa sổ" hiện trên mặt trang | **lệch**: hai bảng chia theo phạm vi, nhưng tiêu đề "Bảng tổng kết" và "(tiếp)" không nói ra, nên sinh viên không thấy vì sao lại chia | `s06-03`, `s06-04` |
| Bước "đánh giá": thời gian và bộ nhớ | **lệch**: thời gian mỗi phần tử không có trên trang nào; bộ nhớ AMS và phần tử phổ biến bị mất | `s06-01`, `s06-03`, `s06-04` |
| Nhắc ký hiệu (NT9, quá năm trang) | **lệch**: $r$, $t$, $T$, $c$, $\theta$, $Y_j$, $h_1$, $F_0$, $f_u$, $y_k$ | `s06-01` … `s06-05` |
| Nhất quán siêu dữ liệu | **lệch nhỏ**: "Mục đích" của `s06-01` ghi "hai yêu cầu", "Quyết định" ghi "đủ ba" | `s06-01` |

---

## Vấn đề và đề xuất theo trang

Mọi đề xuất dưới đây chỉ sửa trong trang có sẵn hoặc đổi thứ tự hai trang. Mạch 6 giữ 7 trang, phần giảng giữ 72 trên trần 72.

### Thứ tự: đổi chỗ `s06-01` và `s06-02`

Hiện `s06-01` nêu "Count-Min", "FM", "DGIM" cho từng yêu cầu trước khi `s06-02` hỏi chính điều đó. Đề xuất cho câu hỏi tổng hợp đứng ngay sau trang tiêu đề mạch, rồi tới H18:
- Sinh viên chọn thuật toán khi chưa thấy đáp án.
- Trang con số trở thành "giá của lựa chọn vừa làm". Như vậy "vấn đề trung tâm" vẫn được trả lời trước các bảng, chỉ sau câu hỏi một trang.
- Nếu khung NT15 buộc trang "vấn đề trung tâm" phải đứng đầu, thì giữ thứ tự, nhưng bỏ tên thuật toán khỏi dòng chữ `s06-01` và thay "Việc của sinh viên" của `s06-02` bằng "đọc lý do ở cột Đếm gì" (khi đó bỏ yêu cầu "điền trước").

### `s06-01`: vấn đề trung tâm và H18

Vấn đề:
1. Không có chữ "một IP", và không có lý do cho $10^9$ bit.
2. Có ký hiệu $r$ mà không nhắc.
3. Giả thiết đọc như giả thiết chung.
4. Đơn vị khác với trang mạch 1.
5. "Mục đích" mâu thuẫn với "Quyết định".

Đề xuất. Trang có hình nên trần 30. Các thay đổi dưới đây đổi chữ, không thêm chữ:
- "IP bất kỳ, hỏi sau: Count-Min 14 000 bộ đếm, thừa quá 0,1% số yêu cầu với xác suất ≤ 0,01." Câu này bỏ $r$; chữ "hỏi sau" nói luôn vì sao cần Count-Min.
- "**Giả thiết:** FM lấy trung vị 21 hàm băm lý tưởng." Thêm "FM" để giả thiết gắn đúng cấu trúc.
- H18, khung dưới: đổi tên khung thành "một IP, 10^9 cuối" (≤ 5 âm tiết).
- Thêm vào mỗi khung một nhãn đơn vị cạnh thanh "đếm đúng": "= 512 MiB" và "= 125 MB". Mỗi khung thành 6 nhãn, vẫn ≤ 7; đặt mỗi nhãn ở một $x$ khác để tránh `SVGLABEL5`. Với hai nhãn này, việc "so với bảng giá" làm được ngay trên hình.
- Sửa "Mục đích" thành "ba yêu cầu".

### `s06-02`: câu hỏi tổng hợp

Vấn đề:
1. Dấu hai chấm treo: hộp không kể ra năm tên.
2. Cột "Đếm gì" chỉ có ký hiệu.
3. Ô (c) quá gọn.
4. Lý do (b) cần Count-Min không có.

Đề xuất. Trần 40:
- Hộp câu hỏi: "**Câu hỏi:** chọn trong Flajolet–Martin, AMS, Count-Min, DGIM, phần tử phổ biến." Câu này thêm 5–6 từ đếm.
- Cột "Đếm gì", vẫn hiện từng hàng:
  - (a) "số khác nhau ($F_0$), toàn dòng";
  - (b) "tần suất ($f_u$), IP hỏi sau";
  - (c) "bit 1 khi yêu cầu từ IP này ($y_k$), cửa sổ".
- Nếu còn chỗ dưới trần 40, thêm hàng (d) "IP nào gửi nhiều gần đây | điểm suy giảm | phần tử phổ biến". Khi đó AMS là phương án nhiễu duy nhất, và phần tử phổ biến có một yêu cầu để trả lời. Bản thân kịch bản của trang web gợi ra câu (d) này, ghi chú câu hỏi ôn 2 không có, nên cần ghi vào mục 12.
- Thứ tự cắt khi vượt trần: bỏ ký hiệu trong ngoặc trước, rồi bỏ hàng (d).

### `s06-03`: bảng toàn dòng

Vấn đề:
1. Hình nhỏ FM không cho thấy chuỗi bit là giá trị băm.
2. Phần "trung vị" không có cách chạy.
3. "Đuôi $\ell$ cần $2^\ell$ phần tử" đọc như một điều chắc chắn.
4. $r$, $t$ không nhắc.
5. Không có vai, không có phạm vi.
6. Hình nhỏ AMS có 15 ô trong một hình cao hai dòng chữ: chữ khó đạt 16 px.

Đề xuất:
- **Tiêu đề** "Tổng kết: đếm trên toàn dòng". Tiêu đề vẫn khớp "Tổng kết…" của `CAP60_TITLE`, cần kiểm lại regex. Nếu không khớp, đặt dòng nhãn "Toàn dòng:" trên bảng.
- **Hàng FM**:
  - Thuật toán: "Flajolet–Martin ($F_0$, chính); trung vị (cải tiến)".
  - Cách chạy: "băm mỗi phần tử, giữ đuôi 0 dài nhất $R$; 21 hàm: trung bình nhóm, rồi trung vị".
  - Vì sao đúng: "lặp không đổi $R$; khoảng $2^\ell$ phần tử khác nhau mới có đuôi $\ell$, nên $2^R$ gần $d$".
  - Hình `tk-fm.svg`: thêm nhãn "h(c)" bên trái chuỗi `11100` (2 nhãn: "h(c)", "R = 2").
- **Hàng AMS**:
  - Thuật toán: "AMS ($F_2$, phụ)".
  - Cách chạy: "vị trí đều, đếm về sau; trả độ dài dòng × $(2v-1)$".
  - Hình `tk-ams.svg`: bỏ chữ trong 15 ô, chỉ giữ ô 6, 9, 13, 14 tô `term-b` để chữ đạt 16 px; hai nhãn "v = 4" và "15·7 = 105".
- **Hàng Count-Min**:
  - Thuật toán: "Count-Min ($f_u$, phụ)".
  - Cách chạy: "mỗi hàng cộng 1 vào một ô; trả ô nhỏ nhất".
  - Vì sao đúng: "ô là $f_u$ cộng va chạm; 7 hàng cùng lớn: $\le2^{-7}$". Dùng số của bài thay cho $t$.
  - Bảo đảm: "không thấp; thừa quá 0,1% độ dài dòng: $\le0{,}01$".
- **Thời gian**: ghép một cụm vào ô Bảo đảm, như "21 phép băm mỗi phần tử" và "7 phép băm và cộng". Nếu vượt trần 60, cắt theo thứ tự: (1) cụm thời gian của AMS; (2) chữ "khoảng … nên $2^R$ gần $d$" rút thành "nên $2^R\approx d$"; (3) nhãn vai thu thành một chữ ("chính", "phụ"). Phần thời gian nào bị cắt thì ghi vào mục 12 là lệch bước đánh giá.

### `s06-04`: bảng cửa sổ

Vấn đề:
1. Bảng không nói thùng chứa bit 1.
2. $T$ không nhắc.
3. Phần tử phổ biến không có vai, không có số của bài, không có giới hạn của DGIM mà nó sửa.
4. $c$, $\theta$ không nhắc.
5. Số $2\cdot10^6$ bị mất so với bản trước.

Đề xuất:
- **Tiêu đề** "Tổng kết: đếm trong cửa sổ" (cùng điều kiện về `CAP60_TITLE` như trên).
- **Hàng DGIM (chính)**:
  - Cách chạy: "bit 1 gom vào thùng cỡ 1, 2, 4, …; ba thùng một cỡ thì gộp hai thùng cũ nhất; trả tổng thùng mới hơn + nửa thùng biên".
  - Hình `tk-dgim.svg`: dùng số của H14, hai nhãn "T = 4" và "+ 4/2".
- **Hàng phần tử phổ biến**:
  - Thuật toán: "phần tử phổ biến (cải tiến: mọi phần tử chung một bảng, không biên cứng)".
  - Cách chạy: "mỗi lượt nhân mọi điểm với $1-c$, cộng 1 cho phần tử vừa đến, xóa điểm dưới ngưỡng $\theta$".
  - Vì sao đúng: "mỗi lượt thêm 1 rồi giảm: tổng $<1/c$, nên dưới $1/(c\theta)$ điểm".
  - Bảo đảm: "không thừa; $c=10^{-6}$, $\theta=1/2$: dưới $2\cdot10^6$ điểm, thay vì 26,6 GB của DGIM; xóa rồi tạo lại thì sót: $\mathrm a$ giữ $3/4$, thật $0{,}768$". Ô này trả lời luôn câu "khác DGIM ở đâu".
  - Hình `tk-pho-bien.svg`: hai nhãn "× (1 − c)" và "xóa".
- Thứ tự cắt khi vượt trần 60: (1) "thay vì 26,6 GB của DGIM"; (2) "cỡ 1, 2, 4, …"; (3) tên phần tử $\mathrm a$.

### `s06-05`: giả thiết không được bỏ

Vấn đề:
1. Hai ô "Bỏ đi thì" không nói bảo đảm nào hỏng.
2. $Y_j$, $h_1$ đứng một mình.
3. "Đoán 5" không có phép tính.

Đề xuất, không thêm cột:
- FM: "phần tử lặp được băm lại: $R$ theo độ dài dòng, không theo $d$".
- trung vị: "các ước lượng độc lập | ước lượng giống nhau: thêm hàm, sai không giảm".
- Count-Min: "hai hàng chung một hàm băm: thêm hàng vô ích".
- DGIM: "thùng 8 cạnh thùng 1: đoán $1+8/2=5$, thật 2".
- phổ biến: "tổng không bị chặn: số điểm giữ không bị chặn".

Đo lại với trần 60. Các sửa này chủ yếu thay ký hiệu bằng chữ, mỗi ô thêm 1–4 từ.

### `s06-00` và `s06-06`

- `s06-00` đạt.
- `s06-06`: "câu hỏi ôn cuối chương 1" đọc thành "cuối Chương 1". Sửa thành "câu 1 của câu hỏi ôn cuối chương". Danh sách bài về nhà đúng.

### Ưu tiên sửa

1. Đổi thứ tự `s06-01` và `s06-02`; kể năm tên trong hộp câu hỏi.
2. Ở `s06-03`, `s06-04`: thay ký hiệu ($r$, $t$, $T$, $c$, $\theta$) bằng chữ hoặc số của bài; thêm bước "băm" và "trung bình nhóm" cho FM; thêm vai và phạm vi trên tiêu đề; trả lại số $2\cdot10^6$.
3. Ở `s06-01`: "một IP", "hỏi sau", nhãn đơn vị MiB và MB trên H18.
4. Ở `s06-05`: bỏ $Y_j$, $h_1$; thêm phép tính $1+8/2$.
5. Thời gian mỗi phần tử: thêm nếu còn chỗ; nếu không thì ghi lệch vào mục 12.

---

## Chấm điểm

Phần Kể lại đã làm được phần lớn ý 1, và kể được cơ chế của Count-Min, DGIM, AMS. Vẫn còn các chỗ "không rút ra được": $r$, $t$, $T$, $c$, $\theta$; bước băm và bước gộp của FM; vai của phần tử phổ biến; đơn vị "một IP". Vì vậy chưa tiêu chí nào trong ba tiêu chí có điều kiện đạt từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |

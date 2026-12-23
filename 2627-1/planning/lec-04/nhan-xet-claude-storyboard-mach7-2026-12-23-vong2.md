# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Tổng kết", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `2929819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach7-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 5,0; Mạch dẫn dắt 6,0; Trực quan hóa 6,0; Liên kết ví dụ–toán 4,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Tổng kết", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 7 "Tổng kết", Bài 04 (bản sau chỉnh sửa)

**Tóm tắt.** Bản sửa giải quyết tốt phần kỹ thuật của hai bảng: `s07-02` giờ tính chi phí theo cùng đơn vị "mỗi vòng", có thêm bộ nhớ, và nói rõ HITS không có cận sai số. Mạch cũng đã có hình, câu hỏi trung tâm được ghi lại, hai câu tự kiểm tra buộc sinh viên vận dụng. Còn bốn chỗ cần sửa:

1. **Lỗi nặng nhất của vòng trước vẫn còn.** Hình `s07-03` viền đậm và gắn nhãn "chọn" đúng ba đáp án mà `s07-04` hỏi ngay sau đó. Vì vậy fragment ở `s07-04` không còn tác dụng.
2. **Mạch 7 không còn con số ví dụ nào.** Dải số của Y bị chuyển xuống ghi chú diễn giả, cột "Trên ví dụ" không được thêm. Sinh viên không thấy vì sao cải tiến tốt hơn thuật toán chính.
3. **Ô trên bản đồ chỉ có tên phương pháp, không có nhãn ý tưởng.** Bốn trên năm phương pháp vẫn không kể lại được.
4. **Lỗi mới ở hàng "khối lượng rác" (`s07-01`).** Cột giả thiết ghi "$T$ cách ly", nhưng đẳng thức $\sum_ir^*_is_i=0$ không cần giả thiết này.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" của `lec04-s07-00` đến `lec04-s07-06` và mô tả hình `ban-do-chuong-tra-loi-slide.svg`.)*

### 1.1 Ý đồ của phần này

Phần này trả lời câu hỏi: ngoài PageRank chung, liên kết giữa các trang còn cho những điểm nào (`s07-03`)? Bản đồ có ba cột: điểm theo chủ đề, điểm chống liên kết rác, và điểm theo hai vai trò. Mỗi cột có một phương pháp được chọn, và phương pháp đó chỉ đúng khi giả thiết ghi ở đáy cột còn giữ (`s07-00`, `s07-03`). Phần này đi từ bảng kết quả, sang bảng thuật toán, tới bản đồ trả lời, rồi bài chọn phương pháp và câu tự kiểm tra.

- **Vì sao một điểm PageRank chung là chưa đủ:** không rút ra được từ trang chiếu (`s07-03`). Ba đầu cột "Theo chủ đề", "Liên kết rác", "Hai vai trò" chỉ là tên. Không trang nào nói PageRank chung không phân biệt được sở thích, bị cụm trang thổi phồng, hay không tách được vai trò dẫn đường khỏi vai trò nội dung.

### 1.2 Từng phương pháp

| Phương pháp | Ý tưởng (một câu) | Các bước bằng lời | Vì sao giải được | Khác phương pháp trước |
|---|---|---|---|---|
| PageRank theo chủ đề | Không rút ra được (`s07-01`, `s07-02`). Chỉ biết đầu vào có thêm $v$ là "phân phối". Không có chữ "dịch chuyển về tập chủ đề". | Không rút ra được (`s07-02`). | Không rút ra được. | Không rút ra được. Không trang nào so với PageRank chung, chẳng hạn $5n+\ell$ so với $4n+\ell$. |
| Ghép véc-tơ | Tính sẵn $k$ véc-tơ rồi trộn theo trọng số. Rút ra được từ công thức tuyến tính ở `s07-01` và đầu vào "$k$ véc-tơ tính trước, $w$, $C$" ở `s07-02`. | Đoán được: với mỗi trang ứng viên, nhân trọng số rồi cộng. Nhưng $c$ và $k$ không được giải thích (`s07-02`). | "Trộn sở thích thì trộn điểm" (`s07-01`). Rút ra được. | Không rút ra được (`s07-03`). Hình chỉ ghi "1,28·10¹¹ byte" và "31 000 mỗi truy vấn", không có con số để so: $8\cdot10^{18}$ byte nếu lưu cho từng người, hay $1{,}3\cdot10^{12}$ phép toán nếu tính lại cho mỗi truy vấn. |
| TrustRank | Rút ra được một phần: mũi tên "dùng lại" trên bản đồ cho biết TrustRank dùng lại PageRank theo chủ đề. Nhưng $T$ không được gọi là "tập tin cậy" ở trang nào (`s07-01`–`s07-03`). | Không rút ra được. | Một phần: "điểm 0 ngoài tầm $T$" (`s07-01`). Câu "$y_\rho$ không tăng theo $m$" (`s07-02`) thì không hiểu được, vì $y_\rho$ và $m$ không được định nghĩa. | Không rút ra được. |
| Khối lượng rác | So TrustRank với PageRank của chính trang. Chỉ suy được từ $s_i=1-\rho_i/r^*_i$ nếu sinh viên tự đoán $\rho$ là TrustRank. | Không rút ra được. Không nói thuật toán gọi PageRank, gọi TrustRank, rồi chia. | Không rút ra được (`s07-03`). Các số Y $0{,}146$ ≈ A $0{,}145$ (TrustRank) và Y $0{,}53$ / A $-0{,}40$ (khối lượng rác) đã bị chuyển xuống ghi chú diễn giả. | Không rút ra được. Hình còn làm nhạt ô TrustRank, khiến sinh viên tưởng TrustRank bị bỏ, trong khi khối lượng rác *gọi* TrustRank. |
| HITS | Chỉ biết "hai vai trò" (`s07-03`) và "xếp theo $h$" (`s07-04`). Không rút ra được "$h$, $a$ tính từ nhau". | Không rút ra được (`s07-01`, `s07-02`). | Không rút ra được. | Rút ra được một điểm: "không có cận sai số từ $\Delta$" (`s07-02`), đặt cạnh "sai số $\le2\beta^t$" của PageRank theo chủ đề. |

### 1.3 Các công thức chính

- **$\lVert r^{t+1}-r^*_v\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ (`s07-01`):** đọc được là sai số sau vòng $t$ bị chặn bởi một hệ số nhân với $\Delta_t$. Không rút ra được $\Delta_t$ đo gì (độ thay đổi giữa hai vòng) và hệ số lớn cỡ nào (bằng 4 khi $\beta=4/5$).
- **$r^*_{\sum_qw_qv_q}=\sum_qw_qr^*_{v_q}$ (`s07-01`):** kể lại được: trộn sở thích thì trộn điểm. Không rút ra được $w$ lấy từ đâu (trọng số chủ đề của truy vấn).
- **$y=\frac{x}{1-\beta^2}+\frac{\beta}{1+\beta}\frac mn+\frac1{n(1+\beta)}$ (`s07-01`):** không rút ra được từ trang chiếu. $y$, $x$, $m$ không được định nghĩa. Nhờ tên hàng "hệ số khuếch đại", sinh viên đoán được $1/(1-\beta^2)$ quan trọng, nhưng không biết nó nhân với gì và lớn cỡ nào.
- **$y_\rho=x_\rho/(1-\beta^2)$ (`s07-01`):** thấy công thức không còn $m$, khớp với "không tăng theo $m$" ở `s07-02`. Ý "thêm trang hỗ trợ không đem lại tin cậy" thì không rút ra được.
- **$\sum_ir^*_is_i=0$, $s_i=1-\rho_i/r^*_i$ (`s07-01`, `s07-02`):** không rút ra được hệ quả "luôn có trang với $s\le0$". Sinh viên còn hiểu sai rằng đẳng thức này cần "$T$ cách ly" (xem mục 3, lỗi 4).
- **$h^*=N(\psi_1)$, $a^*=N(L^{\mathsf T}\psi_1)$ (`s07-01`):** không rút ra được từ trang chiếu. $N$, $\psi_1$ (véc-tơ riêng của ma trận nào?) và $L$ không được giải thích.
- **Chi phí ở `s07-02`:** giờ so được, vì cùng đơn vị "mỗi vòng" và có dòng "Tối đa $K$ vòng". Đây là tiến bộ so với vòng trước. Nhưng $c$, $k$ vẫn không được giải thích.
- **Nhãn "2,50·10¹² phép toán" trên hình `s07-03`:** không rút ra được, vì $n=10^9$, $\ell=10^{10}$, $K=86$ không có trên trang nào. Ba cột của hình mang ba đơn vị khác nhau: byte cộng phép toán mỗi truy vấn; tổng phép toán; công thức mỗi vòng.

**Kết luận.** So với vòng trước, ý đồ kể lại được tốt hơn, vì câu hỏi trung tâm đã có trên trang và bản đồ cho thấy ba cột. Phần "vì sao cần" và "vì sao chọn cải tiến" vẫn trống. Ý tưởng của bốn trên năm phương pháp vẫn không kể lại được. Cả hai chỗ đều lấp được bằng nhãn ≤ 5 âm tiết trên hình (số đếm 0), không tốn mật độ (mục 4).

---

## 2. Đối chiếu với nhận xét trước

| Đề xuất vòng trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Sửa `p.strand-keys` | `s07-00` | Đã làm | Đạt. Danh mục khớp thứ tự trang hiện tại. |
| Thêm cột "Trên ví dụ" | `s07-01` | **Chưa làm** | Trang ở 59/60 nên không thêm được cột. Nhưng các số cũng không được đặt ở chỗ khác. |
| Gộp Mệnh đề 04.14 vào hàng TrustRank | `s07-01` | Đã làm | Đạt ("điểm 0 ngoài tầm $T$"). |
| Hàng khối lượng rác ghi một kết quả | `s07-01` | Làm một phần | Đã ghi $\sum_ir^*_is_i=0$, nhưng thiếu hệ quả "luôn có trang $s\le0$". Cột giả thiết lại ghép sai "cùng $\beta$; $T$ cách ly" (lỗi mới, mục 3). |
| Thống nhất tên giả thiết cách ly | `s07-01`, `s07-03` | Đã làm | Đạt: "$T$ cách ly (không trỏ vào cụm)" và "$T$ không trỏ vào cụm". |
| Chi phí "mỗi vòng" và chú thích $K$ | `s07-02` | Đã làm, thiếu một vế | Đơn vị đã thống nhất. Chú thích thiếu "dừng sớm khi $\Delta\le\tau$", nên không có trường hợp tốt nhất. |
| Thêm bộ nhớ | `s07-02` | Đã làm | Đạt, số khớp ghi chú: $16n$, $8kn$, $24n$. |
| HITS "không có cận sai số từ $\Delta$" | `s07-02` | Đã làm | Đạt. Đây là chỗ đánh giá tốt nhất của mạch. |
| Sửa đầu vào và bảo đảm của TRẢ-LỜI-TRUY-VẤN | `s07-02` | Đã làm | Đạt. |
| **Gộp `s07-03` với `s07-04`: câu hỏi trước, đáp án hiện bằng fragment** | `s07-03`, `s07-04` | **Chưa làm** | Bảng được đổi thành hình, nhưng lớp "chọn" vẫn lộ đáp án trước bài tập. Lỗi nặng vẫn còn nguyên. |
| Hình bản đồ chương có nhãn ý tưởng và dải số Y | `s07-03` | Làm khác | Mạch đã có hình (đạt NT29). Nhưng không có nhãn ý tưởng, còn dải số Y bị chuyển xuống ghi chú diễn giả, ngược với đề xuất. Các ô cải tiến bị làm nhạt ô thuật toán chính, gây hiểu lầm. |
| Ghi lại câu hỏi trung tâm | `s07-03` | Đã làm | Đạt. |
| Bỏ "chi phí trên Web" cho HITS | `s07-03` | Làm một phần | Nhãn đã đổi thành "8n+2ℓ mỗi vòng", nhưng mục Chức năng vẫn ghi "chi phí trên Web". Ba cột của hình vẫn mang ba đơn vị khác nhau. |
| Thêm cột "Tính trước · mỗi truy vấn" và "Nếu"; "$w$ dồn vào thể thao"; "HITS trên đồ thị con" | `s07-04` | Chưa làm | Lời giải vẫn chỉ gồm tên phương pháp và đầu ra. |
| Câu 1 tự kiểm tra | `s07-05` | Đã làm | Đạt: hỏi "trùng kết quả nào", buộc sinh viên nhận ra TrustRank. Số $0{,}146$ không còn trên trang nào. |
| Câu 2 theo Tình huống 04.2 | `s07-05` | Đã làm | Đạt. Câu buộc vận dụng. |
| Câu 3 thêm "trên cả Web" | `s07-05` | Đã làm | Hết mâu thuẫn, nhưng đáp án vẫn tra được: $9n+2\ell>8n+2\ell$ ở `s07-02`, $2{,}50\cdot10^{12}$ trên hình `s07-03`. |
| Tài liệu tham khảo | `s07-06` | Sửa thêm | Hợp lý: đủ nguồn cho bảng ứng dụng ở mạch 1. Trang ở đúng trần 60/60, không còn chỗ. |

---

## 3. Trình tự trình bày (NT-DSFA-14, NT-DSFA-16, NT15)

Mạch 7 không có thuật toán mới nên không phải đi đủ mười bước. Các bước còn áp dụng được là: bài toán, ví dụ, đánh giá, và bài tập cuối mạch.

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| 1 | **Đáp án đứng trước bài tập.** Hình `s07-03` viền đậm "Ghép véc-tơ", "Khối lượng rác", "HITS" kèm nhãn "chọn". `s07-04` hỏi đúng ba danh sách đó và giấu đáp án bằng fragment. Bài tập cuối mạch thành bài chép lại. | `s07-03`, `s07-04` | nặng |
| 2 | **Thiếu bước "ví dụ".** Mạch 7 không còn con số nào từ ví dụ chung: không có Y $0{,}310$ / $0{,}146$ / $0{,}53$, không có $g_{\mathrm A}=3/10$, không có $h^*$. Bảng kết quả chỉ còn ký hiệu, và lý do chọn cải tiến thay thuật toán chính không có trên trang. | `s07-01`, `s07-03` | vừa |
| 3 | **Bước "bài toán": không có lý do cần mỗi cột.** Đầu cột chỉ có tên, không nói PageRank chung thiếu gì. | `s07-03` | vừa |
| 4 | **Giả thiết ghép sai kết quả.** Hàng "khối lượng rác" ghi giả thiết "cùng $\beta$; $T$ cách ly" cho $\sum_ir^*_is_i=0$. Theo Mệnh đề 04.21, đẳng thức này chỉ cần $r^*$, $\rho$ là phân phối, tức $1-1=0$. Giả thiết cách ly là điều kiện để ngưỡng $s>0$ *bắt đúng cụm*. Tình huống 04.3 cho thấy đẳng thức vẫn đúng khi cách ly bị vi phạm, chỉ có thứ tự là sai. Sinh viên sẽ nhớ nhầm rằng đẳng thức cần cách ly. | `s07-01` | vừa |
| 5 | **Đánh giá chưa đủ trường hợp.** Có thời gian và bộ nhớ, nhưng thiếu "dừng sớm khi $\Delta\le\tau$". Vì vậy không có trường hợp tốt nhất (dừng sớm) và xấu nhất ($K$ vòng). Bất biến (giữ phân phối) không xuất hiện; với trang tổng kết thì chấp nhận được. | `s07-02` | nhẹ |
| 6 | **Ký hiệu chưa định nghĩa trong ô "Bảo đảm".** "$y_\rho$ không tăng theo $m$". | `s07-02` | nhẹ |
| 7 | **Làm nhạt thuật toán chính trên bản đồ.** Ô PageRank theo chủ đề và ô TrustRank bị làm nhạt, trong khi cả hai cải tiến *gọi* chúng. Hình nói ngược với mũi tên "dùng lại". | `s07-03` | vừa |
| 8 | **Ba cột của hình mang ba đơn vị chi phí khác nhau**, và mục Chức năng vẫn ghi "chi phí trên Web". Phần chi phí này trùng với `s07-02`. | `s07-03` | nhẹ |
| 9 | **Câu 3 tự kiểm tra tra được ngay** trên `s07-02` và `s07-03`. Nhãn mục tiêu của trang là "1, 4, 5", nhưng câu 3 kiểm chi phí (mục tiêu 6). | `s07-05` | nhẹ |
| 10 | **Lời giải bài tập thiếu "trên đồ thị con" cho HITS** và thiếu cột giả thiết, trong khi lời giải của ghi chú có cả hai. | `s07-04` | nhẹ |
| 11 | **Ứng dụng.** Mạch 7 không nêu lại hệ thống nào. `s07-06` chỉ ghi nguồn. | — | đạt |

---

## 4. Đề xuất

### 4.1 Gộp `s07-03` và `s07-04` thành một trang chạy từng bước (sửa lỗi 1, 2, 3, 7, 8, 10)

Trang gộp `lec04-s07-03`, tiêu đề "Vấn đề trung tâm: ngoài PageRank chung, liên kết cho điểm nào?". Trang mang `data-handrun="true"`. Tiêu đề không tính vào số đếm, nên câu hỏi trung tâm nằm ở đó.

**Mặt trang** (khoảng 28, trần 30, cần đo lại):

- "**Câu hỏi:** cổng thông tin cần ba danh sách (đầu cột); chọn phương pháp, đầu ra."
- Hình `ban-do-chuong-tra-loi-slide.svg` dạng `figure.handrun-stack`, gồm một nền và ba lớp.
- Dòng cuối, hiện cùng lớp 3: "Mỗi đầu ra một phương pháp, đúng khi giả thiết đáy cột còn giữ."

**Nền, luôn hiện.** Mọi nhãn ≤ 5 âm tiết, nên số đếm bằng 0.

- Ô đỉnh: "PageRank chung", nhãn phụ "một điểm cho mọi người".
- Ba đầu cột, mỗi đầu cột có nhãn bài toán và nhãn "vì sao cần":
  - "Theo chủ đề" / "sở thích khác nhau";
  - "Liên kết rác" / "cụm thổi điểm";
  - "Hai vai trò" / "dẫn đường, nội dung".
- Trên mỗi cột một nhãn danh sách: "«thể thao»", "nghi rác", "tổng hợp".
- Hàng thuật toán chính, mỗi ô có nhãn ý tưởng in nghiêng:
  - "PageRank theo chủ đề" / *dịch chuyển về S*;
  - "TrustRank" / *dịch chuyển về T*;
  - "HITS" / *h, a tính lẫn nhau*.
- Hàng cải tiến:
  - "Ghép véc-tơ" / *cộng k véc-tơ*;
  - "Khối lượng rác" / *so ρ với r\**.
- Mũi tên nét đứt "dùng lại" từ ô PageRank theo chủ đề sang ô TrustRank.
- Không ô nào bị làm nhạt.

**Lớp 1 (fragment 1), cột trái.**

- Ô "Ghép véc-tơ" viền đậm, nhãn "chọn", đầu ra "xếp theo g".
- Mũi tên "tính trước" từ ô PageRank theo chủ đề xuống ô Ghép.
- Nhãn lý do, hai dòng: "mỗi truy vấn: 31 000" và "tính lại: 1,3·10¹²".
- Ô đáy viền đậm: "nếu: cùng β, bù theo u".

**Lớp 2 (fragment 2), cột giữa.**

- Ô "Khối lượng rác" viền đậm, nhãn "chọn", đầu ra "s lớn trước".
- Mũi tên "gọi" từ ô Khối lượng rác lên ô TrustRank.
- Hai cặp cột nhỏ so Y (đậm) với A (xám), số từ Ví dụ 04.10 và Tình huống 04.2:
  - cặp "ρ": Y $0{,}146$, A $0{,}145$, nhãn "ρ: Y ngang A";
  - cặp "s": Y $0{,}53$ (trên trục 0), A $-0{,}40$ (dưới trục 0), nhãn "s: tách theo dấu".
- Ô đáy: "nếu: T cách ly".

**Lớp 3 (fragment 3), cột phải.**

- Ô "HITS" viền đậm, nhãn "chọn", đầu ra "xếp theo h".
- Nhãn "đồ thị con truy vấn".
- Ô đáy: "nếu: λ₁ đơn".

Phần tô dùng viền đậm và nhãn chữ, không dùng bốn màu `term-*`, đúng quy ước của mục 2.

**Tác dụng.**

- Sinh viên chọn trước, rồi mới thấy đáp án hiện theo từng cột.
- Mỗi đáp án có một con số giải thích vì sao chọn cải tiến: 31 000 so với $1{,}3\cdot10^{12}$; ρ của Y ngang A, còn $s$ tách được theo dấu.
- Nhãn ý tưởng giúp sinh viên kể lại được cả năm phương pháp.
- Phần chi phí trên Web trùng với `s07-02` bị bỏ khỏi hình.

**Ngân sách.** Mạch 7 còn 6 trang, phần giảng còn 70/72. Trang trống không cần dùng lại. Nên để dư, vì `s07-01`, `s07-02`, `s07-06` đều sát trần 60. Cần sửa theo các tham chiếu tới `s07-04` ở `storyboard-chung.md`: §0 mục 5, 8, 9; §2 "Fragment"; §5 bảng hình.

*Nếu tác giả muốn giữ 7 trang:* bỏ lớp "chọn" và nhãn chi phí khỏi `s07-03`, giữ nền có nhãn ý tưởng, rồi chuyển ba lớp trên sang dạng fragment của `s07-04`. Cách này cũng sửa được lỗi 1.

### 4.2 `lec04-s07-01` — Bảng tổng kết (sửa lỗi 4; số đếm không tăng)

- **Hàng "khối lượng rác":**
  - giả thiết: "$r^*$, $\rho$ là phân phối";
  - công thức: "$\sum_ir^*_is_i=0$: luôn có trang $s\le0$; $s_i=1-\rho_i/r^*_i$".
  - Phần chữ thay đổi ước khoảng −1, cần đo lại. "$T$ cách ly" đã nằm ở ô đáy cột giữa của bản đồ, đúng vai trò điều kiện để *phương pháp* đúng.
- **Hàng "giới hạn HITS":** viết "$h^*=N(\psi_1)$, $\psi_1$ của $LL^{\mathsf T}$" để sinh viên biết $\psi_1$ là véc-tơ riêng của ma trận nào (+2). Bù lại bằng cách rút "cụm dạng đơn giản" thành "cụm đơn giản" và bỏ "với" ở hàng khối lượng rác.

### 4.3 `lec04-s07-02` — Bảng tổng kết (tiếp) (sửa lỗi 5, 6)

- Chuyển "mỗi vòng" từ bốn ô lên tiêu đề cột: `Chi phí mỗi vòng, bộ nhớ`. Bớt được khoảng 6 từ.
- Dùng phần bớt được để thêm vào chú thích: "Tối đa $K$ vòng, dừng sớm khi $\Delta\le\tau$; bộ nhớ tính bằng byte." Chú thích này cho trường hợp xấu nhất và tốt nhất.
- Ô "Bảo đảm" của TRUSTRANK: thay "$y_\rho$ không tăng theo $m$" bằng "thêm trang hỗ trợ không tăng điểm đích". Câu mới dài hơn khoảng 4 từ. Nếu vượt 60, giữ ký hiệu và thêm "($m$: số trang hỗ trợ)" vào chú thích.

### 4.4 `lec04-s07-05` — Câu hỏi tự kiểm tra (sửa lỗi 9)

- **Câu 3:** thay bằng câu vận dụng nối với câu 2. "Thử hai tập tin cậy trên cả Web: gọi KHỐI-LƯỢNG-RÁC hai lần, hay tính PageRank một lần, tiết kiệm bao nhiêu?"
  - Đáp án ở ghi chú diễn giả: $4{,}99\cdot10^{12}$ so với $3{,}79\cdot10^{12}$ (ghi chú §5, câu tự kiểm tra 3).
  - Câu mới dài tương đương câu cũ và không tra được trên trang nào.
- Sửa nhãn mục tiêu thành "1, 4, 6".

### 4.5 `lec04-s07-00`, `lec04-s07-06`

- `s07-00`: nếu gộp theo 4.1, sửa danh mục thành "bảng kết quả · bảng thuật toán · bản đồ và chọn phương pháp · tự kiểm tra".
- `s07-06`: đạt, không sửa thêm. Trang đã ở 60/60.

---

## 5. Phương án trang sau sửa

| Trang | Nội dung | Thay đổi |
|---|---|---|
| `s07-00` | Tiêu đề mạch | sửa danh mục |
| `s07-01` | Bảng tổng kết | sửa giả thiết hàng khối lượng rác, sửa ô HITS |
| `s07-02` | Bảng tổng kết (tiếp) | "mỗi vòng" lên tiêu đề cột; dừng sớm; ô TrustRank |
| `s07-03` | Vấn đề trung tâm (gộp với bài tập, chạy từng bước) | nhãn ý tưởng, nhãn lý do, ba lớp fragment |
| `s07-04` | Câu hỏi tự kiểm tra | sửa câu 3 |
| `s07-05` | Tài liệu tham khảo | — |

Tổng phần giảng: 70/72 trang.

---

## 6. Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 5 |
| Mạch dẫn dắt | 6 |
| Trực quan hóa | 6 |
| Liên kết ví dụ–toán | 4,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

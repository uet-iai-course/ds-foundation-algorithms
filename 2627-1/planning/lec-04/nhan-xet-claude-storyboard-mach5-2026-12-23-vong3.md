# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Khối lượng rác", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `e399cc5` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Khối lượng rác", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 5 "Khối lượng rác", Bài 04 (bản sửa vòng 2)

Phạm vi gồm tám trang, từ `lec04-s05-00` đến `lec04-s05-07`; dưới đây viết gọn là `s05-xx`. Tôi đối chiếu với `nhan-xet-truoc.md`, `storyboard-chung.md` và ghi chú (§4.2, §4.4, §5, Tình huống 04.2–04.3). Tôi đã tính lại mọi số trên mặt trang và hình theo ghi chú. Các số đều đúng, trừ hai chỗ lệch do làm tròn nêu ở mục 4 (Ưu tiên 3).

---

## 1. Kể lại như sinh viên

Phần này chỉ dựa vào mục "Mặt trang" và hình dự kiến.

### 1.1 Ý đồ của phần này

Mạch trước dùng ngưỡng TrustRank 0,16. Ngưỡng này bắt được cụm Y, P₁, P₂ nhưng bắt luôn A và C, hai trang nằm ngoài cụm (`s05-01`). TrustRank thấp có hai lý do: trang ở xa tập tin cậy T, hoặc trang là rác. Nhìn một con số thì không tách được hai lý do này (`s05-00`). Mạch này đặt TrustRank cạnh PageRank của chính trang và định nghĩa *khối lượng rác*. Sau đó mạch chạy thử trên đồ thị bảy trang với $T=\{\mathrm B,\mathrm D\}$, thấy ngưỡng 0 bắt đúng cụm, rồi chỉ ra trường hợp hỏng: tập tin cậy chứa một trang có bình luận (`s05-06`).

Tôi kể lại được ý đồ. Tập $T$ nay đã có trên hình (`s05-01`) và trong câu hỏi (`s05-04`).

### 1.2 Phương pháp và thuật toán

**(a) Ngưỡng TrustRank (phương pháp trước, nhắc lại ở `s05-01`).** Trang nào có TrustRank dưới 0,16 thì bị đánh dấu. Tôi kể lại được.

**(b) KHỐI-LƯỢNG-RÁC (`s05-01` đến `s05-05`).**
- **Ý tưởng trong một câu.** Đặt TrustRank cạnh PageRank của chính trang. Trang nào có phần lớn PageRank không đến từ T thì bị nghi.
- **Từng bước bằng lời.**
  1. Tính PageRank của mọi trang (*PageRank*).
  2. Tính TrustRank với tập tin cậy (*TrustRank*), dùng cùng hệ số β.
  3. Với mỗi trang, chia TrustRank cho PageRank, lấy 1 trừ kết quả (*so sánh*), rồi trả về danh sách.
  4. Chọn trang nghi vấn theo giá trị vừa tính.
- **Vì sao giải được vấn đề.** Hình cột ở `s05-01` cho thấy rõ:
  - A và C nằm ngoài T, cả hai cột đều thấp. So với chính nó thì A, C không thiếu tin cậy.
  - Ở A, cột TrustRank còn cao hơn cột PageRank ("nhận thêm từ T").
  - Ở Y, khoảng hở 0,164 giữa hai cột được ghi "không đến từ T".
  - Bảng ở `s05-04` đi theo đúng ba bước của listing. Sau hàng *TrustRank*, tôi so hai hàng theo từng cột và đoán được dấu của $s$.
- **Khác phương pháp trước ở đâu.**
  - Tốn thêm một phép lặp PageRank (`s05-03`).
  - Ngưỡng đặt trên một tỷ lệ, không đặt trên điểm tuyệt đối.
  - Kết quả: A, C hết bị bắt nhầm (hình hai trục, `s05-05`).
- **Bước 4 dùng quy tắc nào?** Không rút ra được từ trang chiếu (`s05-02`, `s05-04`, `s05-05`, `s05-07`).
  - `s05-02` nói "$s_i$ gần 1: nghi vấn".
  - `s05-04` và `s05-05` dùng ngưỡng $s_i>0$; khóa ở `s05-00` cũng là "ngưỡng 0"; tiêu đề `s05-05` khẳng định chung "Ngưỡng $s>0$ tách cụm khỏi trang tốt".
  - Y có $s=0{,}53$, vậy đã "gần 1" chưa? Sang Bài tập 04.4 (`s05-07`), nếu dùng ngưỡng 0 thì tôi sẽ đánh dấu A, C, D trên một đồ thị không có cụm.
- **Vì sao PageRank và TrustRank phải dùng cùng β?** Không rút ra được từ trang chiếu (`s05-02`, `s05-03`). Chữ "cùng β" xuất hiện ở ba chỗ và là một khóa của mạch, nhưng không trang nào nói nó để làm gì.

**(c) Khi giả thiết bị vi phạm (`s05-06`).**
- Với $T=\{\mathrm C\}$, cạnh C → Y có nhãn "trỏ tới rác" và C có nhãn "có bình luận". Đọc cùng dòng "Giả thiết: cách ly gần đúng", tôi hiểu giả thiết là: trang tin cậy không trỏ tới rác.
- Tin cậy chảy thẳng vào Y nên $\rho_{\mathrm Y}=0{,}284$ cao nhất, và $s_{\mathrm Y}$ chỉ còn 0,09.
- B, D chỉ nhận tin cậy qua A ("tin cậy qua A"), nên thành hai trang bị nghi nhất (0,41).

Tôi kể lại được đoạn này. Đây là thay đổi tốt nhất so với bản trước.

### 1.3 Các công thức chính

- **$s_i=\dfrac{r^*_i-\rho_i}{r^*_i}=1-\rho_i/r^*_i$ (`s05-02`).**
  - Tử (1) là phần PageRank không đến từ T, mẫu (2) là toàn bộ PageRank. Thương là tỷ lệ của phần "không đến từ T" trong PageRank. Dòng thế số cho Y ra khoảng 0,53, khớp hình cột.
  - Với A, C, B, D thì tử (1) **âm**. Một "phần không đến từ T" mà âm nghĩa là gì? Tôi chỉ rút ra được một nửa (`s05-01`, `s05-02`). Dòng "Trực quan" nói "$s_i<0$: TrustRank vượt PageRank", và nhãn "nhận thêm từ T" ở `s05-01` cho biết A nhận thêm.
  - Nhưng vì sao TrustRank lại vượt được PageRank thì không rút ra được từ trang chiếu của mạch này (`s05-01`, `s05-02`). Lý do là TrustRank dồn toàn bộ phần dịch chuyển vào T. Tôi chỉ biết điều này nếu nhớ mạch 4.
- **Chi phí $K(4n+\ell)+K(5n+\ell)+n+n$ (`s05-03`).**
  - Ba nhãn ghép đúng với ba bước của listing. Nhãn (2) "kể lập $v_T$" giải thích số hạng $+n$. Tôi kể lại được.
  - Trên mặt trang, đây chưa được nói là cận khi chạy đủ $K$ vòng.
- **Mệnh đề $s_i\le1$, $\sum_ir^*_is_i=0$, kèm chứng minh một dòng (`s05-05`).**
  - Tôi kể được: $\rho_i$ không âm nên $s_i\le1$. Tổng PageRank trừ tổng TrustRank bằng $1-1$, nên có trang dương thì có trang âm.
  - Mệnh đề này **có nghĩa gì cho việc chọn ngưỡng** thì trang chiếu không nói (xem 1.2(b)).
- **Dòng mẫu của A ở `s05-04`:** $\tfrac{21}{145}\cdot\tfrac{29}{3}=\tfrac75$, nên $s_{\mathrm A}=-\tfrac25$. Kể lại được.
  - Khi tôi tự tính lại từ các số thập phân trong bảng thì ra A −0,41, C −0,39, B, D −1,46. Bảng ghi −0,40, −0,40 và −1,47.

### 1.4 Những chỗ cần sửa trước hết

1. Quy tắc chọn trang nghi vấn: $s>0$ hay $s$ gần 1 (`s05-00`, `s05-02`, `s05-05`, `s05-07`).
2. Lý do phải dùng cùng β (`s05-02`, `s05-03`).
3. Nghĩa của tử số khi âm, và cơ chế khiến TrustRank vượt PageRank (`s05-01`, `s05-02`).
4. Hàng *so sánh* không khớp với số thập phân trên cùng trang (`s05-04`).

---

## 2. Các đề xuất lần trước đã được thực hiện ra sao

| Đề xuất lần trước | Trang | Thực hiện | Đánh giá |
|---|---|---|---|
| Ghi tập tin cậy lên trang: B, D viền đôi kèm "tập T"; câu hỏi có $T=\{\mathrm B,\mathrm D\}$ | `s05-01`, `s05-04` | Có | Tốt. Chỗ hở lớn nhất của vòng trước đã được lấp |
| "Trực quan": $s$ gần 1 thì nghi vấn | `s05-02` | Có | Đúng ghi chú. Nhưng nay hai quy tắc cùng đứng trên mặt trang, xem mục 4, Ưu tiên 1 |
| Dòng đầu `s05-05` nói rõ ngưỡng 0 là của ví dụ | `s05-05` | Có ở dòng 1 | Tiêu đề trang vẫn khẳng định chung, nên chưa gỡ hết |
| Ghi chú diễn giả `s05-07` gỡ mâu thuẫn ngưỡng 0 | `s05-07` | Có | Sinh viên không thấy ghi chú diễn giả, nên mâu thuẫn còn nguyên trên mặt trang |
| "xa T" đổi thành "ngoài T, cả hai thấp" | `s05-01` | Có | Tốt |
| Nhãn "nhận thêm từ T" ở A | `s05-01` | Có | Tốt. Nhãn này là hình ảnh của $s<0$ |
| Chỉ viền cột TrustRank dưới ngưỡng; nhãn "ngưỡng TrustRank" | `s05-01` | Có | Tốt. Lỗi nhỏ trong mô tả: ghi "năm cột", thật ra là **bốn** cột (A, C, Y, "P₁, P₂"), vì P₁, P₂ đã gộp |
| "bắt nhầm cả A, C" trên mặt trang | `s05-01` | Không làm; giữ câu trùng trang lời giải TrustRank (#12) | Chấp nhận được, vì nhãn hình nói thay. Đề xuất sắp lại nhóm cột ở mục 4 làm chữ "trang tốt" hiện ra trên hình |
| Chứng minh Mệnh đề 04.21 bằng công thức hiển thị | `s05-05` | Có | Tốt. Bỏ hai ngoặc dưới "PageRank", "TrustRank" ở hai số 1. Thêm lại thì không tốn số đếm |
| Hình hai trục: tách nhãn A, Y; cùng tỷ lệ với trục số TrustRank; tô vùng cùng kiểu gạch | `s05-05` | Có | Tốt. Vẫn còn chỗ cải thiện (mục 4, Ưu tiên 4) |
| Bảng chạy tay ghi số thập phân, dòng mẫu A bằng phân số, việc là đoán dấu, ô "cụm" | `s05-04` | Có | Tốt về sư phạm. Phần "nói rõ hàng *so sánh* tính từ giá trị đúng" không làm, sinh ra chỗ lệch ở mục 1.3 |
| Bốn nhãn "trỏ tới rác", "có bình luận", "tin cậy qua A", "vẫn bắt, yếu" | `s05-06` | Có | Rất tốt. Giả thiết và lý do B, D bị nghi nay kể lại được |
| Nhãn (2) "TrustRank, kể lập $v_T$"; việc là thử hai tập T | `s05-03` | Có | Tốt |
| Việc ở `s05-02`: tính $s$ của P₁ | `s05-02` | Có | Số cần dùng (0,058; 0,153) nằm ở trang trước, sinh viên phải nhớ hay lật lại (mục 4) |
| Thêm "đồ thị bốn trang" vào đề bài tập | `s05-07` | Có | Tốt |
| Cân bằng bằng số trong ghi chú diễn giả (tùy chọn) | `s05-05` | Không thấy trong storyboard mạch | Không bắt buộc |

**Tóm lại.** Bản này thực hiện gần đủ các đề xuất. Năm chỗ "không rút ra được" của vòng trước đã giải quyết được bốn: tập T, chứng minh, nghĩa giả thiết, "xa T". Chỗ còn lại ($s$ gần 1) được thêm vào nhưng lại sinh ra mâu thuẫn mới với ngưỡng 0.

---

## 3. Đối chiếu trình tự NT-DSFA-14 (cải tiến, vòng rút gọn)

| Bước | Trang | Đánh giá |
|---|---|---|
| Mở từ giới hạn của thuật toán chính | `s05-00`, `s05-01` | Đạt |
| Ý tưởng | `s05-01` | Đạt, có hình cột |
| Định nghĩa (công thức trung tâm) | `s05-02` | Đạt |
| Mã giả: hàm con có tên, gọi lại PAGERANK và TRUSTRANK | `s05-03` | Đạt. Nhãn bước ▷ trùng tên hàng của bảng chạy tay |
| Độ phức tạp | `s05-03` | **Lệch nhẹ:** đứng trước chạy tay, thay vì ở bước đánh giá. Chấp nhận được cho vòng rút gọn. Còn thiếu chữ "tối đa" để biết đây là cận xấu nhất. Không nói về trường hợp tốt nhất (dừng sớm theo τ) |
| Chạy tay ngay sau mã giả, hiện dần theo lượt bấm | `s05-04` ▶ | Đạt về số liệu (ba hàng, ba bước). **Lệch:** không có hình hiện dần. Chấp nhận được, vì thêm hình sẽ hạ trần từ 40 xuống 30 trong khi trang đang ở 39, và hình cột (`s05-01`), hình hai trục (`s05-05`) đã đứng hai bên |
| Tính chất có chứng minh | `s05-05` | Đạt nội dung. **Lệch vị trí:** đứng sau chạy tay, trong trang đánh giá. Chấp nhận được, vì Mệnh đề 04.21 là tính chất của đại lượng $s$, không phải của bài toán, và đóng vai phép kiểm. Mệnh đề chưa được dùng để giải thích quy tắc ngưỡng (mục 4) |
| Đánh giá: bất biến, thời gian, bộ nhớ | `s05-03`, `s05-05` | Đạt ở mức vòng rút gọn |
| Giả thiết không được bỏ | `s05-06` | Đạt |
| Cài đặt | không có | Đúng: vòng rút gọn không có trang cài đặt |
| Ứng dụng | không lặp | Đúng: ứng dụng đã nêu một lần ở mạch 1. Tình huống 04.2 chỉ làm câu hỏi miệng, Tình huống 04.3 làm giả thiết |
| Bài tập cuối mạch | `s05-07` | Đạt |

Mạch dài hơn mức tối thiểu của vòng rút gọn (thêm định nghĩa, chạy tay, đánh giá, giả thiết). Phần dài thêm đều có lý do (NT23, NT33) và nằm trong trần trang.

---

## 4. Vấn đề và đề xuất theo trang

### Ưu tiên 1: một quy tắc nghi vấn nhất quán (`s05-00`, `s05-05`, `s05-07`)

**Vấn đề.** Mặt trang đang đưa ra hai quy tắc, "$s$ gần 1" (`s05-02`) và "ngưỡng 0" (khóa ở `s05-00`, tiêu đề `s05-05`). Bài tập 04.4 cho $s=(0{,}162;\,-0{,}582;\,0{,}302;\,0{,}050)$ trên một đồ thị không có cụm. Ngưỡng 0 đánh dấu ba trang tốt, còn lời giải ghi "không trang nào nghi vấn". Mệnh đề 04.21 chính là chìa khóa gỡ chỗ này: trung bình của $s$, lấy trọng số theo PageRank, bằng 0, nên luôn có trang dương. Vì vậy $s>0$ chưa đủ để kết luận là rác. Hiện mặt trang không rút ra hệ quả đó.

**Đề xuất (không thêm trang):**
- **`s05-05`, tiêu đề** (không tính số đếm): "Trên đồ thị bảy trang, $s>0$ tách đúng cụm".
- **`s05-05`, dòng 1:** bỏ cụm "Trên đồ thị bảy trang,", vì tiêu đề đã nói (bớt khoảng 5 đơn vị).
- **`s05-05`, dòng Mệnh đề:** rút còn "**Mệnh đề.** $s_i\le1$ và $\sum_ir^*_is_i=0$." (bớt khoảng 7 đơn vị). Thêm một dòng hệ quả: "Luôn có trang $s_i>0$, kể cả trang tốt; nghi vấn khi $s_i$ gần 1." (khoảng 13 đơn vị). Số đếm ước khoảng 26/30, cần đo lại bằng `dem.py`.
- **`s05-05`, công thức chứng minh:** thêm ngoặc dưới "tổng PageRank" và "tổng TrustRank" ở hai số 1 (không tốn số đếm).
- **`s05-00`, `strand-keys`:** đổi "ngưỡng 0" thành "$s$ gần 1".
- **`s05-07`:** thêm "Trang nào nghi vấn?" (khoảng 4 đơn vị, trần 60). Sinh viên sẽ tự gặp hệ quả của Mệnh đề trên một đồ thị không có rác. Đây là cách khép mạch tốt nhất, và lời giải ở ghi chú đã có sẵn.

### Ưu tiên 2: lý do của "cùng β" và gọn trang listing (`s05-03`)

- "**Trường hợp biên:** $T=V$ cho $\rho=r^*$ và $s=0$, nhờ cùng $\beta$." (khoảng +3 đơn vị). Đây là lý lẽ của Nhận xét 04.22 rút gọn lại: nếu khác β thì $T=V$ vẫn cho $s\ne0$.
- "**Đầu vào:** như TrustRank." Bỏ "PageRank cùng $\beta$", vì đó là giả thiết, không phải đầu vào (−3).
- Dòng sau công thức chi phí: "phép toán, tối đa; bộ nhớ $24n$ byte." Thêm "tối đa" để nói đây là cận xấu nhất, và bỏ "cho $r^*$, $\rho$, $s$" (khoảng −2).
- Số đếm ước khoảng 37/40.

### Ưu tiên 3: bảng chạy tay khớp số trên trang (`s05-04`)

**Vấn đề.** Tính từ hai hàng thập phân thì A ra −0,41, C −0,39, B, D −1,46, khác hàng *so sánh*.

**Đề xuất.** Mở rộng công thức hiển thị (không tốn số đếm) thành
$$\frac{\rho_{\mathrm A}}{r^*_{\mathrm A}}=\frac{21/145}{3/29}=\frac75,\qquad\frac{\rho_{\mathrm C}}{r^*_{\mathrm C}}=\frac{19/145}{19/203}=\frac75,\qquad s_{\mathrm A}=s_{\mathrm C}=-\frac25.$$
- Viết dạng thương hai phân số cho thấy hàng *so sánh* được tính từ giá trị đúng.
- Công thức cũng giải thích vì sao A và C cùng ra −0,40.
- Chỗ lệch −1,46 / −1,47 của B, D nói ở ghi chú diễn giả.

### Ưu tiên 4: hình rõ hơn (`s05-01`, `s05-05`)

**`s05-01`: sắp lại nhóm cột theo vai trò** thành "B, D" | A | C | Y | "P₁, P₂".
- Dưới trục có ba ngoặc: "tập T", "trang tốt" (A, C nay nằm liền nhau), "cụm".
- Nhãn "ngoài T, cả hai thấp" chỉ cần một ngoặc, không còn hai mũi tên vượt qua nhóm B, D.
- Thêm nhãn "nhận hết dịch chuyển" (5 âm tiết) trên nhóm B, D. Nhãn này cho sinh viên cơ chế khiến TrustRank vượt PageRank (mục 1.3).

**`s05-04`: đổi cột bảng theo cùng thứ tự.** Hàng *so sánh* khi đó đọc tăng dần: −1,47 | −0,40 | −0,40 | 0,53 | 0,62. Dấu đổi đúng ở biên ô "cụm". Đây là một hình ảnh có sẵn, không tốn chữ.

**`s05-05`: đảo chiều trục dưới**, cho giá trị giảm từ 1 ở bên trái xuống −1,5 ở bên phải, kèm mũi tên "càng nghi" chỉ sang trái trên cả hai trục.
- Hai vùng "bị đánh dấu" khi đó cùng nằm bên trái.
- Đoạn nối của P₁, P₂, A, C và B, D gần như thẳng đứng. Chỉ đoạn của Y xiên mạnh: Y rời nhóm A, C để nhập vùng gạch cùng P₁, P₂.
- A, C đi thẳng từ vùng gạch ở trục trên xuống vùng trắng ở trục dưới, nên nhãn "hết bắt nhầm" đọc được ngay.
- Với chiều hiện tại, đoạn của B, D và của P₁, P₂ cắt chéo qua toàn hình.
- Trục trên giữ nguyên chiều để vẫn khớp với trục số TrustRank của trang lời giải TrustRank.

**Mô tả hình `cot-pr-tr-slide.svg`:** sửa "năm cột TrustRank dưới ngưỡng" thành "bốn cột".

### Các điểm nhỏ

- **`s05-02`:** việc của sinh viên dùng số ở trang trước. Thêm vào công thức hiển thị dòng $s_{\mathrm P_1}=1-\dfrac{0{,}058}{0{,}153}\approx\,?$ (không tốn số đếm).
- **`s05-02`, dòng "Trực quan.":** đổi vế sau thành "$s_i<0$: trang nhận thêm từ T" (khoảng +2, ước 38/40). Vế này dùng đúng chữ trên nhãn hình `s05-01` và cho tử số âm một nghĩa.
- **`s05-06`:** hình có bảy cặp "$s$ cũ / $s$ mới" trên bảy đỉnh. Đề xuất ghi $s$ cũ nhạt và nhỏ, $s$ mới đậm. Khóa đọc ghi "$s$ cũ: $T=\{\mathrm B,\mathrm D\}$" để nối với `s05-04`.

### Ngân sách trang

Không đề xuất nào thêm hay bỏ trang. Mạch 5 giữ 8 trang và 12 phút, deck giữ 71/72. Mọi thay đổi thuộc một trong bốn loại: tiêu đề, công thức hiển thị, nhãn hình (≤ 5 âm tiết), hoặc thay chữ có bù trừ. Số đếm ước sau sửa: `s05-02` khoảng 38/40, `s05-03` khoảng 37/40, `s05-05` khoảng 26/30, `s05-07` khoảng 29/60; cần đo lại bằng `dem.py`. Ở phần chung, cập nhật mô tả hai hình trong §5 và khóa của mạch 5.

---

## 5. Chấm điểm

Bản này tiến bộ rõ. Kể lại như sinh viên nay gần đủ, các hình đều mang đúng khẳng định, và tính chất đã có chứng minh. Còn hai chỗ "không rút ra được từ trang chiếu": quy tắc nghi vấn và lý do của "cùng β". Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9. Ý 3 còn hở ở nghĩa của tử số âm và chỗ lệch số trong bảng, nên "Liên kết ví dụ–toán" cũng chưa đạt 9. "Từ lý thuyết đến thuật toán" đạt 9: chuỗi định nghĩa → listing có hàm con → chạy tay theo đúng nhãn bước → chi phí gắn nhãn theo bước được nối chặt.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 9,0 |

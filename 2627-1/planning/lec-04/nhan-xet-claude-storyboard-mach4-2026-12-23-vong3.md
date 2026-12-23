# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Phát hiện liên kết rác: TrustRank", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `e399cc5` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Phát hiện liên kết rác: TrustRank", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 4 (vòng 3): Phát hiện liên kết rác, TrustRank

Tôi đã đọc mạch 4 trong `storyboard-mach.md`, nhận xét vòng trước trong `nhan-xet-truoc.md`, phần chung trong `storyboard-chung.md`, và §2.4 cùng §4 của `ghi-chu.md`. Báo cáo không ghi ra tệp nào. Mã trang viết gọn `s04-xx`, tức `lec04-s04-xx`.

---

## Kể lại như sinh viên

*(Chỉ dựa trên mục "Mặt trang" và hình dự kiến của `s04-00` đến `s04-11`.)*

### 1. Ý đồ của phần này

Ở đồ thị bảy trang, cụm ba trang Y, P₁, P₂ đẩy Y lên đầu PageRank. Thanh ở `s04-02` cho thấy Y có 0,310, gần gấp ba A (0,103), là trang tốt cao nhất. Vì thế cần một loại điểm mà cụm không nâng lên được. Phần này đi qua bốn chặng:
- phân tích vì sao cụm nâng được Y: ba nguồn điểm, phần từ ngoài bị nhân 25/9, hai phần ba điểm đến từ dịch chuyển;
- quan sát rằng trang không tới được từ nơi dịch chuyển thì có điểm 0;
- TrustRank, tức chỉ dịch chuyển về các trang đã kiểm, kèm chạy tay, cài đặt và đánh giá;
- giới hạn: một ngưỡng bắt được Y thì cũng bắt nhầm A, C.

**Rút ra đủ.** Đây là chỗ tiến bộ rõ nhất so với vòng trước. Câu dẫn ở `s04-00` và thanh mờ "A: 0,103" ở `s04-02` đã nói ra vấn đề ngay đầu mạch.

### 2. Các phương pháp xuất hiện

**(a) PageRank dịch chuyển đều, áp lên cụm (`s04-01`, `s04-02`)**
- *Ý tưởng:* đọc trên hình ba dòng điểm chảy vào Y, viết hai phương trình rồi giải ra điểm của Y.
- *Từng bước:*
  - Y nhận phần $x$ từ trang bình luận C ở ngoài, nhận lại điểm từ mỗi trang hỗ trợ, và nhận phần dịch chuyển $b$.
  - Mỗi trang hỗ trợ chỉ nhận một phần $m$ điểm của Y cộng phần $b$ của chính nó. Không trang ngoài nào trỏ vào nó, và cụm không có lối ra.
  - Điểm đi từ Y sang trang hỗ trợ rồi quay về Y giữ lại phần $\beta^2$, nên được cộng dồn. Dòng trung gian có $\beta^2y$ khớp với cung "giữ β²".
  - Thế số: $x$ = 0,037 nhân 25/9 thành 0,104; phần dịch chuyển vào trang hỗ trợ là 0,127 và tăng theo $m$; phần dịch chuyển vào chính Y là 0,079.
- *Vì sao là vấn đề:* hai phần ba điểm của Y (0,206) đến từ dịch chuyển. Phần vào trang hỗ trợ tăng theo $m$, nên tạo thêm trang hỗ trợ là được thêm điểm.
- **Rút được.**

**(b) Dịch chuyển chỉ về B, D, giả sử bỏ C → Y (`s04-03`)**
- *Ý tưởng:* nếu dịch chuyển chỉ rơi vào vài trang thì trang không tới được từ các trang đó có điểm 0.
- *Từng bước:* giả sử bỏ cạnh C → Y. Vùng A, B, C, D tới được từ B, D, không có lối ra và nhận mọi dịch chuyển, nên giữ trọn tổng 1. Vì thế Y, P₁, P₂ có điểm 0, trong khi với dịch chuyển đều Y vẫn được 0,206.
- *Khác (a):* dịch chuyển không đều mà dồn vào một tập trang.
- *Chỗ trống (nhẹ):* vì sao chọn đúng B, D thì không rút ra được từ trang chiếu (`s04-03`). Phải sang `s04-04` mới biết đó là các trang đã kiểm.

**(c) TrustRank (`s04-04` đến `s04-09`)**
- *Ý tưởng:* chỉ dịch chuyển về các trang người kiểm xác nhận là tốt, và tin cậy lan theo liên kết.
- *Từng bước:*
  1. Đặt $1/|T|$ trên mỗi trang của $T$, 0 ở các trang khác.
  2. Gọi lại PageRank theo chủ đề.
  3. Mỗi vòng, điểm đi qua một cạnh được nhân ⅘ rồi chia cho số liên kết ra (½ ở C và Y). B, D được cộng thêm 1/10.
  4. Tin cậy tiến một liên kết mỗi vòng: Y có điểm từ vòng 2, P₁ từ vòng 3.
  5. Đến vòng 74, thay đổi nhỏ hơn $10^{-8}$ thì dừng.
- *Vì sao giải được:* cụm nằm ngoài $T$ nên mất phần (2), (3), và tin cậy chỉ vào được qua cửa C → Y. Ở `s04-09`, hai số hạng dịch chuyển bị gạch nên $y_\rho$ không còn $m$. Điểm của Y giảm từ 0,310 xuống 0,146.
- *Khác PageRank:* chỉ khác $v$. Khi $T=V$ thì ra lại PageRank.
- *Chỗ trống:*
  - **"tập hạt giống (seed set)"** ở `s04-08`: không rút ra được từ trang chiếu (`s04-08`). Chưa trang nào nói người kiểm xem tập hạt giống rồi giữ các trang tốt làm $T$. Thuật ngữ này xuất hiện lần đầu ngay trong bảng chi phí.
  - **Mệnh đề ở `s04-09` thiếu giả thiết "không nút cụt".** Trang `s04-07` vừa nói: bỏ C → Y và C → A thì Y vẫn được 0,120. Nhưng theo công thức ở `s04-09`, khi đó $x_\rho=0$ nên $y_\rho=0$. Sinh viên thấy hai trang mâu thuẫn nhau. Không rút ra được từ trang chiếu (`s04-09`) rằng mệnh đề cần điều kiện không có nút cụt.
  - **Vì sao $x_\rho>x$:** `s04-09` có số ($\rho_{\mathrm C}\approx0{,}131$), nhưng không có $r^*_{\mathrm C}\approx0{,}094$ để so. Sinh viên phải nhớ hàng PageRank ở `s04-06`. Rút được một nửa.
  - **Nhãn "$b=0$"** (`s04-09`): $b$ đã được định nghĩa ở `s04-01` là phần dịch chuyển chung của mọi trang. Đọc "$b=0$", sinh viên dễ hiểu là TrustRank bỏ hẳn bước dịch chuyển, chứ không chỉ bỏ phần rơi vào cụm.

**(d) Quy tắc ngưỡng (`s04-10`)**
- *Ý tưởng:* đánh dấu là rác mọi trang có TrustRank dưới một ngưỡng.
- *Từng bước:* xếp các trang lên trục số và vạch ngưỡng 0,16. Ngưỡng này bắt P₁, P₂, C, A, Y. Y nằm sát A.
- *Rút được:* ngưỡng nào bắt Y cũng bắt A, C.
- *Chỗ trống:* **vì sao Y vẫn leo lên ngang A** thì không rút ra được từ trang chiếu (`s04-10`). Lý do thật là cụm vẫn nhân $x_\rho$ lên 25/9 lần, còn A, C cũng ở ngoài $T$ và chỉ có tin cậy theo liên kết. Lý do này không nằm trên trang nào. Câu "TrustRank thấp do ít tin cậy" thì luẩn quẩn, vì TrustRank chính là độ tin cậy.

### 3. Các công thức chính

| Công thức (trang) | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $x=\sum_J\beta r^*_j/d_j$, $b=(1-\beta)/n$ (`s04-01`) | phần các trang ngoài gửi vào Y; phần dịch chuyển mỗi trang nhận như nhau (mũi tên chấm vào cả ba trang) | — |
| $p=\beta y/m+b$; $y=x+\beta mp+b$ (`s04-01`) | đọc thẳng từ các mũi tên, ba loại nét trùng ba màu | — |
| $y=x+\beta^2y+\dots$ và nghiệm (`s04-01`) | $\beta^2y$ là cung "giữ β²", nên mẫu số là $1-\beta^2$ | — |
| Hệ quả, ba số hạng (`s04-02`) | (1) từ ngoài, nhân 25/9; (2) dịch chuyển vào trang hỗ trợ, tăng theo $m$; (3) dịch chuyển vào Y; thanh 0,104 / 0,127 / 0,079 | vì sao (2) có dạng $\frac{\beta}{1+\beta}\cdot\frac mn$ (tự thế $b$ được; nhẹ) |
| Mệnh đề trang không tới được (`s04-03`) | kết luận và đủ lý do ("giữ trọn tổng 1") | — |
| $\rho=r^*_{v_T}$, $v_T$ (`s04-04`) | dịch chuyển đều trên $T$, 0 ngoài $T$ | — |
| Bảng chạy tay, $\Delta_t$ (`s04-06`) | mỗi hàng một vòng; nhãn cạnh "×⅘·½" cho ra $2/25$, $4/125$ trước khi hàng hiện; dừng khi $\Delta<10^{-8}$ | $\tau$ không ghi ở dòng dữ kiện (nhẹ) |
| Bất biến; $n+K(5n+\ell)$; $16n$; 86 / 74 (`s04-08`) | $\rho^t$ luôn là phân phối; thêm $n$ so với PageRank theo chủ đề; cận xấu nhất 86 cho mọi $T$ | "tập hạt giống"; tốt nhất và trung bình không được gọi tên |
| $y_\rho=x_\rho/(1-\beta^2)$, $p_\rho$ (`s04-09`) | hai số hạng dịch chuyển bị gạch, không còn $m$ | giả thiết không nút cụt; vì sao $x_\rho>x$ (thiếu $r^*_{\mathrm C}$) |
| Trục số và ngưỡng (`s04-10`) | ngưỡng bắt Y thì bắt A, C | vì sao Y sát A |

**Kết luận phần kể lại.** Ý đồ (ý 1) đã kể lại được đầy đủ. Ý 2 và ý 3 còn bốn chỗ cần sửa trước hết:
1. Lý do Y leo lên ngang A (`s04-10`).
2. Giả thiết không nút cụt của mệnh đề (`s04-09`), đang mâu thuẫn với `s04-07`.
3. "Tập hạt giống" chưa được định nghĩa (`s04-08`).
4. $x_\rho>x$ thiếu con số $r^*_{\mathrm C}$ để so (`s04-09`).

---

## Đề xuất vòng trước: đã thực hiện đến đâu

| Đề xuất | Trạng thái | Đánh giá |
|---|---|---|
| 1. Nói vấn đề ngay đầu mạch (`s04-00`, `s04-02`) | **Làm tốt** | Câu dẫn nêu vấn đề; thanh mờ "A: 0,103 · trang tốt cao nhất" cho thấy tỷ lệ gấp ba mà không tốn số đếm. |
| 2. Hệ số khuếch đại bằng số và hình (`s04-02`) | **Làm tốt** | Số hạng (1) viết $x\cdot\tfrac{25}9$, mốc "x: 0,037" có nhãn "×25/9", thêm nhãn "tăng theo m". Phần tùy chọn (dòng suy ra (2)) không làm; chấp nhận được. |
| 3. Dòng trung gian `s04-01`; nhãn hình `s04-03` | **Làm tốt** | $\beta^2y$ khớp cung "giữ β²"; có "giả sử bỏ" và "giữ trọn tổng 1". |
| 4. Hình `s04-04`: dịch chuyển chỉ vào B, D; "mất (2), (3)"; "ngoài T" | **Làm tốt** | Đủ cả ba. Hiểu lầm "A, C có nhận dịch chuyển" không còn. |
| 5. Listing `s04-05` theo trần 40 ký tự, gọi tên hàm con | **Làm tốt** | Mọi dòng ≤ 40 ký tự; dùng tên PAGERANK-THEO-CHỦ-ĐỀ, không còn số hiệu. Cột phụ chép vòng của hàm con không làm, có ghi lý do; đúng với quy tắc "hàm con có tên, gọi lại". |
| 6. Chạy tay `s04-06`: nhãn ×⅘·½ hiện trước hàng dùng nó, "+1/10", hàng dừng, in đậm | **Làm tốt** | Đúng cả bốn ý. Số 74 vòng và $\Delta_{73}$ đã kiểm bằng gói mã. Tôi đã kiểm lại bốn hàng đầu và hàng PageRank với ghi chú: khớp. |
| 7. Cơ chế rò ở `s04-07` | **Làm** | Ý hai nói đúng cơ chế. Cách xử lý để chờ sửa ghi chú §4.3: đúng nguyên tắc ghi chú là chuẩn. |
| 8. Gọi tên trường hợp ở `s04-08` | **Làm một phần** | Có "Xấu nhất / ví dụ" và "(thêm $n$)". "Tốt nhất" và "trung bình" vẫn không xuất hiện trên mặt trang. |
| 9. $x_\rho>x$ và câu hỏi mới ở `s04-09` | **Làm phần lớn** | Có công thức $x_\rho>x$; câu hỏi đổi sang phương án D → Y, đã kiểm bằng gói mã. Thiếu $r^*_{\mathrm C}\approx0{,}094$ để thấy vì sao C nhận nhiều hơn. |
| 10. Lý do bắt nhầm A, C ở `s04-10` | **Làm một phần** | Có câu "Ngưỡng nào bắt Y cũng bắt A, C", nhưng thiếu vế "Y vẫn được khuếch đại". Tác giả sửa đúng lỗi của tôi ở vòng trước: hiệu Y − A là $1/1305\approx0{,}0008$, không phải "hơn 0,001", nên nhãn "sát nhau" đúng hơn. Chữ "xa" được thay bằng "ít tin cậy", nhưng chữ mới làm câu luẩn quẩn. |
| Cập nhật phần chung | **Chưa làm** | Xem mục "Cập nhật phần chung" bên dưới. Đây là rủi ro thật, vì người vẽ hình có thể dựng theo nhãn sai còn trong phần chung. |

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Nhận xét |
|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 | Đúng: ứng dụng không nhắc lại. Kết quả ví dụ (Y gấp ba A) đã được gọi lại ở `s04-00` và `s04-02`. |
| 4. Tính chất, có chứng minh | `s04-01`, `s04-02`, `s04-03` | Mệnh đề 04.12 được chứng minh bằng cách đọc hình; Mệnh đề 04.14 có đủ lý do. Hệ quả 04.13 không có dòng suy ra, vì chỉ là phép thế; chấp nhận được. **Lệch nhỏ, đã chấp nhận từ trước:** Mệnh đề 04.14 là tính chất của công cụ, đóng vai cầu sang ý tưởng. |
| 5. Ý tưởng | `s04-04` | Tiêu đề dạng câu là câu ý tưởng, gộp với định nghĩa; đúng. |
| 6. Mã giả, chạy tay ngay sau, hiện dần | `s04-05`, `s04-06` ▶ | Đúng. **Lệch nhỏ:** dòng "Đúng, hội tụ…" thuộc bước 8 nhưng đặt trên trang listing. Chấp nhận được, vì trang Đánh giá đã 39/40. |
| 7. Cài đặt, không mã | `s04-07` | Đúng. |
| 8. Đánh giá | `s04-08`, `s04-09`, `s04-10` | **Lệch:** "tốt nhất, trung bình" không được gọi tên. Ghi chú §2.4 có sẵn ý dùng được: cận như nhau với mọi $v$, chỉ số vòng thực đổi theo $T$. Mệnh đề 04.17 đặt ở bước đánh giá chất lượng đầu ra: hợp với thứ tự của ghi chú. |
| 9. Cải tiến | mạch 5 | Đúng; `s04-10` dẫn sang khối lượng rác. |
| 10. Bài tập | `s04-11` | Đúng: chỉ có đề, không dòng nguồn. |

---

## Vấn đề và đề xuất theo trang

Không đề xuất nào thêm trang, nên mạch giữ 12 trang và deck giữ 71/72. Các đề xuất ưu tiên đưa thông tin vào công thức hiển thị hay nhãn hình ≤ 5 âm tiết, là những chỗ không tính vào số đếm.

### Ưu tiên 1. `s04-10`: cho thấy vì sao Y leo lên ngang A
- **Hình `trustrank-truc-so-slide.svg`:** phía trên trục, đặt một mốc mờ "$x_\rho$: 0,052" ở vị trí 0,052, ngay trái P₁, P₂. Từ mốc vẽ cung mũi tên tới Y (0,146), nhãn "×25/9". Cung này dùng cùng hình dạng với mốc "×25/9" của thanh ở `s04-02`. Sinh viên khi đó thấy cùng một cơ chế khuếch đại ở hai trang, và thấy chính nó đẩy Y qua A.
- **A, C:** giữ nhãn "bắt nhầm", thêm nhãn "ngoài T". Như vậy hình cho thấy A, C cũng ngoài $T$, chỉ có tin cậy theo liên kết, và không có vòng khuếch đại.
- **Dòng thứ ba:** thay câu luẩn quẩn bằng "Trang tốt ngoài $T$ cũng thấp: một số không tách được." Số đếm tương đương, vẫn ≤ 30.
- **Tùy chọn cho dòng Lời giải:** "(b); $y_\rho$ chỉ tăng theo $x_\rho$, không theo $m$." Vế "không theo $m$" đối lập trực tiếp với nhãn "tăng theo m" ở `s04-02`.

### Ưu tiên 2. `s04-09`: giả thiết đủ, nhãn chính xác, so với $r^*_{\mathrm C}$
- **Dòng mệnh đề:** "**Mệnh đề.** Không nút cụt, $T$ không chứa trang của cụm thì:". Câu này gỡ mâu thuẫn với con số 0,120 của `s04-07`. Nếu vượt 40, rút "**Câu hỏi:** cách nào tăng được $y_\rho$?" thành "**Câu hỏi:** cách nào tăng $y_\rho$?".
- **Mũi tên:** đổi nhãn "$b=0$" thành "$b=0$ trong cụm" hay "$(v_T)_i=0$ trên cụm". Đây là công thức hiển thị, không tính số đếm.
- **Công thức $x_\rho$:** thêm ngoặc dưới cho $x=\tfrac{38}{1015}$, nhãn "$r^*_{\mathrm C}\approx0{,}094$". Hai ngoặc 0,131 và 0,094 đặt cạnh nhau nói được rằng C ở cạnh $T$ nên nhận nhiều tin cậy hơn PageRank đều.

### Ưu tiên 3. `s04-08`: định nghĩa tập hạt giống, gọi tên ba trường hợp
- **Hàng Người kiểm:** "xem hết tập hạt giống (seed set) để chọn $T$".
- **Bù số đếm:** rút hàng Bộ nhớ thành "$16n$ byte, cộng $v_T$", tức bỏ "cho $\rho$, $\rho'$".
- **Hàng số vòng:** "Số vòng | xấu nhất 86 mọi $T$; thực tế đổi theo $T$: 74". Ý "cận như nhau, số vòng thực đổi theo $v$" lấy từ §2.4 của ghi chú.
- **Ghi rõ ở trường Quyết định:** tốt nhất và trung bình không phân tích riêng, vì chi phí mỗi vòng như nhau trong mọi trường hợp. Ghi như vậy thì người rà sau không hỏi lại.

### Ưu tiên 4. `s04-06` ▶: hai chỉnh nhỏ
- **Dòng dữ kiện:** thêm "$\tau=10^{-8}$" để hàng "74 (dừng)" có quy tắc dừng đi kèm. Tăng 1 đơn vị, lên 26/30.
- **Mũi tên "+1/10":** hiện ở lớp hàng 0, nên sinh viên có thể tưởng 1/2 của B, D đã gồm 1/10. Đổi nhãn thành "+1/10 mỗi vòng" (≤ 5 âm tiết), hoặc chuyển mũi tên sang lớp hàng 1.

### Ưu tiên 5. Các chỉnh nhẹ
- **`s04-03`, hình:** B, D thêm nhãn "đã kiểm". Nhãn này trả lời câu "vì sao B, D" và báo trước `s04-04`. Theo đầu §4 của ghi chú, người kiểm đã xác nhận B, D.
- **`s04-01`, Việc của sinh viên:** "viết phương trình của $p$" đã in sẵn trên trang, nên việc này không kiểm được gì. Đổi thành: "giải thích vì sao $m$ mất trong $\beta^2y$ nhưng còn trong $\beta mb$". Việc này nối thẳng với nhãn "tăng theo m" của trang sau.
- **`s04-02`, tùy chọn:** viết thêm dòng hiển thị $\frac{\beta mb}{1-\beta^2}=\frac{\beta}{1+\beta}\cdot\frac mn$ nếu bố cục còn chỗ. Không bắt buộc.
- **`s04-04`, tùy chọn:** cạnh nhãn "mất (2), (3)" vẽ hai ô mẫu hoa văn (chấm, nền nhạt) của hai đoạn tương ứng trên thanh ở `s04-02`, có gạch ngang. Hai trang khi đó nối nhau bằng hình, không cần chữ.

### Cập nhật phần chung (bắt buộc khi sửa)
- **Mục 5, hàng `tin-cay-hien-dan-slide.svg`:** còn nhãn cũ **sai** "½·⅕", "½·2/25". Thay bằng "×⅘·½", "+1/10" và hàng "74 (dừng)".
- **Mục 5, hàng `tin-cay-bay-trang-slide.svg`:** "cụm không nhận dịch chuyển" thay bằng "mất (2), (3)", "ngoài T", và ý dịch chuyển chỉ vào B, D.
- **Mục 5, các hàng `thanh-phan-ra-y-slide.svg` và `cat-lien-ket-slide.svg`:** thêm "A: 0,103", "×25/9", "tăng theo m", "giả sử bỏ", "giữ trọn tổng 1". Nếu làm ưu tiên 1, thêm các nhãn mới của `trustrank-truc-so-slide.svg`.
- **Mục 0, ý 8 và bảng mạch, cột cuối của hàng mạch 4:** "cách nào gấp đôi $y_\rho$" thay bằng "cách nào tăng $y_\rho$", khớp với `s04-09`.

---

## Chấm điểm

So với vòng trước, mạch đã đóng hầu hết các chỗ hở. Vấn đề được nêu ở đầu mạch, hệ số khuếch đại hiện bằng số và bằng hình, chạy tay đúng hệ số và có bước dừng, listing đúng quy ước. Ý đồ của mạch giờ kể lại được đầy đủ.

Còn bốn chỗ "không rút ra được từ trang chiếu" ở ý 2 và ý 3:
- lý do Y sát A (`s04-10`);
- giả thiết không nút cụt (`s04-09`);
- tập hạt giống (`s04-08`);
- $r^*_{\mathrm C}$ để so (`s04-09`).

Vì vậy, theo điều kiện đã nêu, "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa được 9. Bốn tiêu chí còn lại đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 9 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 9 |

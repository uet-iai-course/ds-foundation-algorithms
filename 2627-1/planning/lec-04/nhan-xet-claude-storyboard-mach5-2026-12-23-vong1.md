# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Khối lượng rác", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `1342335` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,0; Trực quan hóa 5,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Khối lượng rác", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 5: Khối lượng rác (Bài 04)

## 1. Kể lại như sinh viên

Phần này chỉ dùng mục "Mặt trang" và hình dự kiến của `s05-00` đến `s05-06`.

### 1.1 Ý đồ của phần này

Mạch này tìm những trang có điểm đến từ liên kết rác. Cách làm là so TrustRank với PageRank của từng trang (`s05-00`). Mạch đi theo thứ tự: định nghĩa khối lượng rác $s_i$, thuật toán ba bước, chạy trên đồ thị bảy trang, ngưỡng $s>0$ bắt đúng cụm Y, P₁, P₂, rồi trường hợp chọn sai tập tin cậy làm kết quả hỏng.

**Vì sao cần giải quyết:** câu "A, C không còn bị bắt nhầm" (`s05-04`) cho tôi đoán rằng ngưỡng TrustRank đã bắt nhầm A và C. Tuy vậy, vì sao TrustRank một mình thì sai, và vì sao so với PageRank lại sửa được, thì **không rút ra được từ trang chiếu** (`s05-00`, `s05-01`). Ý "TrustRank thấp có hai lý do: trang ở xa T, hoặc trang là rác" chỉ có ở ghi chú §5 và ở cuối mạch 4.

### 1.2 Thuật toán KHỐI-LƯỢNG-RÁC

- **Ý tưởng trong một câu:** lấy TrustRank chia cho PageRank, rồi lấy 1 trừ kết quả. Trang có $s$ lớn bị nghi là rác.
- **Kể bằng lời từng bước (theo `s05-02`):**
  1. tính PageRank của mọi trang;
  2. tính TrustRank với tập tin cậy, dùng cùng hệ số β;
  3. với mỗi trang, chia TrustRank cho PageRank, lấy 1 trừ đi, rồi trả về danh sách $s$.
- **Vì sao nó giải được vấn đề:** **không rút ra được từ trang chiếu** (`s05-01`). Dòng "Trực quan" chỉ nói $s$ gần 1 nghĩa là gì. Nó không nói vì sao chia cho PageRank lại tách được "trang xa T" khỏi "trang trong cụm".
- **Khác TrustRank ở đâu:** dùng thêm PageRank, và đặt ngưỡng ở 0 thay vì ngưỡng trên TrustRank. Kết quả là A, C thoát (`s05-03`, `s05-04`). Cơ chế thì **không rút ra được** (`s05-01`).
- **Giá trị $s$ âm nghĩa là gì** (A −0,40; B, D −1,47): **không rút ra được từ trang chiếu** (`s05-01`, `s05-03`).
- **Điều kiện cùng β:** kể được "T = V thì s = 0; khác β thì tin mọi trang mà A vẫn bị nghi" (`s05-02`, `s05-04`). Có hai chỗ gây rối: ví dụ đột ngột đổi sang đồ thị bốn trang, và "PageRank với β = 1" chưa từng được giải thích trong mạch.
- **Giả thiết bị vi phạm** (`s05-05`): kể được kết quả. Chọn C làm tập tin cậy thì B, D bị nghi nhất, còn Y gần như sạch. Vì sao B, D bị nghi và vì sao Y sạch thì **không rút ra được từ trang chiếu** (`s05-05`): mặt trang không cho TrustRank của Y hay của B, D. Tên "giả thiết cách ly gần đúng" cũng không có trên mặt trang, chỉ ở `s05-00`.

### 1.3 Các công thức chính

- **$s_i = 1-\rho_i/r^*_i$** (`s05-01`):
  - $\rho_i$ là TrustRank, $r^*_i$ là PageRank. `s05-01` chỉ viết "với $r^*$, $\rho$ cùng β" mà không gọi tên; phải sang listing `s05-02` mới thấy chú thích.
  - Tỷ số (1) được gọi là "phần điểm nhận nhờ tin cậy". Lấy 1 trừ đi thì ra "phần không nhờ tin cậy".
  - Sang `s05-03`, tỷ số của A là 7/5 và của B là 2,47: "phần" lớn hơn toàn bộ. Một "phần" vượt quá 1 có nghĩa gì thì **không rút ra được từ trang chiếu** (`s05-01`, `s05-03`).
- **Chi phí $K(4n+\ell)+K(5n+\ell)+n+n$** (`s05-02`):
  - K là số vòng; $4n+\ell$ và $5n+\ell$ phải tự nhớ từ Bài 03 và mạch 2.
  - Hai số hạng $n$ ứng với bước nào, và $24n$ byte gồm những gì: **không rút ra được từ trang chiếu** (`s05-02`).
- **$s_{\mathrm A}=1/28$ khi khác β** (`s05-04`): đủ để kể "khác β thì $s\ne0$ dù tin mọi trang".

**Tóm lại, chỗ cần sửa trước hết:**
1. Vì sao cần cải tiến (`s05-00`, `s05-01`).
2. Vì sao chia cho PageRank khử được yếu tố khoảng cách (`s05-01`).
3. Nghĩa của $s<0$ và của tỷ số lớn hơn 1 (`s05-01`, `s05-03`).
4. Từng số hạng chi phí ứng với bước nào (`s05-02`).
5. Cơ chế của trường hợp vi phạm giả thiết (`s05-05`).

## 2. Đối chiếu trình tự NT-DSFA-14 (vòng rút gọn: ý tưởng, mã giả, độ phức tạp)

| Bước | Trang hiện tại | Đánh giá |
|---|---|---|
| Nối từ hạn chế của thuật toán trước | không có | **Lệch.** Cải tiến phải "lặp lại từ ý tưởng", tức mở bằng hạn chế của TrustRank (ngưỡng bắt nhầm A, C). Mặt trang mạch 5 không nhắc hạn chế này; nó chỉ xuất hiện gián tiếp ở kết quả `s05-04`. |
| Ý tưởng | gộp vào định nghĩa `s05-01` | **Lệch.** Không có câu ý tưởng ("so với PageRank của chính trang để khử yếu tố khoảng cách", ghi chú §5 đoạn mở đầu). Định nghĩa đứng thay chỗ ý tưởng. |
| Mã giả (hàm con có tên, gọi lại) | `s05-02` | Đạt. Listing gọi PAGERANK và TRUSTRANK, nhãn bước khớp ghi chú. |
| Ví dụ chạy tay ngay sau mã giả, số liệu hiện dần | `s05-03` ▶ | **Lệch một phần.** Đúng vị trí. Nhưng fragment theo hàng trang, mọi fragment đều là *so sánh*. Hai bước *PageRank* và *TrustRank* của listing không hiện thành lượt bấm. Mỗi hàng hiện $s$ cùng lúc với $r^*$, $\rho$, nên câu hỏi được trả lời trước khi sinh viên kịp đoán. |
| Độ phức tạp | dòng cuối `s05-02` | **Lệch thứ tự.** Chi phí đứng trước chạy tay, còn trang đánh giá `s05-04` lại không có chi phí. Các số hạng chi phí cũng không gắn với bước. |
| Đánh giá | `s05-04` | Một phần trùng lời giải ở fragment cuối của `s05-03` ("đánh dấu đúng ba trang"). |
| Tính chất (không bắt buộc ở vòng rút gọn) | không có | **Không nhất quán với phần chung.** `storyboard-chung.md` §4 ghi Mệnh đề 04.21 ($\sum_i r^*_i s_i=0$) "lên deck", nhưng không trang nào của mạch 5 chứa nó. |
| Nhận xét 04.22 (cùng β) | mặt trang `s05-04` | **Không nhất quán với phần chung.** §4 ghi Nhận xét 04.22 "chỉ ở ghi chú diễn giả hay trang cài đặt". |
| Cài đặt | không có | Đúng: vòng rút gọn không có trang cài đặt. |
| Ứng dụng | không lặp | Đúng: khối lượng rác trên Yahoo! đã có ở `s01-12`. `s05-05` dùng Tình huống 04.3 làm giả thiết, không làm ứng dụng, nên được. |
| Bài tập cuối mạch | `s05-06` | Đạt. |

## 3. Vấn đề và đề xuất theo trang

### `lec04-s05-00`: trang tiêu đề

- **Vấn đề:** lời dẫn nói làm gì mà không nói vì sao. `strand-keys` có "tỷ số tin cậy", một thuật ngữ không trang nào sau dùng lại.
- **Đề xuất lời dẫn:** "TrustRank thấp vì trang ở xa T hay vì trang là rác; so với PageRank của chính trang để tách hai lý do." (khoảng 25 âm tiết)
- **Đề xuất `strand-keys`:** "hai lý do TrustRank thấp · khối lượng rác · ngưỡng 0 · cùng hệ số β · cách ly gần đúng".

### `lec04-s05-01` (mới): trang ý tưởng "TrustRank thấp chưa chắc là rác"

Trang này lấp chỗ trống lớn nhất (mục 1.1, 1.2) và cho sinh viên một hình để nhìn ra công thức trước khi đọc nó.

- **Mặt trang:**
  - "Ngưỡng TrustRank 0,16 bắt Y cùng A, C."
  - "A, C: cả hai cột đều thấp, vì trang ở xa T. Y: PageRank gấp đôi TrustRank, vì phần lớn điểm đến từ cụm."
  - "So TrustRank với PageRank của chính trang thì bỏ được yếu tố khoảng cách."
  - Số đếm ước 26, trần 30.
- **Hình mới `pagerank-trustrank-bay-trang-slide.svg`:** biểu đồ cột nhóm, cùng kiểu với `hai-bang-diem-slide.svg` của `s01-07` để sinh viên đọc quen.
  - Trục ngang theo thứ tự A, B, C, D, rồi Y, P₁, P₂. Ba trang cuối nằm dưới ngoặc "cụm thao túng".
  - Mỗi trang có hai cột: "PageRank" (nền xám) và "TrustRank" (gạch chéo). Số ghi trên đầu cột:

    | Trang | PageRank | TrustRank |
    |---|---|---|
    | A | 0,103 | 0,145 |
    | B, D | 0,094 | 0,231 |
    | C | 0,094 | 0,131 |
    | Y | 0,310 | 0,146 |
    | P₁, P₂ | 0,153 | 0,058 |

  - Đường nét đứt ngang ở 0,16, nhãn "ngưỡng TrustRank".
  - Ở Y, một ngoặc đánh dấu khoảng hở 0,164 giữa hai cột, nhãn "không đến từ T". Ở A, phần cột TrustRank vượt cột PageRank có nhãn "nhận thêm từ T".
  - Phân biệt bằng nền và gạch chéo, không chỉ bằng màu.
- **Ghi chú diễn giả:** PageRank của Y gồm phần dịch chuyển đều rơi vào cụm (13/63 ≈ 0,21, Ví dụ 04.11); TrustRank không có phần này.

### `lec04-s05-02` (gộp `s05-01` cũ với `s05-02` cũ): "Khối lượng rác: định nghĩa và thuật toán"

- **Vấn đề của `s05-01` cũ:**
  - Nhãn "(1) phần điểm trang nhận nhờ tin cậy" đặt dưới $\rho_i/r^*_i$ gây hiểu sai, vì tỷ số này bằng 1,4 ở A và 2,47 ở B.
  - $r^*$ và $\rho$ không được gọi tên.
  - Không có nghĩa của $s<0$.
  - Công thức trong listing lặp lại nguyên công thức định nghĩa, nên hai trang riêng là thừa.
- **Mặt trang đề xuất:**
  - "**Định nghĩa.** Khối lượng rác (spam mass), với PageRank $r^*$ và TrustRank $\rho$ cùng β:"
  - Công thức: $$s_i=\frac{\overbrace{r^*_i-\rho_i}^{(1)}}{\underbrace{r^*_i}_{(2)}}=1-\frac{\rho_i}{r^*_i}$$
  - Chú giải `.formula-legend`: "(1) phần không đến từ T; (2) toàn bộ PageRank".
  - Dòng thế số Y bằng số thập phân: $(0{,}310-0{,}146)/0{,}310\approx0{,}53$, kèm phân số $43/81$.
  - "**Trực quan.** $s$ gần 1: điểm hầu như không đến từ T; $s$ âm: trang nhận từ T nhiều hơn PageRank của nó."
  - Listing 5 dòng như cũ.
  - "Cùng β, để $T=V$ cho $\rho=r^*$ và $s=0$: tin mọi trang thì không trang nào bị nghi."
- **Đưa đi chỗ khác:** dòng chi phí chuyển sang `s05-04`. Ví dụ khác β (đồ thị bốn trang, β = 1) chuyển xuống ghi chú diễn giả, đúng như §4 của phần chung.
- **Số đếm:** ước 36–40, trần 40 vì trang không có hình. Nếu đo vượt 40, bỏ dòng "Trực quan." vì hình của `s05-01` mới đã nói ý này.

### `lec04-s05-03` ▶: chạy tay

- **Vấn đề:**
  - Fragment theo trang, nên không có lượt *PageRank* và *TrustRank*.
  - $s$ hiện cùng lúc với số liệu đầu vào, nên câu hỏi mất tác dụng dự đoán.
  - Các phân số như 469/190, 532/1395, 76/1305 là nhiễu.
  - Viết "B = D" trông như một đẳng thức.
  - Việc của sinh viên ("tính hàng A theo dòng mẫu") trùng đúng dòng mẫu đã hiện sẵn.
- **Đề xuất:** chuyển vị bảng. Cột là bảy trang A, B, C, D, Y, P₁, P₂, có khung viền đậm nhãn "cụm" quanh ba cột cuối. Mỗi hàng là một bước của listing, vẫn dùng `tr.fragment`, nên đúng quy ước của phần chung.

  | Fragment | Hàng | Nhãn bước | Số liệu |
  |---|---|---|---|
  | 1 | $r^*$ | *PageRank* | 0,103; 0,094; 0,094; 0,094; 0,310; 0,153; 0,153 |
  | 2 | $\rho$ | *TrustRank* | 0,145; 0,231; 0,131; 0,231; 0,146; 0,058; 0,058 |
  | 3 | $\rho/r^*$ | *so sánh* | 1,40; 2,47; 1,40; 2,47; 0,47; 0,38; 0,38 |
  | 4 | $s$ | *so sánh* | −0,40; −1,47; −0,40; −1,47; 0,53; 0,62; 0,62 |
  | 5 | Lời giải | | "(b); A, C có $s=-0{,}40$." |

  - Dòng mẫu cho A bằng phân số đúng hiện cùng fragment 3: $\tfrac{21}{145}\cdot\tfrac{29}{3}=\tfrac75$.
  - Câu hỏi vẫn đứng sẵn. Sau fragment 2, giảng viên dừng cho sinh viên chọn phương án.
  - Việc của sinh viên đổi thành "tính tỷ số của C từ hai số thập phân": $0{,}131/0{,}094\approx1{,}40$.
  - Số fragment là 5, trước đây là 6. Số đếm tương đương hiện nay (≤ 40).

### `lec04-s05-04`: đánh giá

- **Vấn đề:**
  - Câu đầu lặp lời giải của `s05-03`.
  - Việc của sinh viên ("so với hình `s04-10`") buộc phải lật ngược về mạch trước.
  - Ví dụ khác β đổi sang đồ thị bốn trang và đưa ra "β = 1".
  - Thiếu chi phí và thiếu Mệnh đề 04.21, dù §4 của phần chung ghi mệnh đề này lên deck.
- **Mặt trang đề xuất:**
  - "**Mệnh đề.** $\sum_i r^*_i s_i=0$, vì $r^*_i s_i=r^*_i-\rho_i$ và hai véc-tơ đều có tổng 1: cụm dương thì trang tốt phải âm." Mệnh đề này giải thích luôn vì sao A, B, C, D âm.
  - Chi phí là công thức hiển thị có chú thích: $\underbrace{K(4n+\ell)}_{(1)}+\underbrace{K(5n+\ell)+n}_{(2)}+\underbrace{n}_{(3)}$. Chú giải: "(1) PageRank; (2) TrustRank; (3) so sánh". Thêm dòng "bộ nhớ $24n$ byte: ba véc-tơ $r^*$, $\rho$, $s$".
  - Số đếm ước 28–30, trần 30. Nếu vượt, chuyển vế "vì …" của mệnh đề xuống ghi chú diễn giả.
- **Hình mới `hai-truc-nguong-slide.svg`** (thay `g7-khoi-luong-rac.svg`):
  - Hai trục số song song.
  - Trục trên "TrustRank", từ 0 đến 0,25: P₁, P₂ 0,058; C 0,131; A 0,145; Y 0,146; B, D 0,231. Vạch ngưỡng 0,16 kèm ngoặc "bị đánh dấu" phủ P₁, P₂, C, A, Y.
  - Trục dưới "khối lượng rác", từ −1,5 đến 1: B, D −1,47; A, C −0,40; Y 0,53; P₁, P₂ 0,62. Vạch ngưỡng 0 kèm ngoặc "bị đánh dấu" chỉ phủ Y, P₁, P₂.
  - Mỗi trang có đoạn nối giữa hai trục. Đoạn của A, C nét đậm, nhãn "hết bắt nhầm".
  - Cặp A (0,145) và Y (0,146) đứng sát nhau ở trục trên nhưng cách xa nhau ở trục dưới. Đây là khẳng định chính của hình.
- **Ghi chú diễn giả:** Nhận xét 04.22 (khác β); PageRank chỉ tính một lần cho nhiều tập T (Tình huống 04.2).

### `lec04-s05-05`: giả thiết bị vi phạm

- **Vấn đề:**
  - Tên giả thiết không có trên mặt trang.
  - Thiếu con số then chốt: TrustRank của Y thành cao nhất đồ thị.
  - Việc "giải thích vì sao B, D đứng đầu" không làm được, vì mặt trang không có $\rho_{\mathrm B}$.
- **Mặt trang đề xuất:**
  - "**Giả thiết:** trang tốt hiếm khi trỏ tới trang rác (cách ly gần đúng). $T=\{\mathrm C\}$ vi phạm: C trỏ thẳng tới Y."
  - "TrustRank: Y 0,284, cao nhất; P₁, P₂ 0,113; B, D chỉ 0,055, vì tin cậy tới B, D phải qua A."
  - "Khối lượng rác: B, D 0,41 đứng đầu; Y còn 0,09."
  - "Loại khỏi T trang có liên kết do người dùng đăng (gắn `ugc`)."
  - Số đếm ước 30. Nếu vượt, bỏ vế "vì tin cậy … qua A" xuống ghi chú diễn giả.
- **Lưu ý về số liệu:** $\rho_{\mathrm B}=\rho_{\mathrm D}=8/145$, $\rho_{\mathrm A}=18/145$, $\rho_{\mathrm P}=148/1305$ không có trực tiếp trong ghi chú. Tôi suy ra chúng từ $s$ và $r^*$ của Tình huống 04.3; tổng bảy giá trị bằng 1. Cần kiểm lại bằng `lien_ket_rac.py` trước khi đưa lên trang.
- **Hình:** giữ bố cục `t-c-vi-pham-slide.svg`, nhưng nhãn dưới mỗi đỉnh ghi cặp "$s$ cũ / $s$ mới", ví dụ "Y 0,53 / 0,09", "B 0,47 / 0,41". Sinh viên so được với `s05-03` mà không phải lật lại trang.

### `lec04-s05-06`: bài tập

Đạt. Có thể thêm một dòng nhắc nguồn số liệu: "PageRank bốn trang: Bài 03; TrustRank: Bài tập 04.3". Dòng này nằm trong trần 60.

## 4. Bố cục đề xuất và ngân sách trang

| Mới | Nội dung | Từ trang cũ |
|---|---|---|
| `s05-00` | tiêu đề, lời dẫn nêu hai lý do TrustRank thấp | `s05-00` (sửa) |
| `s05-01` | **ý tưởng**, hình cột PageRank và TrustRank | **thêm** |
| `s05-02` | định nghĩa và listing | **gộp `s05-01` và `s05-02`** |
| `s05-03` ▶ | chạy tay theo ba bước của listing | `s05-03` (chuyển vị bảng) |
| `s05-04` | đánh giá: hai trục ngưỡng, $\sum r^*s=0$, chi phí | `s05-04` (bỏ ví dụ khác β, nhận dòng chi phí) |
| `s05-05` | giả thiết bị vi phạm | `s05-05` (sửa) |
| `s05-06` | bài tập | giữ |

- **Số trang:** trang thêm được bù bằng việc gộp `s05-01` cũ vào `s05-02` cũ. Mạch 5 vẫn 7 trang, deck vẫn 71 trang (trần 72), thời lượng vẫn 12 phút.
- **Hình:** thêm 2 hình mới, bỏ dùng lại `g7-khoi-luong-rac.svg`. Phần chung đổi thành 14 hình mới và 6 hình dùng lại, 19 trang có hình.
- **Phần chung cần cập nhật:**
  - §0 mục 13 và §5 (bảng hình).
  - §4: Mệnh đề 04.21 nằm ở `s05-04`; Nhận xét 04.22 chỉ ở ghi chú diễn giả, khớp với dòng "không lên deck".
  - §3: "khối lượng rác" xuất hiện đầu tiên ở `s05-02`.

## 5. Chấm điểm (bản storyboard hiện tại)

Ý 1 và ý 2 của mục Kể lại có chỗ không rút ra được (`s05-00`, `s05-01`, `s05-05`), nên hai tiêu chí đầu dưới 9. Ý 3 cũng không làm đủ (`s05-01`, `s05-02`, `s05-03`), nên "Liên kết ví dụ–toán" dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,0 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 5,5 |
| Liên kết ví dụ–toán | 7,0 |
| Cân bằng trực giác–chứng minh | 6,0 |
| Từ lý thuyết đến thuật toán | 7,5 |

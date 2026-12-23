# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Phát hiện liên kết rác: TrustRank", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `1342335` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,0; Trực quan hóa 6,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Phát hiện liên kết rác: TrustRank", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc mạch 4 trong `storyboard-mach.md`, phần chung trong `storyboard-chung.md` và §1.2, §2.2–2.4, §4 của `ghi-chu.md`. Báo cáo dưới đây chưa ghi ra tệp nào.

# Rà soát storyboard mạch 4: Phát hiện liên kết rác, TrustRank

## Kể lại như sinh viên

*(Chỉ dựa trên mục "Mặt trang" và hình dự kiến của `s04-00` … `s04-11`.)*

### 1. Ý đồ của phần này

Người làm rác dựng một cụm trang: một trang đích và nhiều trang hỗ trợ trỏ qua lại với nhau, rồi chèn một liên kết từ bên ngoài vào trang đích. Phần này tính điểm của trang đích và thấy hai điều. Thứ nhất, điểm từ ngoài vào bị nhân lên khoảng 3,6 lần. Thứ hai, càng nhiều trang hỗ trợ thì trang đích càng được cộng thêm điểm. Sau đó phần này đổi bước dịch chuyển: chỉ dịch chuyển về các trang người kiểm đã xác nhận là tốt. Đó là TrustRank. Phần này chạy thử TrustRank trên đồ thị bảy trang, chỉ ra rằng thêm trang hỗ trợ không còn giúp trang đích, và kết thúc ở giới hạn: một ngưỡng cố định bắt được Y nhưng bắt nhầm cả A và C.

**Vì sao cần giải quyết?** Không rút ra được từ trang chiếu (`s04-00`, `s04-01`, `s04-02`). Trong mạch này, chỗ duy nhất nhắc tới điểm của Y là "$y=9/29$" ở `s04-02`. Không trang nào nói Y đang **đứng đầu PageRank (0,310), gấp 3 lần A**, tức không nói rác đang thắng. Sinh viên phải tự nhớ lại `s01-09`. Tập $T$ cũng xuất hiện ở `s04-05` như một khái niệm mới, dù trong phát biểu bài toán ở mạch 1, $T$ đã là đầu vào.

### 2. Các phương pháp xuất hiện

**(a) PageRank thường áp lên cụm (phương pháp đối chứng, `s04-02`, `s04-03`)**
- *Ý tưởng:* viết phương trình điểm cố định cho trang đích và trang hỗ trợ, rồi giải ra $y$.
- *Từng bước:* trang đích nhận ba dòng điểm: từ ngoài vào, từ các trang hỗ trợ, và từ bước dịch chuyển. Mỗi trang hỗ trợ cũng nhận một phần dịch chuyển. Điểm đi một vòng đích → hỗ trợ → đích còn giữ lại phần $\beta^2$, nên được cộng dồn nhiều lần.
- *Vì sao là vấn đề:* (1) nhân $x$ lên 3,6 lần; (2) tỷ lệ với $m$.
- **Chỗ trống:** không rút ra được từ trang chiếu (`s04-03`) rằng số hạng (2) và (3) đều là **phần dịch chuyển** rơi vào cụm. Nhãn hiện tại "vào trang hỗ trợ · vào trang đích" không nói *cái gì* vào. Đây lại chính là phần TrustRank sẽ cắt bỏ, nên mất mắt xích then chốt giữa tính chất và ý tưởng.

**(b) PageRank theo chủ đề, dịch chuyển về B, D, khi đã bỏ C → Y (`s04-04`)**
- *Ý tưởng:* trang không tới được từ nơi dịch chuyển thì có điểm 0.
- *Vì sao bằng 0:* không rút ra được từ trang chiếu (`s04-04`). Trang chỉ có phát biểu, không có lý do, và hình cũng không có nhãn gợi ý "điểm vào vùng A–D rồi không ra được".
- *Khác (a) ở đâu:* không rút ra được (`s04-04`). Trang không cho đối chứng "dịch chuyển đều: Y vẫn có 0,206 dù không ai trỏ tới".

**(c) TrustRank (`s04-05` … `s04-07`)**
- *Ý tưởng một câu:* rút được từ `s04-00` và tiêu đề `s04-05`: dịch chuyển chỉ về các trang đã kiểm, và tin cậy lan theo liên kết.
- *Từng bước:* đặt $v$ bằng $1/|T|$ trên các trang của $T$, bằng 0 ở trang khác; gọi lại PageRank theo chủ đề. Mỗi vòng, mỗi trang chia điểm đều cho các trang nó trỏ tới và nhân với 4/5.
  - Không rút ra được (`s04-07`): **B, D được cộng thêm phần dịch chuyển $\tfrac15\cdot\tfrac12$ mỗi vòng**. Hàng 1 cho B = 3/10 mà không giải thích, chỉ Y và P₁ có dòng tính.
  - Không rút ra được (`s04-07`): **khi nào dừng**. Có cột $\Delta_t$ nhưng không có $\tau$ hay quyết định dừng, và bảng nhảy thẳng từ vòng 3 tới "giới hạn".
  - Không rút ra được (`s04-05`): việc "chỉ đường D → C → Y trên hình". Hình `tap-tin-cay.svg` là sơ đồ chung chung, không có các trang D, C, Y.
- *Vì sao giải được:* rút được từ `s04-09` và `s04-10`: $y_\rho$ không chứa $m$ vì $v_T = 0$ trên cụm. Tuy vậy, câu nối "(2) và (3) của `s04-03` biến mất" không viết ra.
- *Khác PageRank:* chỉ khác $v$ (`s04-06`, trường hợp biên $T=V$). Rút được.
- *Bất biến "tin cậy tiến một liên kết mỗi vòng":* sinh viên có thể nhìn ra trong bảng (Y có điểm từ vòng 2, P₁ từ vòng 3), nhưng trang không nói ra, và không có hình đồ thị để đối chiếu (`s04-07`).

**(d) Quy tắc ngưỡng (`s04-10`)**
- Đọc được từ trục số và vùng "bị đánh dấu".
- Không rút ra được: kết luận tổng quát "**mọi** ngưỡng bắt được Y đều bắt A, C", và lý do A, C thấp (xa $T$ chứ không phải rác).

### 3. Các công thức chính

| Công thức | Kể lại được | Chỗ không rút ra được |
|---|---|---|
| $x=\sum_{j\in J}\beta r^*_j/d_j$ (`s04-02`) | là "điểm từ ngoài vào trang đích" | $J$ và $d_j$ không được định nghĩa trên trang, nên mỗi số hạng (trang ngoài chia điểm cho $d_j$ liên kết rồi giữ phần $\beta$) **không rút ra được** (`s04-02`) |
| $b=(1-\beta)/n$ | trên hình là mũi tên "dịch chuyển" | "mỗi trang nhận như nhau" **không rút ra được** (`s04-02`) |
| $p=\beta y/m+b$ | — | hình không có mũi tên hay nhãn từ trang đích sang trang hỗ trợ, nên "mỗi trang hỗ trợ nhận $1/m$ điểm của trang đích" **không rút ra được** (`s04-02`) |
| $y=x+\beta mp+b$ | rút được: ba mũi tên trùng màu với ba số hạng | — |
| $y=(x+\beta mb+b)/(1-\beta^2)$ | câu "$\beta^2$ giữ lại" giúp hiểu vì sao có mẫu số | bước thế và chuyển vế không hiện, nhưng đây là bước đại số, chấp nhận được |
| Hệ quả, ba số hạng (`s04-03`) | (1) "từ ngoài × 3,6" rút được; $m/n$ rút được | (2) và (3) **là phần dịch chuyển**: **không rút ra được** (`s04-03`) |
| Mệnh đề 04.14 (`s04-04`) | kết luận rút được | lý do, và vì sao cần "không nút cụt", **không rút ra được** (`s04-04`) |
| $\rho=r^*_{v_T}$ (`s04-05`) | rút được, với kiến thức mạch 2 | — |
| $y_\rho=x_\rho/(1-\beta^2)$, $p_\rho=\beta y_\rho/m$ (`s04-09`) | rút được; lý do mất $b$ có ở `s04-10` | $J$ vẫn chưa định nghĩa |
| $n+K(5n+\ell)$ (`s04-06`) | $n$ phép gán cộng $K$ vòng | nội dung của $5n+\ell$ phải nhớ lại mạch 2 |
| $\Delta_t$ (`s04-07`) | — | không định nghĩa trong mạch; chấp nhận vì mạch 2 đã có |

**Kết luận phần kể lại:** sinh viên kể được khung chung. Bốn chỗ cần sửa trước hết:
1. Vì sao đây là vấn đề (`s04-00` đến `s04-02`).
2. Số hạng (2) và (3) là dịch chuyển, nên TrustRank cắt chúng (`s04-03`).
3. Lý do của Mệnh đề 04.14 (`s04-04`).
4. Dịch chuyển, điều kiện dừng và đồ thị trong ví dụ chạy tay (`s04-05`, `s04-07`).

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang hiện có | Nhận xét |
|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-08`, `s01-09`, `s01-12`) | **Đúng quy tắc:** ứng dụng không nhắc lại trong mạch 4. **Lệch nhẹ:** mạch không gọi lại kết quả của ví dụ bài toán (Y đứng đầu với 0,310), và $T$ được giới thiệu lại như khái niệm mới ở `s04-05`. |
| 4. Tính chất (có chứng minh) | `s04-01` → `s04-04` | `s04-02` có hướng giải, tốt. **Lệch:** `s04-04` (Mệnh đề 04.14) không có ý chứng minh, dù ghi chú có chứng minh ba bước ngắn ("U đóng, U nhận toàn bộ dịch chuyển, nên giữ đủ tổng 1"). `s04-01` không có hình, nên việc "kiểm ba điều kiện trên cụm Y, P₁, P₂" không làm được trên trang. |
| 5. Ý tưởng | `s04-05` | **Lệch:** ý tưởng gộp với định nghĩa. Câu nối từ tính chất sang ý tưởng (ghi chú, dòng 770: "mỗi trang hỗ trợ thêm 0,46/n nhờ dịch chuyển; dịch chuyển chỉ tới tập cho trước thì cụm không nhận phần này") không có trên mặt trang. Hình dùng lại không khớp với việc của sinh viên. |
| 6. Mã giả | `s04-06` | Hàm con có tên, gọi lại PAGERANK-THEO-CHỦ-ĐỀ: tốt. **Lệch:** (i) dòng chi phí $n+K(5n+\ell)$ là nội dung bước 8 đặt trên trang listing; (ii) phần mô tả mạch nói "tính đúng nằm trong một dòng của listing" nhưng mặt trang không có dòng nào về tính đúng; (iii) chú thích "▷ lan tin cậy" đứng một mình sau dòng `trả`, lệch khỏi dòng nó chú thích. |
| 6'. Chạy tay ngay sau mã giả, số và hình hiện dần | `s04-07` | Đúng vị trí, số hiện dần theo hàng. **Lệch:** không có hình ("đồ thị ở `s01-09`", cách khoảng 40 trang), nên phần "hình hiện dần" không có. Thiếu bước *dịch chuyển* và bước *dừng*. |
| 7. Cài đặt (không mã) | `s04-08` | Đúng thứ tự, không có mã. **Thiếu** các điểm cần lưu ý thật sự: $T\neq\varnothing$ (vì chia cho $\lvert T\rvert$); nút cụt làm phần bù rò tin cậy vào cụm (ghi chú, dòng 803: Y được 0,120); kiểu số, và $\tau=10^{-8}$ cho 74 vòng. Ý "chọn tập hạt giống" là cách lấy đầu vào hơn là điểm cài đặt. |
| 8. Đánh giá: bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | `s04-09`, `s04-10` | **Lệch lớn nhất.** Hai trang này đánh giá *chất lượng đầu ra* (Mệnh đề 04.17, giới hạn của ngưỡng), một việc cần làm. Nhưng cả mạch **không có**: bất biến và cách giữ; bộ nhớ; số vòng ($K_\varepsilon=86$ cho mọi $T$, thực tế 74); tốt nhất, xấu nhất, trung bình; chi phí con người (xem hết tập hạt giống, ghi chú dòng 849). TrustRank là thuật toán chính nên phải đi đủ vòng; "kế thừa Thuật toán 04.4" không thay được một trang có ba mục này. Mệnh đề 04.17 cũng không có dòng chứng minh, dù chỉ cần "lặp lại `s04-02` với $b=0$". |
| 9. Cải tiến | mạch 5 (khối lượng rác, vòng ngắn) | Đúng. |
| 10. Bài tập cuối mạch | `s04-11` | Đúng: chỉ có đề. |

Thêm một lỗi về thiết kế câu hỏi (NT33). Câu hỏi ở `s04-09` ("$m$ từ 2 lên 2000, $y_\rho$ thay đổi thế nào?") nằm ngay dưới công thức $y_\rho=x_\rho/(1-\beta^2)$, mà công thức này không có $m$. Sinh viên chỉ cần đọc công thức, không cần hiểu gì thêm.

---

## Đề xuất theo trang

Ưu tiên theo các chỗ "không rút ra được" ở trên.

### P1. `s04-00`: đưa vấn đề vào câu dẫn (không tốn số đếm, vì trang tiêu đề có số đếm 0)
Đổi `p.strand-lead` thành: "Cụm ba trang đẩy Y lên đầu PageRank (0,310, gấp 3 lần A). Cần điểm mà cụm không nâng được, lan ra từ các trang đã kiểm."

### P2. Gộp `s04-01` với `s04-02` thành "Cụm dạng đơn giản: ba nguồn điểm của trang đích"
- **Hình** `luong-hang-trong-cum-slide.svg`, mở rộng để hình mang luôn ba điều kiện của định nghĩa:
  - mũi tên trang đích → khối hỗ trợ, nhãn "$\beta y/m$ mỗi trang". Mũi tên này đang thiếu, nên $p$ không kể lại được;
  - mũi tên hỗ trợ → trang đích, nhãn "$\beta p$ mỗi trang", màu `term-d`;
  - hộp "từ ngoài", ghi kèm "C (bình luận)", mũi tên $x$ chỉ vào trang đích, màu `term-b`;
  - một mũi tên gạch chéo từ ngoài vào khối hỗ trợ, nhãn "không có";
  - nút trang đích ghi "Y", khối hỗ trợ ghi "P₁, P₂";
  - mũi tên $b$ nét chấm, màu `term-a`, nhãn "dịch chuyển, mỗi trang".
- **Mặt trang:**
  - "**Định nghĩa.** Cụm dạng đơn giản: trang đích (target page) và $m$ trang hỗ trợ (supporting page), nối như hình."
  - "**Ký hiệu:** $J$: trang ngoài trỏ tới trang đích; $\tB x$: điểm $J$ gửi vào; $\tA b$: phần dịch chuyển mỗi trang nhận."
  - Giữ hai phương trình, nghiệm và câu về $\beta^2$.
  - Ước khoảng 30 từ trên trần 30.
- Dòng thế số ($x$, $y$, $p$) chuyển sang P3.

**Kết quả:** bỏ được một trang để trả cho trang đánh giá ở P8. Ba điều kiện trở thành thứ sinh viên *nhìn thấy* chứ không phải đọc.

### P3. `s04-03`: nói rõ (2) và (3) là dịch chuyển, thêm thanh phân rã
- Sửa chú thích công thức (mỗi nhãn ≤ 6 âm tiết): "(1) từ ngoài, nhân khuếch đại · (2) dịch chuyển vào trang hỗ trợ · (3) dịch chuyển vào trang đích".
- **Hình mới** `phan-ra-diem-y-slide.svg`: một thanh ngang dài 0,310, chia làm ba đoạn:
  - 0,104 (`term-b`, "từ ngoài");
  - 0,127 (`term-d`, "qua trang hỗ trợ");
  - 0,079 (`term-a`, "vào trang đích");
  - ngoặc dưới hai đoạn sau, nhãn "dịch chuyển: 0,206".
- Thanh này thay dòng thế số dạng phân số; các phân số chuyển xuống ghi chú diễn giả.
- Vì có biểu diễn thứ hai của cùng đại lượng, trang này được tô màu theo NT32. Cần cập nhật mục 2 của phần chung: thêm `s04-03` vào danh sách trang được tô.
- Rút dòng "Trực quan." còn khoảng 12 từ để giữ trần 30.
- Ý trang mang theo: **hai phần ba điểm của Y đến từ dịch chuyển**. Đây là móc nối sang ý tưởng.

### P4. `s04-04`: chứng minh bằng hình và đối chứng với dịch chuyển đều
- **Hình** `cat-lien-ket-slide.svg`:
  - đổi nhãn "tới được từ S" thành "tới được từ B, D" (ký hiệu $S$ thuộc mạch 2);
  - thêm nhãn "không lối ra" trên viền vùng A–D;
  - thêm nhãn "dịch chuyển chỉ vào B, D" trên hai mũi tên nét chấm vào B, D.
- **Mặt trang:**
  - "**Mệnh đề.** Trang không tới được từ tập dịch chuyển có điểm 0, khi vùng tới được không có nút cụt."
  - "Vì: vùng tới được nhận toàn bộ dịch chuyển và không có liên kết ra, nên giữ đủ tổng 1."
  - Bảng hai cột "dịch chuyển đều | về B, D": hàng Y là 0,206 | 0; hàng P₁, P₂ là 0,111 | 0 (theo Ví dụ 04.9). Số trong ô bảng không được đếm.
- Ước khoảng 28 từ trên trần 30.

### P5. `s04-05`: thay hình và thêm câu nối
- **Hình mới** `tin-cay-bay-trang-slide.svg` thay `tap-tin-cay.svg`:
  - đồ thị bảy trang; B, D viền đôi, nhãn "tập T";
  - các đường D → C → Y và B → A → C → Y tô đậm, nhãn "đường tin cậy";
  - C nhãn "có bình luận"; cạnh C → Y nhãn "cửa duy nhất";
  - cụm Y, P₁, P₂ trong khung nét đứt, nhãn "không nhận dịch chuyển".
- Có hình này thì việc "chỉ đường D → C → Y" mới làm được.
- **Mặt trang:** rút gọn định nghĩa thành "**Định nghĩa.** TrustRank $\rho$: PageRank theo chủ đề với $v_T$ đều trên tập tin cậy (trusted set) $T$", giữ dòng giả thiết. Ước khoảng 27 từ.
- Ghi chú diễn giả nói rõ: TrustRank bỏ (2) và (3) ở `s04-03`, chỉ còn (1).

### P6. `s04-06`: tách nội dung đánh giá khỏi listing
- Bỏ dòng "Thêm $n$ phép gán …"; dòng này chuyển sang P8.
- Thay bằng: "**Tính đúng, hội tụ:** như Thuật toán 04.4 với $v=v_T$."
- Đặt "▷ lan tin cậy" trên đúng dòng `trả PAGERANK-THEO-CHỦ-ĐỀ(…)`.

### P7. `s04-07`: thêm hình hiện dần, bước dịch chuyển, bước dừng và hàng đối chứng
- **Hình mới**, nhỏ, đặt bên phải bảng: đồ thị bảy trang, B và D viền đôi.
  - Mỗi fragment tô nền các trang vừa có điểm dương: hàng 0 tô B, D; hàng 1 tô A, C; hàng 2 tô Y; hàng 3 tô P₁, P₂.
  - Nhãn chung của hình: "tin cậy đi một liên kết mỗi vòng".
- Chuyển hai dòng "hiện cùng hàng 2/3" thành nhãn cạnh trên hình:
  - C → Y: "$\tfrac12\cdot\tfrac15$";
  - Y → P₁: "$\tfrac12\cdot\tfrac2{25}$".
  - Làm vậy giảm số đếm ngoài hình và gắn phép tính vào đúng cạnh.
- Thêm vào hàng 1: "*dịch chuyển*: B, D thêm $\tfrac15\cdot\tfrac12=\tfrac1{10}$".
- Thêm một hàng fragment cuối "PageRank (Bài 03) | 0,103 | 0,094 | 0,094 | **0,310** | 0,153" để thấy ngay Y tụt từ 0,310 xuống 0,146.
- Thêm dòng "*dừng*: $\tau=10^{-8}$, dừng sau 74 vòng".
- Số fragment tăng từ 5 lên 6. Ước khoảng 30 từ trên trần 30 (trang có hình).

### P8. Đổi tên `s04-08` thành "Cài đặt" và bổ sung; thêm trang mới "Đánh giá: bất biến, thời gian, bộ nhớ" ngay sau
Trang mới được trả bằng việc gộp `s04-01` vào `s04-02` ở P2.

**Trang Cài đặt** (trần 40), ba ý:
1. Lập $v_T$ đủ $n$ trang và gọi lại hàm của mạch 2; kiểm $T\neq\varnothing$.
2. Có nút cụt thì phần bù chia đều, rò tin cậy vào cụm: ở Ví dụ 04.9 khi C cụt, Y được 0,120.
3. Chọn $T$ từ tập hạt giống (seed set).

**Trang Đánh giá** (trần 40):
- "**Bất biến:** $\rho^t$ là phân phối; $\rho^t_i>0$ chỉ khi $i$ cách $T$ không quá $t$ liên kết (không nút cụt)." Cách giữ: mỗi vòng chỉ chia điểm theo liên kết, và dịch chuyển chỉ vào $T$.
- Bảng ba hàng:
  - thời gian: $n+K(5n+\ell)$;
  - bộ nhớ: danh sách kề, $16n$ byte cho $\rho,\rho'$, cộng $v_T$;
  - số vòng: tốt nhất, xấu nhất và trung bình chỉ khác nhau ở số vòng; mỗi vòng luôn là $5n+\ell$; chặn trên $K_\varepsilon=86$ với mọi $T$; thực tế 74 vòng trên đồ thị bảy trang.
- "Chi phí người: xem hết tập hạt giống."

Bất biến về khoảng cách chỉ có ngầm ở Ví dụ 04.10 và câu tự kiểm tra 3. Theo P1 (ghi chú là chuẩn), cần thêm câu này vào §4.4 của ghi chú trước khi đưa lên trang.

### P9. `s04-09`: thêm dòng chứng minh, đổi câu hỏi
- Thêm "Vì: lặp lại lập luận về ba nguồn điểm với $b=0$, vì $v_T=0$ trên cụm."
- Đổi câu hỏi để phải hiểu cả công thức lẫn giả thiết, không chỉ dò xem có $m$ hay không: "**Câu hỏi:** người dựng cụm muốn tăng gấp đôi $y_\rho$. Thêm 1000 trang hỗ trợ, hay xin thêm liên kết từ trang gần $T$?"
- Ước khoảng 38 từ trên trần 40 (trang chữ).

### P10. `s04-10`: tổng quát hóa giới hạn của ngưỡng
- "**Lời giải:** chỉ $x_\rho$ có tác dụng; $m$ không có mặt vì $v_T = 0$ trên cụm. Giả thiết cách ly giữ $x_\rho$ nhỏ."
- "Ngưỡng nào bắt được Y (0,146) cũng bắt A (0,145) và C (0,131)."
- "TrustRank thấp có hai nguyên nhân: xa $T$, hoặc là rác." Câu này dẫn thẳng sang khối lượng rác ở mạch 5.
- Ước khoảng 29 từ trên trần 30.

### Bố cục sau khi sửa: vẫn 12 trang, tổng deck không đổi (71)

| Trang | Bước | Nội dung | Thay đổi |
|---|---|---|---|
| `s04-00` | — | Tiêu đề, câu dẫn có vấn đề | sửa |
| `s04-01` | 4 | Cụm dạng đơn giản và ba nguồn điểm | **gộp** từ `s04-01` cũ và `s04-02` cũ |
| `s04-02` | 4 | Hệ số khuếch đại và thanh phân rã | `s04-03` cũ, sửa |
| `s04-03` | 4 | Trang không tới được có điểm 0, kèm lý do | `s04-04` cũ, sửa |
| `s04-04` | 5 | TrustRank: ý tưởng, định nghĩa, hình bảy trang | `s04-05` cũ, đổi hình |
| `s04-05` | 6 | Listing | `s04-06` cũ, sửa |
| `s04-06` ▶ | 6' | Chạy tay có hình hiện dần | `s04-07` cũ, sửa |
| `s04-07` | 7 | Cài đặt | `s04-08` cũ, sửa |
| `s04-08` | 8 | Đánh giá: bất biến, thời gian, bộ nhớ, số vòng | **mới**, trả bằng phép gộp ở `s04-01` |
| `s04-09` | 8 | TrustRank của trang đích, câu hỏi | sửa |
| `s04-10` | 8 → mạch 5 | Lời giải, giới hạn của ngưỡng | sửa |
| `s04-11` | 10 | Bài tập 04.3 | giữ |

Khi đổi mã trang, cần cập nhật các tham chiếu trong phần chung: mục 0.5, 0.8, 0.13, bảng mạch, các bảng ở mục 4 và mục 5. Tổng số hình mới tăng thêm hai (`phan-ra-diem-y-slide.svg`, `tin-cay-bay-trang-slide.svg`) cộng một hình nhỏ ở trang chạy tay; mục 0.13 và mục 5 cần ghi lại.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 6 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6,5 |

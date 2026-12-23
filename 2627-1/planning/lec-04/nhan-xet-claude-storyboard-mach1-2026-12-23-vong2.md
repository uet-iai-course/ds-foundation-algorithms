# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `2d13b51` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc bản chỉnh sửa, nhận xét lần trước, phần chung và §1 của ghi chú, rồi kiểm lại các số liệu chính. Dưới đây là báo cáo.

# Nhận xét storyboard mạch 1 "— Mở đầu", Bài 04 (bản sau chỉnh sửa)

Mã trang viết tắt `s01-xx` nghĩa là `lec04-s01-xx`. Tôi đã kiểm lại các số trên mặt trang:
- $r^*_v$ của đồ thị bốn trang là (0,257; 0,281; 0,181; 0,281).
- Đồ thị bảy trang có A $3/29$, B, C, D $19/203$, Y $9/29$, P₁, P₂ $31/203$.
- Dòng thế số ở `s01-09` ra đúng $630/2030=9/29$.
- Bảng HITS có uy tín (1, 2, 2, 2, 1) và trung tâm (6, 3, 1, 4, 0).

Số đếm tôi đếm tay ở `s01-02`, `s01-06`, `s01-09`, `s01-10`, `s01-11` khớp con số ghi trong storyboard. Tôi không chạy `deck_lint.py`.

---

## Kể lại như sinh viên

*Tôi là sinh viên lần đầu học phần này. Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của 12 trang.*

### 1. Ý đồ của phần này

Bài 03 cho mỗi trang một điểm PageRank chung. Điểm ấy là điểm cố định của $F$, gồm phần đi theo liên kết và phần dịch chuyển đều (`s01-02`). Bài này hỏi liên kết còn cho những điểm xếp hạng nào khác (`s01-05`). Lý do là có ba trường hợp mà một điểm chung không xử lý được:
- người tìm "jaguar" về xe cần trang về xe lên trước, nhưng lưu mỗi người một véc-tơ thì tốn $8\cdot10^{18}$ byte (`s01-06`, `s01-07`);
- một bình luận trên C cùng hai trang tự dựng đưa Y lên đầu, gấp 3 lần A (`s01-08`, `s01-09`);
- trang danh mục cần một điểm riêng cho vai trò dẫn đường (`s01-10`, `s01-11`).

Bản đồ ở `s01-04` cho tôi thấy đường đi: hai bài toán đầu giải bằng "đổi nơi dịch chuyển", bài thứ ba bằng "tách hai điểm"; TrustRank "dùng lại" PageRank theo chủ đề. Mạch kết bằng bảng hệ thống thật ở `s01-12`.

Hai chỗ trong phần ý đồ tôi **không rút ra được từ trang chiếu**:
- (`s01-02`) Trang không nói số hạng nào sẽ bị đổi trong bài này. Tôi phải tự ghép chú thích "(2) dịch chuyển đều" với nhãn "đổi nơi dịch chuyển" trên bản đồ hai trang sau.
- (`s01-09`, `s01-04`) Tôi không biết "đổi nơi dịch chuyển" chống cụm thao túng ra sao. Tôi đoán là dịch chuyển về tập $T$ của `s01-08`. Nhưng không trang nào cho thấy cụm đang hưởng phần dịch chuyển rơi vào Y, P₁, P₂, nên tôi không thấy vì sao đổi nơi dịch chuyển lại làm cụm mất lợi thế.

Ngoài ra, ba câu hỏi con mà bảng mạch giao cho mạch 1 (điểm theo chủ đề, điểm chống rác, hai điểm mỗi trang) không có trên mặt trang nào. Tôi chỉ đoán ra từ ba cột của bản đồ (`s01-05`).

### 2. Các phương pháp xuất hiện

**PageRank của Bài 03 (`s01-02`)**
- Ý tưởng: điểm của trang là điểm cố định của $F$. Một phần điểm đi theo liên kết, một phần chia đều cho mọi trang.
- Từng bước: mỗi vòng, lấy điểm cũ, chuyển phần $\beta$ theo liên kết, cộng phần dịch chuyển đều; lặp cho tới khi không đổi. Chữ "mỗi vòng" và "điểm cố định" đủ để tôi kể lại.
- Phần còn thiếu, chấp nhận được vì đây là nhắc lại: con số $4n+\ell$ đếm những phép toán nào.

**Cách làm thô của bài toán theo chủ đề: lưu mỗi người một véc-tơ (`s01-06`)**
- Ý tưởng: mỗi người giữ sẵn một véc-tơ riêng.
- Vì sao hỏng: $10^9$ người nhân $8n$ byte ra $8\cdot10^{18}$ byte.
- Chỗ chưa trọn: tôi không biết $8\cdot10^{18}$ byte là lớn tới mức nào. Trang không so với một đại lượng quen thuộc, chẳng hạn một véc-tơ PageRank chung chỉ 8 GB. Trang ghi "véc-tơ $8n$ byte", không ghi "véc-tơ điểm". Trang cũng không nói kết luận "vậy phải tính theo yêu cầu". Một phần **không rút ra được (`s01-06`)**.

**PageRank theo chủ đề, xem trước (`s01-07`)**
- Ý tưởng, đọc từ tiêu đề và chú thích (2) của `s01-02`: dịch chuyển về B, D thay vì về mọi trang.
- Kết quả: B, D lên 0,281 và vượt C (0,181); đường nét đứt cho thấy trước đó B, C, D cùng 0,226.
- Vì sao A vẫn cao: nhãn "B trỏ tới A" trả lời được.
- Khác PageRank ở đâu: chỉ khác nơi dịch chuyển tới.
- **Không rút ra được (`s01-07`)**:
  - Nhóm cột phải ghi "cần có" nhưng mang số chính xác tới ba chữ số. Tôi không biết ai đặt ra các số ấy: người dùng muốn thế, hay một phép tính chưa học cho ra.
  - Vì sao C giảm, trong khi D (thuộc S) vẫn trỏ tới C.

**Cụm thao túng (`s01-08`, `s01-09`)**
- Ý tưởng: người dựng rác có một trang đích và các trang hỗ trợ trỏ qua lại với nó, rồi xin một liên kết từ trang tác động được.
- Từng bước, đọc qua ba lượt bấm:
  - Y nhận nửa điểm của C, vì C có hai liên kết ra (nhãn "½");
  - Y nhận toàn bộ điểm của P₁, P₂ (nhãn "toàn bộ");
  - P₁, P₂ lại nhận điểm từ Y (lớp 3 "điểm quay về Y").
- Vì sao Y thắng: điểm đi vòng trong cụm mà không thoát ra ngoài.
- **Không rút ra được (`s01-09`)**: phần điểm thêm của cụm đến từ đâu. Nếu điểm chỉ đi vòng thì vòng không tự sinh ra điểm. Thật ra mỗi vòng ba trang Y, P₁, P₂ đều hứng phần dịch chuyển $1/35$, và phần của P₁, P₂ dồn về Y. Hình không cho thấy điều này. Đây cũng là chỗ nối sang TrustRank.

**Bài toán phát hiện liên kết rác (`s01-08`)**
- Đầu vào là một tập nhỏ $T$ trang tốt đã kiểm; trên hình, $T$ nằm trong vùng "không tác động".
- Phương pháp mới chỉ có tên trên bản đồ (TrustRank, Khối lượng rác). Ở mạch mở đầu như vậy là đúng.
- **Không rút ra được (`s01-08`)**: mũi tên nào trên hình là "liên kết rác". Thuật ngữ nằm ở dòng Đầu ra, còn mũi tên đậm không có nhãn.

**HITS, một vòng (`s01-10`, `s01-11`)**
- Ý tưởng: mỗi trang có hai điểm. Trang trung tâm trỏ tới trang uy tín; trang uy tín được trang trung tâm trỏ tới.
- Từng bước, đọc theo ba hàng bảng:
  - mọi trang bắt đầu với điểm trung tâm 1;
  - uy tín của một trang là tổng điểm trung tâm của các trang trỏ vào, ở vòng này đúng bằng số liên kết vào;
  - trung tâm của một trang là tổng uy tín của các trang nó trỏ tới, nên A được 2 + 2 + 2 = 6;
  - nhãn "lượt đầu" cho biết còn lặp tiếp.
- Vì sao giải được bài toán: tách được "dẫn tới trang tốt" khỏi "là trang tốt".
- Khác PageRank ở đâu: hai số thay vì một, và mỗi vòng duyệt liên kết hai lần, theo hai chiều.
- **Không rút ra được (`s01-10`)**: "đồ thị con của truy vấn" gồm những trang nào. Lỗi nhỏ: `s01-10` gọi bước lặp là "vòng", còn `s01-11` ghi "lượt đầu". Tôi không chắc hai chữ này cùng chỉ một thứ.

### 3. Các công thức chính

- **$F(r)=\beta\bar Mr+(1-\beta)u$ (`s01-02`)**: kể lại được. Số hạng (1) chuyển phần $\beta=4/5$ điểm theo liên kết. Số hạng (2) chia đều phần còn lại cho mọi trang. Tổng hai phần là điểm mới; $r^*$ là điểm không đổi khi đưa qua $F$. Thiếu một ý: số hạng (2) là thứ bài này sẽ thay.
- **$10^9\cdot8n=8\cdot10^{18}$ byte (`s01-06`)**: kể lại được: số người × 8 byte mỗi điểm × số trang. Thiếu mốc so sánh để thấy con số này quá lớn.
- **$r^*_{\mathrm Y}=\tfrac45(\tfrac12r^*_{\mathrm C}+r^*_{\mathrm P_1}+r^*_{\mathrm P_2})+\tfrac15\cdot\tfrac17$ (`s01-09`)**: phần lớn kể lại được.
  - $\tfrac45$ là phần đi theo liên kết.
  - $\tfrac12r^*_{\mathrm C}$ là nửa điểm của C, khớp với cạnh "½".
  - $r^*_{\mathrm P_1}+r^*_{\mathrm P_2}$ là P₁, P₂ trả toàn bộ điểm.
  - $\tfrac1{35}$ là phần dịch chuyển $(1-\beta)/n$.

  Có hai chỗ **không rút ra được (`s01-09`)**:
  - Dòng thế số dùng $\tfrac{19}{203}$, $\tfrac{31}{203}$, còn hình ghi 0,094 và 0,153. Tôi phải tự chia để thấy đó là cùng một số.
  - Trang không nói đây là phép **kiểm** điểm cố định: thế điểm có sẵn vào vế phải và ra lại đúng điểm của Y. Đọc như một phép tính thì tôi hỏi ngay: chưa biết Y thì làm sao đã biết điểm của C và P₁.
- **Hai hàng HITS (`s01-11`)**: kể lại được đủ, nhờ hàng "trung tâm ban đầu".

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Luận điểm "đổi nơi dịch chuyển hoặc tách hai vai trò" | `s01-01` | Đã làm, tốt | Đúng bản đề xuất, 19 âm tiết. |
| $F$ hiển thị có nhãn số hạng | `s01-02` | Đã làm, tốt | Dùng (1), (2) và dòng chú thích thay cho chữ Việt trong `\text{}`, hợp quy tắc. |
| Dòng nối luận điểm với số hạng (2) | `s01-02` | **Chưa làm** | Chỉ có ở mục Chức năng, không có trên mặt trang. |
| Bỏ $m$, $k$ khỏi dòng Ký hiệu | `s01-02` | Đã làm | Có thêm $d_j$, $\delta(r)$; trang lên 39/40. |
| Sơ đồ cấu trúc chương | `s01-04` | Đã làm, **rất tốt** | Đặt ở `s01-04` thay cho `s01-05`. Có tọa độ, chừa chỗ cho lớp trả lời ở mạch 7 và tính cả cỡ chữ. Đây là cải thiện lớn nhất của bản này. |
| Rút câu hỏi trung tâm, thêm quy mô | `s01-05` | Không làm, có lý do (#17) | Hợp lý: giữ đúng câu của ghi chú. Nhưng trang giờ chỉ còn một câu (xem góp ý). |
| S là tập trang; "trang S trỏ tới" | `s01-06` | Đã làm, tốt | "S: trang về xe" gỡ được chỗ nhầm. |
| "véc-tơ điểm", đo lại số đếm | `s01-06` | Một phần | Số đếm đã đo (39). Vẫn ghi "véc-tơ $8n$ byte". |
| Hai nhóm cột, đường 0,226, nhãn "B trỏ tới A" | `s01-07` | Đã làm, tốt | Nhãn "tính ở mạch 2" bị bỏ có chủ ý (#19), nên nhãn "cần có" giờ gây hiểu sai. |
| Đầu vào $T$, giới hạn, ví dụ mỗi vùng, đỉnh $T$, tiếng Anh | `s01-08` | Đã làm, tốt | Đầu ra theo ghi chú nhưng bỏ vế "thứ tự rà soát". |
| Ba dải nền, ba lượt bấm, thanh điểm, cạnh "½"/"toàn bộ", vòng quanh cụm | `s01-09` | Đã làm, tốt | Nhãn dưới số hạng là tên cạnh và $(1-\beta)/n$, rõ. |
| Nhãn "kiểm điểm cố định" | `s01-09` | **Chưa làm** | Xem mục "Những chỗ cần sửa trước hết", điểm 1. |
| Câu so với PageRank, Đầu vào, hai danh mục, nhãn qua lại | `s01-10` | Đã làm, tốt | Có thêm dòng giới hạn "duyệt hai lần". |
| Hàng khởi đầu, mỗi hàng một lượt bấm, lớp chồng, nhãn "lượt đầu" | `s01-11` | Đã làm, tốt | Đổi "lượt đầu" thành "vòng 1" (xem góp ý). |
| Cột vai trò, bỏ NetworkX và tên thuật toán chưa học, thêm Google | `s01-12` | Đã làm | Chữ trong cột vai trò của hàng Google chưa nói hệ thống làm gì. |
| Ghi việc gom ứng dụng là quyết định có chủ ý | mục 0.7, mục 12 | Đã làm | |
| Cập nhật câu về fragment | phần dẫn của mạch, mục 2 | Đã làm | |

Tóm lại: khoảng 85 % đề xuất đã vào storyboard, phần lớn làm đúng tinh thần. Còn hai đề xuất chưa làm, đúng ở hai chỗ "nối" quan trọng: nối $F$ với luận điểm (`s01-02`) và nói rõ dòng thế số là phép kiểm (`s01-09`).

---

## Những chỗ cần sửa trước hết

Xếp theo mức ảnh hưởng tới việc sinh viên tự kể lại được.

1. **`s01-09`: hoàn tất ví dụ chính của mạch.**
   - **Thêm dòng "Kiểm hàng Y của $r^*=F(r^*)$:"** ngay trước công thức, cùng lượt bấm 2. Khoảng 5 đơn vị, trang lên khoảng 25/30.
   - **Lớp 2: ghi phân số cạnh ba đỉnh nguồn**: "19/203" cạnh C, "31/203" cạnh P₁ và P₂. Sinh viên thấy được số nào trên hình chạy theo cạnh tô đậm vào chỗ nào trong công thức. Nhãn ≤ 5 âm tiết nên không tính vào số đếm.
   - **Lớp 3: thêm ba mũi tên dịch chuyển ngắn**, nét chấm, từ mép trên hình vào Y, P₁, P₂. Mỗi mũi tên ghi "1/35"; nhãn chung "dịch chuyển vào cụm". Giữ mũi tên vòng "điểm quay về Y". Sinh viên sẽ kể được: cụm chiếm 3 trong 7 trang nên hứng 3/7 phần dịch chuyển, rồi dồn hết về Y. Từ đó họ tự đoán được vì sao dịch chuyển về $T$ (`s01-08`) làm cụm mất nguồn điểm này. Đó chính là nhãn "đổi nơi dịch chuyển" của cột giữa trên bản đồ `s01-04`. Hình này khớp với `cum-ba-nguon-slide.svg` của `s04-01`.
   - **Ghi bố cục.** Công thức hai dòng có ba ngoặc nhọn ở dòng trên cần gần trọn chiều ngang. Đề xuất đặt hình ở nửa trên, chiếm trọn chiều ngang: ba dải nền xếp trái sang phải, cao khoảng 280 px. Câu hỏi, lời giải và công thức đặt ở nửa dưới. Không đặt hình và công thức cạnh nhau.
   - **Ghi `data-fragment-index`** cho từng cặp gồm chữ hay công thức và lớp hình chồng. Nếu không, trang sẽ có 5 lượt bấm chứ không phải 3: lượt 1 và lượt 2 mỗi lượt có hai phần tử, lượt 3 chỉ có lớp hình.

2. **`s01-02`: đưa câu "bài này đổi (2)" lên mặt trang.**
   - Chú thích: "(1) theo liên kết, giữ nguyên; (2) dịch chuyển đều, bài này đổi." Thêm 5 đơn vị.
   - Bù chữ: bỏ "$\delta(r)$ tổng điểm nút cụt" khỏi dòng Ký hiệu, bớt 5 đơn vị, giữ ở 39/40. $\delta$ chỉ cần ở `s02-01`, nơi số hạng bù nút cụt có nhãn riêng. Sửa dòng tương ứng ở mục 3 của storyboard chung.

3. **`s01-07`: đổi nhãn "cần có" của nhóm cột phải thành "dịch chuyển về S = {B, D}".**
   - Lý do: tiêu đề trang đã nói điều này, nên nhãn mới không lộ thêm gì. Nhãn mới cho biết các số là kết quả của một cách tính, không phải mong muốn. Ý "cần có" đã nằm ở dòng chữ "Người quan tâm B, D cần B, D vượt C."
   - Thêm nhãn "ngoài S" phía trên cột A và cột C của nhóm phải. Sinh viên thấy cả hai trang mất phần dịch chuyển, và A giữ được điểm nhờ "B trỏ tới A".
   - Ghi chú diễn giả nói thêm: A còn nhận trọn điểm của C.

4. **`s01-05`: đặt ba câu hỏi con lên mặt trang.** Bảng mạch giao cho mạch 1 việc "đặt ba câu hỏi con", nhưng không trang nào làm việc đó. Dưới hộp câu hỏi, thêm ba dòng:
   - "Điểm theo sở thích từng người?"
   - "Điểm cụm tự dựng không nâng được?"
   - "Hai điểm cho mỗi trang?"

   Trang lên khoảng 37/40. Ba dòng này ứng với ba cột của bản đồ và là ba câu mà `s07-03` sẽ trả lời.

5. **`s01-08`: gắn thuật ngữ vào hình và trả lại vế "thứ tự rà soát".**
   - Mũi tên đậm mang nhãn "liên kết rác (link spam)", 5 âm tiết, không tính số đếm.
   - Dòng Đầu ra: "**Đầu ra:** điểm cụm không nâng được, kèm thứ tự rà soát." Khoảng 11 đơn vị so với 12 hiện nay, nên trang vẫn ≤ 30.
   - Tiêu đề hiện là "tìm trang có điểm nhờ liên kết rác", nghiêng về đầu ra của khối lượng rác. Dòng Đầu ra lại nói một điểm bền vững. Đề xuất tiêu đề "Bài toán: liên kết rác và cụm thao túng", trùng tên §1.2 của ghi chú.

---

## Kiểm trình tự NT-DSFA-14

Mạch 1 gánh bước 1–3 (bài toán, ví dụ, ứng dụng) cho ba bài toán. Bước 4–9 nằm ở mạch 2–6; bản đồ `s01-04` thể hiện đúng cách chia này.

| Bài toán | Bước 1 (đầu vào, đầu ra, giới hạn) | Bước 2 (ví dụ) | Bước 3 (ứng dụng) |
|---|---|---|---|
| Theo chủ đề | `s01-06`: đủ ba phần. Đầu vào thiếu đồ thị và $\beta$; giới hạn chỉ nói bộ nhớ, thiếu "mỗi véc-tơ một lần lặp trên cả đồ thị" | `s01-07`: đúng chỗ. Nhưng trang đưa trước ý tưởng (tiêu đề) và kết quả thuật toán chính (nhóm cột phải) | `s01-12`, cách ví dụ năm trang |
| Liên kết rác | `s01-08`: đủ ba phần. Đầu ra thiếu "thứ tự rà soát" | `s01-09`: đúng chỗ. Ví dụ đồng thời là cách làm thô thất bại (PageRank đều), tốt | `s01-12`, cách ví dụ ba trang |
| Hai vai trò | `s01-10`: đủ ba phần | `s01-11`: đưa trước một vòng của thuật toán chính (bước 6), đã có nhãn "lượt đầu" | `s01-12`, ngay sau ví dụ |

**Các chỗ lệch trình tự:**

1. **Bước 3 gom ở cuối mạch** (`s01-12`).
   - Lệch so với thứ tự "bài toán → ví dụ → ứng dụng" của bài toán 1 và 2. Mỗi bài toán vẫn có đúng một ứng dụng, đạt yêu cầu "nêu một lần".
   - Quyết định đã ghi ở mục 0.7 và mục 12 (T8). Tôi chấp nhận, vì tách thành ba trang ứng dụng thì vượt trần.
2. **Bước 2 lấn sang bước 5–6** ở `s01-07` và `s01-11`.
   - `s01-11` đã ghi "lượt đầu", và mạch 6 nối thẳng từ số 6 sang dãy 6, 29, 139: chấp nhận được.
   - `s01-07` vẫn lệch, vì nhãn "cần có" giấu việc các số là đầu ra của thuật toán. Sửa theo điểm 3 của mục trên thì lệch thành "xem trước có ghi rõ", chấp nhận được.
3. **Bước 10 (bài tập cuối mạch) không có.** Mục 0.10 của storyboard chung chỉ liệt kê bài tập cho mạch 2–6 và không ghi lý do miễn cho mạch 1. Đề xuất ghi miễn trừ ở mục 12: mạch giới thiệu chỉ gánh bước 1–3; ba câu hỏi tự kiểm tra cuối §1 đưa vào ghi chú diễn giả của `s01-09` và `s01-11`. Tôi **không đề xuất thêm trang** (xem Ngân sách trang).
4. **Bước 1 thiếu một phần nhỏ** ở `s01-06` (đồ thị, $\beta$, chi phí thời gian) và `s01-08` (thứ tự rà soát). Phần của `s01-08` sửa được không tốn chữ (điểm 5 ở trên). Phần của `s01-06` không còn chỗ (39/40); chấp nhận được, vì `s01-02` đã ghi chi phí mỗi vòng.
5. **Thuật toán phụ và cải tiến:** mạch 1 không có. Trên bản đồ, hàng "cải tiến" ứng đúng với mạch 3 và mạch 5. Không có lệch nào trong phạm vi mạch này.

---

## Góp ý theo trang (ngoài các điểm ở mục "Những chỗ cần sửa trước hết")

### `s01-04` — Nội dung
- Bìa ghi "tách hai **vai trò**", bản đồ ghi "tách hai **điểm**". Nên dùng một chữ: "tách hai vai trò" (4 âm tiết).
- Cột trái rộng 40 % (khoảng 510 px) chứa tám mục; mục 2, 4, 6 xuống hai dòng, cộng dòng "Đọc trước" là khoảng 12–13 dòng. Cần chụp thử ở 1280 × 720 để chắc không tràn. Nếu tràn, đổi tỷ lệ cột thành 45/55; hình vẫn đạt chữ ≥ 22 px nếu nâng cỡ chữ viewBox lên khoảng 32.

### `s01-06` — Bài toán theo chủ đề
- Tiêu đề "xếp hạng theo **sở thích của người dùng**" khác tên ô trên bản đồ và tên mạch 2 ("**theo chủ đề**"). Sinh viên sẽ hỏi đây có phải hai bài toán khác nhau không. Đề xuất tiêu đề "Bài toán: xếp hạng theo chủ đề". Câu "jaguar" đã nói chuyện sở thích.
- Đưa mốc so sánh vào công thức hiển thị (công thức hiển thị không tính số đếm):
  $$10^9\cdot8n=10^9\cdot\underbrace{8\cdot10^9}_{8\ \text{GB}}=8\cdot10^{18}\ \text{byte}\qquad(n=10^9)$$
  Ngoặc "8 GB" cho thấy mỗi người tốn cả một véc-tơ PageRank chung. Tiện thể đổi dòng dẫn thành "Mỗi người một véc-tơ điểm:", bớt khoảng 3 đơn vị.
- Không bắt buộc: nếu dùng chỗ vừa bớt được, thêm "(xe hay báo đốm?)" sau "jaguar". Sinh viên Việt Nam không phải ai cũng biết "jaguar" có hai nghĩa, mà sự mơ hồ đó là lý do một thứ tự chung không đủ. Cần đo lại với `deck_lint.py`, vì trang đang ở 39/40.

### `s01-10` — Bài toán hai vai trò
- "Đầu vào: đồ thị con của truy vấn" khó hiểu khi đọc lần đầu. Đề xuất "**Đầu vào:** các trang liên quan tới một truy vấn." Trang lên khoảng 30/30; cần đo lại.

### `s01-11` — Ví dụ năm trang
- Đổi nhãn hình "lượt đầu" thành "vòng 1". Ghi chú và `s01-10` dùng "vòng" cho một bước lặp; "lượt" là tên hai lượt duyệt trong một vòng (LƯỢT-UY-TÍN, LƯỢT-TRUNG-TÂM ở mạch 6); trong storyboard, "lượt" còn dùng cho lượt bấm.
- Đầu hàng bảng gọi theo hai lượt và nói rõ phép cộng:
  - "lượt uy tín: cộng trung tâm trỏ vào"
  - "lượt trung tâm: cộng uy tín trang mình trỏ"

  Hai hàng này nối với dòng "Mỗi vòng duyệt liên kết hai lần" của `s01-10` và với tên thủ tục ở `s06-04`. Trang lên khoảng 27/30.
- Ghi `data-fragment-index` cho từng cặp gồm hàng bảng và lớp hình, để trang đúng 3 lượt bấm.

### `s01-12` — Ứng dụng
Cột "Vai trò" phải nói hệ thống làm gì với phép xếp hạng. Bản nháp, tổng khoảng 39/40, cần đo lại:
- theo chủ đề | Pinterest Pixie | gợi ý ghim gần truy vấn (giữ nguyên);
- liên kết rác | Google Search | **nhãn riêng cho liên kết bình luận**. Theo ghi chú, Google đề nghị gắn `ugc` cho liên kết trong nội dung người dùng tạo; trên trang không ghi định danh mã. Hàng này nối thẳng với "bình luận trên C" của `s01-09`. Cụm "chính sách liên kết rác" hiện nay chỉ nói Google có chính sách, không nói chính sách làm gì;
- hai vai trò | Twitter WTF | **gợi ý tài khoản uy tín**. Ghi chú diễn giả nói rõ WTF dùng SALSA, một thuật toán cùng họ với HITS: tài khoản bên được theo dõi đóng vai uy tín.

---

## Ngân sách trang

- **Không thêm trang nào.** Mạch 1 giữ 12 trang; phần giảng giữ 71/72.
- Mọi đề xuất là sửa tại chỗ:
  - chữ: `s01-02`, `s01-05`, `s01-06`, `s01-08`, `s01-10`, `s01-11`, `s01-12`;
  - nhãn và lớp hình: `s01-07`, `s01-08`, `s01-09`, `s01-11`;
  - bố cục: `s01-04`, `s01-09`.
- Bài tập cuối mạch 1 đi vào ghi chú diễn giả, không chiếm trang. Nếu tác giả muốn có trang bài tập riêng, phải gộp `s01-07` vào `s01-06`. Tôi không khuyến nghị, vì `s01-06` đã ở 39/40 và không còn chỗ cho hình.

## Lỗi nhất quán phụ

- **Mạch 1 thiếu trường "Ghi chú diễn giả (tóm tắt)"** mà đầu mục 6 của storyboard chung yêu cầu cho mỗi trang. Nhiều quyết định lại đẩy nội dung xuống ghi chú diễn giả:
  - câu trả lời từng phần của `s01-05`;
  - nguồn của ba hệ thống, AltaVista và Yahoo! ở `s01-12`;
  - "C về 0 sau khi lặp" ở `s01-11`;
  - ba câu hỏi tự kiểm tra.

  Cần ghi tóm tắt để người dựng deck không bỏ sót.
- `s01-02`: mục Chức năng nói "số hạng (2) là chỗ bài này đổi", nhưng mặt trang không nói.
- `s01-09`, `s01-11`: dòng "Fragment: 3" không khớp số phần tử fragment (chữ cộng lớp hình), nếu không ghi `data-fragment-index`.
- Tên bài toán 1 lệch giữa `s01-06` ("sở thích của người dùng") và `s01-04` ("Theo chủ đề"). Động từ của luận điểm lệch giữa bìa ("tách hai vai trò") và bản đồ ("tách hai điểm").
- "lượt" mang ba nghĩa: lượt bấm, vòng lặp ("lượt đầu"), lượt duyệt (LƯỢT-UY-TÍN).
- `s01-12` ghi mục tiêu 6 ("chọn phương pháp theo đầu ra"), và Việc của sinh viên nói "nối mỗi hệ thống với … đầu ra nó dùng". Nhưng bảng không có đầu ra nào. Nên bỏ ý "đầu ra" khỏi Việc của sinh viên, hoặc để cột Vai trò nhắc loại điểm.
- Nếu nhận đề xuất bỏ $\delta(r)$ ở `s01-02`, sửa câu cuối mục 3 của storyboard chung ("$d_j$ và $\delta(r)$ có ở dòng Ký hiệu của `s01-02`").

---

## Chấm điểm

Bản này tiến rõ so với lần trước. Bản đồ chương, ba dải nền, các lớp hình hiện theo lượt bấm và hàng khởi đầu của HITS giúp sinh viên kể lại được phần lớn mạch. Tôi vẫn ghi "không rút ra được" ở các chỗ sau:
- `s01-02`: số hạng nào bài này đổi;
- `s01-09`: nguồn điểm thêm của cụm, và dòng thế số là phép kiểm;
- `s01-07`: nhãn "cần có";
- `s01-05`: ba câu hỏi con.

Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được từ 9 trở lên. Ý 3 chưa trọn (phân số và số thập phân lệch nhau, phép kiểm không được gọi tên), nên "Liên kết ví dụ–toán" cũng dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |

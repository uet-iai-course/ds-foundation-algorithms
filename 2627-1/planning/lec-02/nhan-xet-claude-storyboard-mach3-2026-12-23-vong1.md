# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Gộp cục bộ: hàm Combine và trạng thái gộp", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `8bf00e8` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Gộp cục bộ: hàm Combine và trạng thái gộp", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 3: Gộp cục bộ, hàm Combine và trạng thái gộp (`lec02-s03-00` … `s03-09`)

## 1. Kể lại như sinh viên

*Phần này chỉ dựa vào mục "Mặt trang" và hình dự kiến. Ghi chú diễn giả coi như không có.*

### 1.1 Ý đồ của mạch

Ở mạch trước, đếm từ gửi qua mạng một cặp (từ, 1) cho mỗi lần một từ xuất hiện. Mạch này cho tác vụ Map gộp trước các cặp cùng khóa (hàm Combine), để gửi ít cặp hơn mà kết quả vẫn như cũ. Sau đó mạch chỉ ra rằng nếu Combine gửi trung bình cục bộ thì trung bình cộng bị sai (ra 6 thay cho 5). Cách sửa là gửi cặp (tổng, số lượng).

Những chỗ không kể lại được:
- **Vì sao phải giảm lượng truyền, bằng con số:** không rút ra được từ trang chiếu (`s03-00`, `s03-01`). Storyboard ghi `s03-01` có "giới hạn kế thừa một dòng có số", nhưng mặt trang không có dòng đó. Lead của `s03-00` là một câu mục tiêu, không có số.
- **Bài toán trung bình cộng từ đâu ra:** không rút ra được từ trang chiếu (`s03-06`). Trang không nêu đầu vào, đầu ra, cũng không có $\mu=\frac{1}{n}\sum a_i$. $\kappa_0$ xuất hiện mà không có lời giải thích.
- **"Trạng thái gộp" trong tên mạch nghĩa là gì:** không rút ra được từ trang chiếu (`s03-00`, `s03-07`). Mặt trang chỉ có một trường hợp riêng (tổng–số lượng), không có khái niệm chung.

### 1.2 Các phương pháp, thuật toán

**(a) Hàm Combine, thủ tục CHẠY-MAP-CÓ-COMBINE (`s03-01` … `s03-05`)**
- *Ý tưởng:* gộp các cặp cùng khóa ngay trong tác vụ Map, trước khi gửi.
- *Từng bước:*
  - chạy Map như cũ, được dãy cặp của tác vụ;
  - với mỗi khóa, gom các giá trị của nó trong tác vụ thành một danh sách;
  - gọi COMBINE một lần cho mỗi khóa;
  - gửi đi các cặp mà COMBINE phát.

  Trên hai văn bản: tác vụ 1 gửi (mèo,2) (chó,1), tác vụ 2 gửi nguyên hai cặp, tổng còn 4 cặp thay cho 5.
- *Vì sao giải được:* số cặp gửi đi giảm, nằm giữa "số khóa phân biệt của từng tác vụ" và "mọi cặp Map phát".
- *Vì sao kết quả không đổi:* chỉ kể được "tổng gộp của các giá trị chờ gửi giữ nguyên". Còn hai chỗ hổng:
  - **$\phi$ là gì, "Reduce là $\phi(\bigoplus L)$" nghĩa là gì:** không rút ra được từ trang chiếu (`s03-04`).
  - **Vì sao chứng minh xét "mỗi lần thay một phần $L$" trong khi mã giả gọi COMBINE đúng một lần mỗi khóa:** không rút ra được từ trang chiếu (`s03-01`, `s03-04`). Ý "hệ thống có thể gọi Combine không lần, một hay nhiều lần" chỉ nằm ở ghi chú diễn giả `s03-05`.
- *Khác cách trước:* có thêm một bước giữa Map và gửi. Câu "COMBINE chỉ thấy cặp của tác vụ mình, nên hai cặp (chó,1) vẫn gặp nhau ở Reduce" phải tự suy từ hàng Reduce của bảng `s03-03`; không trang nào nói thẳng. Dòng "đếm từ dùng REDUCE-CỘNG" ở `s03-02` đọc như nói về Reduce, chưa thấy ngay rằng *COMBINE chính là* REDUCE-CỘNG.

**(b) Combine gửi trung bình cục bộ, cách sai (`s03-06`)**
- *Ý tưởng:* dùng luôn Reduce "lấy trung bình" làm Combine.
- *Từng bước:* tác vụ 1 gửi 3, tác vụ 2 gửi 9, Reduce lấy trung bình được 6, trong khi đúng là 5.
- *Vì sao sai:* "3 thay cho hai số nhưng bị tính như một số" chỉ ngầm trong dòng "Trực quan. Trạng thái mang số lượng" (`s03-07`). **Cách này vi phạm giả thiết nào của tính đúng ở `s03-04`:** không rút ra được từ trang chiếu (`s03-07`).

**(c) Trạng thái tổng–số lượng: MAP-TRẠNG-THÁI, COMBINE-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH (`s03-07` … `s03-09`)**
- *Ý tưởng:* gửi cặp (tổng, số lượng) thay cho trung bình; phép chia để đến Reduce mới làm.
- *Từng bước:*
  - Map biến mỗi số $a$ thành $(a,1)$;
  - Combine cộng tổng với tổng, số lượng với số lượng: (6,2) và (9,1);
  - Reduce cộng tiếp được (15,3), rồi chia ra 5.
- *Vì sao đúng:* trang chỉ nói "gộp được hai nhóm rời nhau". Câu nối "cộng từng thành phần là phép kết hợp, giao hoán, nên thỏa giả thiết của tính đúng Combine" không rút ra được từ trang chiếu (`s03-07`, `s03-08`). **Vì sao Map phát $(a_i,1)$ mà không phát $a_i$:** không rút ra được từ trang chiếu (`s03-08`).
- *Khác cách (b):* giá trị trung gian là một cặp chứ không phải một số, và phép chia dời về Reduce.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại được | Không rút ra được |
|---|---|---|
| Bất biến $\bigoplus M_\kappa=\bigoplus L_\kappa$ (`s03-04`) | $M_\kappa$: giá trị chờ gửi; gộp chúng ra cùng kết quả với gộp cả danh sách gốc | $L_\kappa$ không được nhắc lại; $\phi$ chưa định nghĩa. $M_\kappa$ ở `s03-02` là danh sách *trong một tác vụ*, ở `s03-04` lại là *mọi tác vụ*: cùng ký hiệu, hai nghĩa. Không có dòng thay số. |
| $\sum_p\lvert\mathcal K(Z_p)\rvert\le H\le\lvert Z\rvert$ (`s03-05`) | (1) số khóa phân biệt ở từng tác vụ; (2) mọi cặp Map phát; $H$ nằm giữa; hai văn bản: $4\le H\le5$ | Vì sao mỗi khóa ở mỗi tác vụ còn ít nhất một cặp; trường hợp nào đạt 4 (gọi một lần mỗi khóa), trường hợp nào đạt 5 (không gọi). |
| $(s,c)\oplus(s',c')=(s+s',c+c')$, $\phi(s,c)=s/c$ (`s03-07`) | đủ: $s$ cộng dồn tổng, $c$ cộng dồn số phần tử, $\phi$ chia một lần ở cuối; $(6,2)\oplus(9,1)=(15,3)$, $\phi=5$ | Không thiếu gì. |
| $H\le m$ (`s03-08`) | mỗi tác vụ Map gửi một cặp | Phải biết mọi số dùng chung một khóa $\kappa_0$, mà điều này chưa nói ở đâu. Không so với $H=n$ khi không có Combine. |

**Tóm lại:** sinh viên kể lại được *cách chạy* của cả hai thuật toán nhờ hai bảng chạy tay. Họ chưa kể được *vì sao đúng* và *vì sao trung bình hỏng*. Cần sửa trước hết ba trang: `s03-04` (tính đúng), `s03-06` (bài toán trung bình) và `s03-07`/`s03-08` (câu nối tới giả thiết, lý do Map phát $(a_i,1)$).

---

## 2. Kiểm trình tự NT-DSFA-14

| Bước | Lượt (a): Combine | Lượt (b): trạng thái tổng–số lượng | Lệch |
|---|---|---|---|
| Bài toán | kế thừa đếm từ, đúng | **trung bình cộng là bài toán mới, chưa phát biểu** (`s03-06`) | **Lệch:** mặt trang thiếu đầu vào, đầu ra, $\mu$, $\kappa_0$. Không cần thêm trang ứng dụng, vì trung bình chỉ là ví dụ của trạng thái gộp và ứng dụng đã nêu một lần ở mạch 1. |
| Giới hạn mở vòng | `s03-01` ghi có dòng số nhưng mặt trang không có | `s03-06` (câu hỏi), đúng | **Lệch NT13** ở `s03-01`. |
| Tính chất làm nền cho ý tưởng | "gộp theo nhóm bất kỳ cho cùng kết quả" (mạch 2) không được nhắc | "cộng từng thành phần thì kết hợp, giao hoán" không có trên mặt trang | Lệch nhẹ: ý tưởng xuất hiện mà không có lý do vì sao được phép. |
| Ý tưởng | `s03-01`, đúng | `s03-07`, đúng | `s03-07` đưa trước chính các số của chạy tay `s03-09`: (6,2), (9,1), (15,3), 5. |
| Mã giả có hàm con, gọi lại | `s03-02`, đúng (gọi CHẠY-MAP) | **`s03-08` thiếu thủ tục gọi:** không có dòng nào gọi CÔNG-VIỆC-MAPREDUCE với CHẠY-MAP-CÓ-COMBINE và COMBINE-TRẠNG-THÁI | **Lệch** yêu cầu "hàm con có tên, gọi lại". |
| Chạy tay ngay sau, fragment | `s03-03`, đúng | `s03-09`, đúng | Đúng thứ tự. |
| Cài đặt | ghi chú diễn giả `s03-05` | ghi chú diễn giả `s03-08` | Vòng rút gọn không bắt buộc bước cài đặt, nên đúng. Riêng ý "hệ thống gọi Combine 0, 1 hay nhiều lần" là **giả thiết của tính đúng**, phải lên mặt trang. |
| Đánh giá | tính đúng `s03-04`; lượng truyền `s03-05` | $H\le m$ ở `s03-08`, đứng *trước* chạy tay; tính đúng chỉ ở ghi chú diễn giả | Lệch nhẹ: thiếu thời gian (số phép cộng ở Map), bộ nhớ (từ điển theo khóa trong tác vụ), trường hợp tốt nhất và xấu nhất. Lượt (b) thiếu "không Combine: $H=n$" và "$n-1$ phép $\oplus$, một phép chia". |
| Bài tập cuối mạch | — | — | **Lệch bước 10:** mạch 3 không có trang bài tập. |

---

## 3. Góp ý theo trang

### `s03-00`: lead đặt câu hỏi thay cho câu mục tiêu
Lead hiện tại là mục tiêu học tập, chưa có vấn đề. Đề xuất (khoảng 18 âm tiết): "Gộp trước ở tác vụ Map để gửi ít cặp hơn: khi nào kết quả không đổi?" Câu này dẫn được cả hai nửa: đếm từ thì đúng, trung bình thì hỏng.

### `s03-01`: thêm giới hạn có số và lý do được phép
- **Vấn đề:**
  - thiếu dòng giới hạn kế thừa;
  - hình dùng "the", "a" trong khi cả bài dùng mèo/chó;
  - không có số đếm trước và sau;
  - không nói vì sao được phép gộp trước.
- **Đề xuất mặt trang** (khoảng 28 từ, trần 30). Bỏ dòng khẳng định riêng, đưa vào hình:
  - "Đếm từ gửi mỗi lần xuất hiện một cặp: hai văn bản, 5 cặp."
  - "**Định nghĩa.** Hàm Combine (combiner) chạy ở tác vụ Map, gộp các cặp cùng khóa trước khi gửi."
  - "Gộp theo nhóm bất kỳ vẫn cùng tổng, nên được phép."
- **Hình `combine-y-tuong-slide.svg`, vẽ lại:**
  - một khung nét đứt "tác vụ Map";
  - bên trái bốn cặp (the,1) và hai cặp (a,1), giữ dẫn chứng DG04 §4.3;
  - hộp "Combine" viền đậm ở giữa;
  - bên phải (the,4) và (a,2), mũi tên "gửi đi" ra một đám mây "mạng";
  - nhãn đếm "6 cặp còn 2" trên mũi tên;
  - dưới đáy một dải năm ô "Map · Combine · gửi · nhóm · Reduce", ô Combine tô viền, để sinh viên thấy bước mới nằm ở đâu trong công việc của mạch 2.

  Mọi nhãn ≤ 5 âm tiết.

### `s03-02`: nói rõ COMBINE là hàm nào
- Sửa dòng đầu vào: "**Đầu vào:** thêm hàm COMBINE; với đếm từ, COMBINE chính là REDUCE-CỘNG."
- Thêm vào listing chú thích `▷ chỉ các cặp của tác vụ p` ở dòng 2, để giới hạn "không thấy tác vụ khác" có ngay trong mã giả.

### `s03-03`: sửa bảng và tô nhóm chó
- **Vấn đề:**
  - cột "$Z_p$" ở hàng Reduce lại chứa danh sách theo khóa, sai nghĩa tiêu đề;
  - cột "Gửi đi" ở hàng Reduce thực ra là đầu ra;
  - chưa nhấn ý quan trọng nhất: chó vẫn hai cặp.
- **Đề xuất bảng:** cột "Tác vụ | Nhận | Gom theo khóa | Gửi đi / phát". Hàng Reduce:
  - Nhận: "(mèo,2) (chó,1) (chó,1) (chim,1)";
  - Gom theo khóa: "mèo: [2]; chó: [1,1]; chim: [1]";
  - phát: ba cặp.
- **Fragment:**
  - Fragment 3: tô viền "chó: [1,1]" kèm nhãn "từ hai tác vụ".
  - Fragment 4: "$\tB H$: 5 cặp còn $2+2=4$; đầu ra như khi không Combine." Câu này cũng là cầu sang `s03-04`.

### `s03-04`: tính đúng, cần làm trước hết
- **Vấn đề:**
  - $\phi$ chưa định nghĩa;
  - $M_\kappa$ trùng ký hiệu với `s03-02` nhưng khác nghĩa;
  - thiếu giả thiết "Combine có thể được gọi nhiều lần trên phần bất kỳ";
  - không có dòng thay số;
  - năm dòng chữ dày ký hiệu, 49/50 từ, không có gì để nhìn.
- **Đề xuất:** thay ba dòng Khởi tạo, Duy trì, Kết thúc bằng một bảng ba cột. Chữ trong ô bảng chỉ tính từ có chữ cái, nên tiết kiệm số đếm.
  - "**Giả thiết:** $\oplus$ kết hợp, giao hoán; Reduce phát $\phi(\bigoplus L)$, với $\phi$ là bước cuối (đếm từ: giữ nguyên); mỗi lần gọi, Combine thay một phần $L$ bằng $\bigoplus L$, gọi bao nhiêu lần cũng được."
  - "**Bất biến:** $W_\kappa$, mọi giá trị chờ gửi của $\kappa$, khác rỗng và $\bigoplus W_\kappa=\bigoplus L_\kappa$." Đổi $M_\kappa$ thành $W_\kappa$ để không trùng `s03-02`. Ghi chú bài giảng cũng dùng $M_\kappa$ cho cả hai nghĩa, nên đề xuất ghi lại ở mục 12 như một chỗ lệch có lý do.
  - Bảng:

    | | Khởi tạo | Duy trì (một lần gọi) | Kết thúc |
    |---|---|---|---|
    | chung | $W_\kappa$ là $L_\kappa$ đổi thứ tự | phần $L$ thành một phần tử $\bigoplus L$ | Reduce nhận $W_\kappa$, phát $\phi(\bigoplus L_\kappa)$ |
    | mèo | [1,1], gộp 2 | [2], gộp 2 | (mèo, 2) |

  - Nếu vượt 50 từ, chuyển chữ "đếm từ: giữ nguyên" sang ghi chú diễn giả, chứ không bỏ hàng "mèo".

### `s03-05`: lượng trung gian
- **Vấn đề:**
  - không nói trường hợp nào đạt cận dưới, trường hợp nào đạt cận trên;
  - thiếu thời gian và bộ nhớ;
  - thiếu trường hợp tốt nhất và xấu nhất;
  - dòng "Trực quan." chỉ lặp lại định nghĩa.
- **Đề xuất mặt trang:**
  - Giữ công thức và chú giải (1), (2).
  - Thêm: "Không gọi Combine: $H=\lvert Z\rvert$. Gọi một lần mỗi khóa: $H=\sum_p\lvert\mathcal K(Z_p)\rvert$."
  - Thêm: "Tốt nhất: mỗi tác vụ một từ lặp, $H=m$. Xấu nhất: không từ nào lặp trong tác vụ, Combine không giảm gì."
  - Sửa "**Trực quan.**" thành: "Mỗi khóa ở mỗi tác vụ còn ít nhất một cặp; Combine không gộp qua hai tác vụ."
  - Một dòng chi phí thêm: "Map làm thêm $\lvert Z_p\rvert-\lvert\mathcal K(Z_p)\rvert$ phép cộng."
- **Hình mới, nhỏ, trang thành trang có hình (trần 30):** hai thanh ngang chia đoạn theo tác vụ.
  - "không Combine": 3 + 2 = 5;
  - "mỗi khóa một lần": 2 + 2 = 4;
  - hai vạch đứng nét đứt ở 4, nhãn "cận dưới", và ở 5, nhãn "cận trên";
  - đoạn "chó" của hai tác vụ tô viền ở cả hai thanh, cho thấy chó không giảm.

### `s03-06`: phát biểu bài toán trung bình
- **Đề xuất mặt trang** (khoảng 36 từ):
  - "**Bài toán:** $n\ge1$ số $a_1,\dots,a_n$ trên nhiều máy; tính $\mu=(a_1+\dots+a_n)/n$. Mọi số dùng chung một khóa $\kappa_0$."
  - "**Ví dụ.** Tác vụ 1 giữ $[2,4]$, tác vụ 2 giữ $[9]$; $\mu=5$."
  - Hộp "**Câu hỏi:** Combine dùng chính Reduce, mỗi tác vụ gửi trung bình cục bộ. Reduce trả? (A) 5 (B) 6 (C) 4,25"
- Câu "Map phát $(\kappa_0,a_i)$, Reduce lấy trung bình" chuyển vào chữ "dùng chính Reduce" và ghi chú diễn giả.

### `s03-07`: nối tới giả thiết và sửa hình
- **Vấn đề:**
  - không nói trung bình cục bộ hỏng ở giả thiết nào;
  - không nói vì sao $(s,c)$ thỏa giả thiết;
  - không định nghĩa khái niệm chung "trạng thái gộp" trong tên mạch.
- **Đề xuất mặt trang** (giữ ≤ 30):
  - "**Lời giải:** (B): $(3+9)/2=6\ne5$; 3 thay hai số nhưng được tính như một."
  - Giữ công thức hiển thị và chú giải.
  - Bỏ dòng thay số $(6,2)\oplus(9,1)$, vì số này đã có trong hình và trong `s03-09`.
  - "**Trực quan.** $\oplus$ cộng từng thành phần nên kết hợp, giao hoán: đủ giả thiết tính đúng của Combine. Giá trị gộp được như vậy gọi là trạng thái gộp."
- **Hình `trang-thai-slide.svg`:**
  - Nhánh sai: hai thẻ "3" và "9" đặt trên một cán cân thăng bằng, dưới thẻ 3 có nhãn nhỏ "từ 2 số", dưới thẻ 9 nhãn "từ 1 số"; kết quả 6, nét đứt, nhãn "mất số lượng".
  - Nhánh đúng: thẻ (6,2) rộng gấp đôi thẻ (9,1), gộp thành (15,3), rồi "chia", ra 5, nhãn "đúng".

### `s03-08`: listing đủ thủ tục gọi
- Thêm vào listing, cột trái, khoảng 3 dòng:
  ```
  TRUNG-BÌNH-CỘNG(X, m, r, h)
  1  trả CÔNG-VIỆC-MAPREDUCE(X, MAP-TRẠNG-THÁI,
        REDUCE-TRUNG-BÌNH, m, r, h)   ▷ chạy Map: CHẠY-MAP-CÓ-COMBINE với COMBINE-TRẠNG-THÁI
  ```
  Tên thủ tục này phải thống nhất với ghi chú. Ghi chú chỉ viết "Gọi CÔNG-VIỆC-MAPREDUCE…", nên cần ghi ở mục 12 nếu đặt tên mới. Nếu không muốn đặt tên mới, dùng một dòng chú thích `▷ chạy công việc: …`.
- Thêm chú thích ở MAP-TRẠNG-THÁI: `▷ (aᵢ,1): trạng thái của dãy một số`. Ngay dưới listing thêm: "Map phát cùng kiểu với Combine, nên Reduce nhận lẫn hai loại."
- Sửa dòng chi phí: "Không Combine: $H=n$; có Combine: $H\le m$. Tổng cộng $n-1$ phép $\oplus$, một phép chia."

### `s03-09`: chạy tay
- Giữ năm hàng.
- Thêm fragment 7, dữ liệu lấy từ ghi chú, mục cài đặt §3.2: "Chia khác: $[2]\,|\,[4,9]$ cho $(2,1)$, $(13,2)$, vẫn $(15,3)$, $\mu=5$." Fragment này biến chạy tay thành bằng chứng cho tính đúng: kết quả không phụ thuộc cách chia. Nó cũng bù cho việc các số (6,2), (9,1) đã lộ ở hình `s03-07`.

---

## 4. Cân đối trang (trần 72, NT-DSFA-16)

| Đề xuất | Thêm | Bù bằng |
|---|---|---|
| Trang `s03-10` "Bài tập: Combine không chạy đủ ở mọi tác vụ", có "Lời giải:". Dùng câu hỏi tự kiểm tra 3 của ghi chú: hai văn bản, Combine chỉ ở tác vụ 2, $H=5$, nằm trong $[4,5]$. Thêm câu 1: tác vụ giữ 1, 3, 8 thì Combine phát $(12,3)$. Không trùng recitation 02.6 (bài số lớn nhất). | +1 | **Gộp `s03-08` và `s03-09`.** Listing một cột (khoảng 12–13 dòng sau khi thêm TRUNG-BÌNH-CỘNG, vẫn ≤ 14) bên trái, bảng chạy tay có fragment bên phải; câu trường hợp biên $n=0$ chuyển sang ghi chú diễn giả. Chữ ngoài `pre` ước khoảng 35/40. Lý do gộp: số của chạy tay đã có trong hình `s03-07`, và các thủ tục chỉ 1–2 dòng. |
| Mọi sửa khác ở mục 3 | 0 | Đều trong trang sẵn có. |

Mạch 3 vẫn 10 trang, phần giảng vẫn 72.

Nếu `deck_lint` không cho listing và chạy tay chung một trang, phương án dự phòng là bỏ trang `s03-10` và đặt bài tập thành fragment cuối của `s03-09` ▶. Cách này yếu hơn vì trộn chạy tay với bài tập.

---

## 5. Thứ tự ưu tiên

1. `s03-04`: định nghĩa $\phi$, thêm giả thiết "gọi bao nhiêu lần cũng được", đổi $M_\kappa$ thành $W_\kappa$, thêm bảng ba cột có hàng "mèo".
2. `s03-06`: phát biểu bài toán trung bình và $\kappa_0$.
3. `s03-07`, `s03-08`: câu nối "$\oplus$ cộng từng thành phần nên kết hợp, giao hoán"; lý do Map phát $(a_i,1)$; thủ tục gọi trong listing.
4. `s03-01`: giới hạn có số và hình có dải pipeline.
5. `s03-05`: các trường hợp $H$, tốt nhất và xấu nhất, hình hai thanh.
6. Trang bài tập cuối mạch, gộp `s03-08` với `s03-09`.

---

## 6. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |

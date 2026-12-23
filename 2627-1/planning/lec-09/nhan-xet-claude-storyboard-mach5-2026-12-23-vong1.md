# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Cửa sổ suy giảm mũ và phần tử phổ biến", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `022f7c2` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Cửa sổ suy giảm mũ và phần tử phổ biến", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong storyboard mạch 5, phần chung và §5 của ghi chú, và đã chạy tay lại toàn bộ bảng vết của `s05-05`. Báo cáo đầy đủ ở dưới.

# Rà soát storyboard mạch 5: Cửa sổ suy giảm mũ và phần tử phổ biến (Bài 09)

## Kể lại như sinh viên

*(Chỉ dựa trên mục "Mặt trang" và hình dự kiến H16, H17 của tám trang `s05-00` … `s05-07`.)*

### 1. Ý đồ của phần này

Ở mạch 4, DGIM đếm bit 1 trong cửa sổ trượt. Mạch này cho biết làm thế với $10^8$ sản phẩm thì mất 26,6 GB, và cửa sổ cắt cứng ở $r-N$. Ví dụ hai phim cho thấy cửa sổ một tuần xếp B trên A, còn cách cân trọng số $0{,}9^i$ xếp A trên B. Từ đó mạch định nghĩa cửa sổ suy giảm mũ, cập nhật được bằng một bước, tính "điểm" của từng phần tử, rồi đưa ra thuật toán chỉ giữ các điểm từ ngưỡng $\theta$ trở lên. Sau đó là chạy tay, định lý chặn số điểm được giữ, và bài tập.

Có ba chỗ sinh viên không kể lại được:
- **Mạch muốn trả lời câu hỏi gì.** Câu "sản phẩm nào đang được mua nhiều gần đây?" không có trên trang nào. `s05-01` mở thẳng bằng "$10^8$ sản phẩm, mỗi DGIM 266 byte". → *không rút ra được từ trang chiếu (`s05-01`).*
- **Vì sao mỗi sản phẩm cần một DGIM.** Trang không nói rằng mỗi sản phẩm sinh một dòng bit "lượt này có mua sản phẩm đó không". → *không rút ra được từ trang chiếu (`s05-01`).*
- **Vì sao biên cứng là vấn đề.** Trang chỉ có "bit ở $r-N$ bị bỏ", thiếu nửa còn lại: bit ở $r-N+1$ vẫn nặng như bit mới nhất. Hai phim lại gợi ra một cách sửa khác: "dùng cửa sổ mười tuần là xong", và hình H16 không bác cách sửa này. → *không rút ra được từ trang chiếu (`s05-01`).*

### 2. Từng phương pháp

**(a) Cửa sổ suy giảm mũ (`s05-02`)**
- *Ý tưởng:* phần tử càng cũ thì càng nhẹ, nhưng không bao giờ bị cắt hẳn.
- *Cách làm:* mỗi khi có phần tử mới, nhân tổng cũ với một hệ số nhỏ hơn 1, rồi cộng giá trị mới vào.
- *Vì sao giải được vấn đề:* sinh viên thấy được "không cắt" qua hình H17 (tuổi 10 còn 0,35). Nhưng lợi ích chính so với DGIM thì không có trên trang: cập nhật không cần biết phần tử nào vừa rời cửa sổ, nên không phải nhớ dòng hay các thùng. → *không rút ra được từ trang chiếu (`s05-02`).*
- *Khác DGIM ở đâu:* DGIM giữ các thùng để biết bit nào hết hạn, cửa sổ suy giảm chỉ giữ một số. Trang không đặt hai cách cạnh nhau. → *không rút ra được (`s05-02`).*
- Ba chỗ thiếu khác:
  - $x_i$ ở đây là một **số**, còn từ mạch 1 tới giờ $x_i$ là một **phần tử** (a, b, …). Trang không báo sự đổi nghĩa này. → *không rút ra được (`s05-02`).*
  - $c$ không có tên, và trang không nói $c$ lớn thì quên nhanh. Hình có "cửa sổ 10" và "tổng = 1/c" nên sinh viên chỉ đoán được rằng $1/c$ giống "độ dài cửa sổ". → *không rút ra được (`s05-02`).*
  - Hai phim chính là trường hợp $c=0{,}1$, nhưng trang không nói vậy, nên `s05-01` và `s05-02` không nối với nhau. → *không rút ra được (`s05-02`).*

**(b) Điểm của phần tử (`s05-03`)**
- *Ý tưởng:* điểm là số lần xuất hiện có trọng số theo tuổi.
- Sinh viên đọc được bảng: a có 5 lần xuất hiện nhưng điểm 0,768; b có 4 lần nhưng điểm 1,032.
- Họ **không tự tính lại được 0,768**, vì trang không có vị trí, tuổi hay trọng số $2^{-\text{tuổi}}$. Họ cũng không làm được "việc của sinh viên" (giải thích vì sao b đứng đầu), vì dòng mười lăm phần tử không có trên trang. Lần cuối nó xuất hiện là ở mạch 1, cách đây khoảng 50 trang. → *không rút ra được (`s05-03`).*

**(c) PHẦN-TỬ-PHỔ-BIẾN (`s05-04`, `s05-05`)**
- *Ý tưởng:* chỉ giữ các điểm từ $\theta$ trở lên.
- *Các bước:* khi một phần tử đến, nhân mọi điểm đang giữ với $(1-c)$. Nếu phần tử đã có điểm thì cộng 1, chưa có thì tạo điểm 1. Cuối cùng xóa các điểm dưới $\theta$.
- *Vì sao giải được vấn đề:* số điểm được giữ ít (dòng cuối `s05-03` và định lý ở `s05-06`).
- *Giá phải trả:* điểm bị xóa rồi tạo lại sẽ mất phần cũ, nên điểm được giữ có thể thấp hơn điểm thật. Ý này không có trên trang nào. Hàng $r=15$ cho a điểm 3/4, nhưng không trang nào đặt 3/4 cạnh 0,768. → *không rút ra được (`s05-04`, `s05-05`, `s05-06`).*
- *Khác cách giữ mọi điểm:* trang không nói giữ mọi điểm tốn $d$ số. → *không rút ra được (`s05-03`).*
- *Bảng vết:* các hàng 1–6, 14, 15 kể lại được. Hàng 7–13 ("lặp | 1/4, 1/2, 1 | điểm 1/4 | hai") thì không: sinh viên không biết phần tử nào bị xóa ở bước nào, và không thấy a bị xóa ở $r=8$ và $r=11$. → *không rút ra được (`s05-05`).*

### 3. Từng công thức

- **$D_r=\sum x_{r-i}(1-c)^i=(1-c)D_{r-1}+x_r$ (`s05-02`).** $x_{r-i}$ là giá trị có tuổi $i$, $(1-c)^i$ là trọng số của nó, (1) là tổng cũ bị giảm, (2) là phần tử mới. Kể lại được. Lý do đẳng thức đúng (tách số hạng $i=0$ ra) không có, nhưng sinh viên tự kiểm được.
- **$D_r=10(1-0{,}9^r)<10$ (`s05-02`).** Mọi giá trị bằng 1 thì tổng tiến tới $1/c$ mà không đạt. Kể lại được nhờ nhãn "tổng = 1/c".
- **$D_r(u)$ là $D_r$ của dòng chỉ báo (`s05-03`).** Đọc được như công thức, nhưng nghĩa "chỉ những ô của $u$ góp trọng số của chúng" không được nói ra.
- **"Tổng mọi điểm < $1/c$" (`s05-03`).** Lý do (mỗi vị trí góp trọng số cho đúng một phần tử, nên tổng các điểm bằng $D_r$ của dòng toàn số 1 ở `s05-02`) không có. → *không rút ra được (`s05-03`).*
- **$\Lambda\theta\le\sum\widehat D\le\sum D<1/c$ (`s05-06`).**
  - Vế trái kể lại được: $\Lambda$ điểm, mỗi điểm ít nhất $\theta$.
  - Dấu "≤" ở giữa cần phần (a), nhưng lý do của (a) không có trên trang (chỉ có "(b) theo (a)"). → *không rút ra được (`s05-06`).*
  - Sinh viên cũng không thấy dấu này còn cộng thêm điểm thật của các phần tử không được giữ.
  - Vế "$<1/c$" dựa vào dòng ở `s05-03`, mà dòng đó cũng thiếu lý do.
- **Hai dòng thay số ở `s05-06`.** $c=10^{-6}$, $\theta=1/2$ cho dưới $2\cdot10^6$ điểm. Sinh viên tính được, nhưng không nối được với $10^8$ sản phẩm và 26,6 GB ở `s05-01`, cũng không nối được với chạy tay (cận 4, thực tế giữ nhiều nhất 2). → *không rút ra được (`s05-06`).*

## Đối chiếu trình tự NT-DSFA-14

Trình tự hiện tại: giới hạn (`s05-01`) → định nghĩa và truy hồi (`s05-02`) → ví dụ điểm, bài toán, tính chất (`s05-03`) → mã giả (`s05-04`) → chạy tay (`s05-05`) → định lý (`s05-06`) → bài tập (`s05-07`).

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| 1 | **Vòng nào?** Storyboard xếp mạch là "cải tiến, vòng rút gọn" (ý tưởng, mã giả, độ phức tạp). Thực tế mạch có thêm ví dụ, chạy tay, định lý có chứng minh và bài tập, và còn đặt ra một **bài toán mới** (đầu ra là danh sách phần tử có điểm ≥ θ). Mục 0.3 của phần chung chỉ ghi "vòng rút gọn có định lý", không ghi giữ chạy tay. Cần ghi rõ đây là vòng rút gọn mở rộng như AMS và Count-Min ở mạch 3, và nói rằng đây là đổi **mô hình cửa sổ**, không phải cải tiến bên trong DGIM. | `s05-01`, phần chung 0.3 | vừa |
| 2 | **Bài toán đứng sau ví dụ.** Trên `s05-03`, bảng điểm (ví dụ) xuất hiện trước dòng "Phần tử phổ biến: điểm từ θ trở lên" (bài toán). Câu hỏi mở bài toán ("sản phẩm nào đang được mua nhiều gần đây") không xuất hiện ở đâu. | `s05-01`, `s05-03` | vừa |
| 3 | **Tính chất của bài toán thiếu chứng minh và thiếu cách làm hiển nhiên.** Mệnh đề 09.37(c) chỉ được phát biểu, dù chứng minh chỉ dài một dòng và là lý do cốt lõi khiến thuật toán chạy được. Câu "giữ mọi điểm tốn $d$ số", tức lý do không giữ hết, cũng không có. | `s05-03` | nặng |
| 4 | **Ý tưởng chỉ có nửa đầu.** "Chỉ giữ các điểm từ θ trở lên" có trên trang. Nửa "đổi lại, mất phần điểm nhỏ" thì không, mà nửa này là thứ khiến phần (a) của định lý cần phát biểu. | `s05-04` | nặng |
| 5 | **Fragment không theo từng bước.** Quy ước của phần chung là mỗi fragment một bước có tên. Ở đây mỗi lượt hiện một hàng gồm cả ba bước, và cột "nhân, cộng" gộp hai bước. Hàng 1–2 gộp nên mất lúc a được tạo với điểm 1. | `s05-05` | vừa |
| 6 | **Câu hỏi của mạch được trả lời trước khi bấm tới lời giải.** Hàng $r=3$ hiện ở lượt 2 đã cho thấy a bị xóa, còn "Lời giải" phải đợi tới lượt 8. Câu hỏi cũng quá dễ ($1/4<1/2$). | `s05-05` | nhẹ |
| 7 | **Đánh giá thiếu bất biến và cách giữ bất biến.** Có hai bất biến: "mọi điểm được giữ ≥ θ" (do *xóa dưới ngưỡng* giữ) và "điểm được giữ ≤ điểm thật" (do *nhân suy giảm* và *cộng điểm* mô phỏng đúng truy hồi). Trang không gắn nhãn "Bất biến:" cho cái nào. Bảng ở mục 4 của phần chung ghi "(quy nạp, đếm)", nhưng mặt trang không có bước quy nạp. | `s05-06` | nặng |
| 8 | **Thiếu tốt nhất, xấu nhất và vai trò của suy giảm.** Thiếu dòng ghi chú "bỏ *nhân suy giảm* thì giữ $r$ điểm", tức lý do phải có suy giảm. Thiếu so sánh cận với ví dụ: cận 4, chạy tay giữ nhiều nhất 2. | `s05-06` | vừa |
| 9 | **Chi phí ghi lệch chỗ.** Trường "Quyết định" của `s05-06` ghi "$O(\Lambda)$ ở ghi chú diễn giả của `s05-04`", nhưng mặt trang `s05-04` đã có dòng "Chi phí: $O(\Lambda)$…". | `s05-04`, `s05-06` | nhẹ |
| 10 | **Ứng dụng.** Mạch 5 đúng là không có trang ứng dụng. Nhưng hệ thống thật duy nhất mà ghi chú dẫn cho cửa sổ suy giảm (Nhận xét 09.40, tải trung bình của nhân Linux) không có trong danh sách `s01-12` (mục 0.7 của phần chung chỉ có Redis, BigQuery, Spark, Flink). Như vậy truy hồi của `s05-02` không có ứng dụng ở đâu cả. | `s01-12` | vừa |
| 11 | **Cài đặt.** Vòng rút gọn được phép bỏ bước này, nên không lệch. Ghi chú diễn giả của `s05-04` đã có ý bảng băm. | — | đạt |

## Đề xuất theo trang

Không đề xuất thêm trang. Mạch vẫn 8 trang, phần giảng vẫn 71/72.

### `s05-00`
Câu lead hiện tại "Trọng số giảm theo tuổi cho một bảng điểm nhỏ…" khó hiểu. Đề xuất: "Lượt mua cũ nhẹ dần; chỉ giữ ít điểm, bất kể số sản phẩm."

### `s05-01`: đặt câu hỏi trước, rồi mới nêu giới hạn
- Dòng đầu: "**Câu hỏi:** sản phẩm nào đang được mua nhiều gần đây?"
- Thay dòng 26,6 GB bằng: "Mỗi sản phẩm một dòng bit, một DGIM 266 byte: $10^8$ sản phẩm tốn 26,6 GB."
- Biên cứng: "Bit ở $r-N+1$ nặng như bit mới; bit ở $r-N$ nặng 0."
- **Hình H16, bổ sung:** dưới các cột của hai phim, thêm một dải hồ sơ trọng số gồm hai hàng mảnh.
  - Hàng "cửa sổ": nền đậm cao 1 trong khung "một tuần", bằng 0 ở ngoài, có một vạch dốc đứng nhãn "cắt".
  - Hàng "0,9^i": các cột thấp dần về bên trái.

  Thêm một nhãn và hai hàng nên vẫn trong giới hạn 7 phần tử có nhãn. Hình nối "biên cứng" với hai phim, và trả lời được phản bác "dùng mười tuần": cửa sổ nào cũng có vạch cắt.

### `s05-02`: nói ra lợi ích của truy hồi
- Thêm dòng "**Ký hiệu:** $x_i\ge0$ là số đo (ví dụ 1 nếu có mua); $c$ là hằng số suy giảm, $c$ lớn thì quên nhanh."
- Sau phần chú giải (1), (2), thêm: "Không cần biết phần tử nào rời đi: một phép nhân, một phép cộng."
- Đổi dòng "Trực quan." thành: "Hai phim là $c=0{,}1$. Cửa sổ 10: tuổi 10 nặng 0; suy giảm: 0,35."
- H17: đổi nhãn "tổng = 1/c" thành "cùng tổng 10" và đặt cạnh cả khung lẫn các cột.
- "Việc của sinh viên": đổi thành "so tổng các cột với khung cửa sổ 10". Việc đọc số hiện tại thì nhãn đã cho sẵn đáp án.
- Số đếm: trang có hình, trần 30. Lead mới có khoảng 14 token, nên cần đo lại. Nếu vượt, bỏ vế "$c$ lớn thì quên nhanh" và đưa vào ghi chú diễn giả.

### `s05-03`: cho sinh viên tự tính được điểm (sửa trước hết)
- **Thêm hình H19 `diem-bon-phan-tu-slide.svg`** (loại so sánh, quan hệ không gian).
  - Mười lăm ô `a b c b d a c d a b d c a a b`.
  - Dưới mỗi ô một cột trọng số, cao gấp đôi sau mỗi bước sang phải (cột cuối cao 1), không ghi số trên từng cột.
  - Các ô của a và b tô nền nhạt hai kiểu khác nhau, viền đậm.
  - Sáu nhãn: "tuổi 0: 1", "tuổi 1: 1/2", "a: 0,768", "b: 1,032", "b mới nhất", "tổng < 2 = 1/c".
  - Nội dung hình nói: điểm là tổng chiều cao các cột của phần tử đó, còn tổng mọi cột nhỏ hơn 2.
- **Bảng:** thêm hàng "tuổi lần cuối" với a 1, b 0, c 3, d 4. Ô số không tính vào số đếm.
- **Thứ tự trên trang:** bài toán trước, ví dụ sau.
  1. "Phần tử phổ biến (popular elements): điểm ≥ θ. Giữ mọi điểm tốn $d$ số."
  2. Hình và bảng.
  3. "Mỗi vị trí góp trọng số cho đúng một phần tử, nên tổng điểm $<1/c$; ít hơn $1/(c\theta)$ phần tử đạt ngưỡng. $\theta=1/2$: chỉ a, b; 2 < 4."
- Số đếm: thêm hình nên trần giảm từ 40 xuống 30. Đưa định nghĩa "điểm" vào nhãn hình, rút gọn câu chữ, rồi đo lại. Nếu vẫn vượt trần thì bỏ H19, chỉ giữ hàng "tuổi lần cuối" và dòng lý do.

### `s05-04`: ý tưởng đủ hai nửa, mã giả nối với truy hồi
- Dòng ý tưởng: "Chỉ giữ điểm ≥ θ; điểm đã xóa rồi tạo lại mất phần cũ."
- Thêm dòng "NHÂN-SUY-GIẢM, CỘNG-ĐIỂM là (1), (2) của truy hồi; XÓA-DƯỚI-NGƯỠNG là phần mới." Trong `<pre>`, tô viền hai dòng gọi đầu với nhãn (1), (2) giống `.formula-legend` của `s05-02`.
- Bỏ câu "chi phí ở ghi chú diễn giả" trong trường Quyết định của `s05-06`, cho khớp với mặt trang `s05-04`.

### `s05-05`: fragment theo bước, hàng gộp cụ thể, kết quả nối về `s05-03`
- **Hàng 1–2:** ô ghi "a:1, rồi a:1/2, b:1", để thấy lúc tạo điểm 1.
- **Hàng $r=3$** chia ba fragment: *nhân suy giảm* (a:1/4, b:1/2), *cộng điểm* (c:1), *xóa dưới ngưỡng* (a, viền đậm). Các hàng khác vẫn mỗi hàng một lượt. Tổng cộng 10 lượt.
- **Hàng 7–13**, viết cụ thể:
  - $x_r$: c, d, a, b, d, c, a;
  - nhân, cộng: "cũ nhất 1/4, trước 1/2, mới 1";
  - xóa: "cũ nhất (a ở $r=8$, $11$)";
  - giữ: "$x_{r-1}{:}\,1/2$, $x_r{:}\,1$".
- **Câu hỏi:** đổi sang $r=14$: "a đến khi đang có 1/2: điểm mới là 1 hay 3/2?" Câu này kiểm nhánh cộng hay tạo của CỘNG-ĐIỂM và đáp án không lộ sớm. Nếu giữ câu ở $r=3$, thì cho "Lời giải" hiện cùng lượt với *xóa dưới ngưỡng* của hàng 3.
- **Thêm dòng cuối** (hiện cùng lượt cuối): "Cuối dòng: a 3/4, b 1; điểm thật 0,768, 1,032. Giữ nhiều nhất 2 điểm." Dòng này mở đường cho cả (a) lẫn (b) ở `s05-06`, và đưa lên mặt trang ý "5 → 6" mà bảng mạch đã hứa.

### `s05-06`: có bất biến, quy nạp và dòng thay số từ ví dụ
- "**Bất biến:** sau *xóa dưới ngưỡng*, mọi điểm giữ ≥ θ; điểm giữ ≤ điểm thật."
- "(a) Quy nạp: giữ từ trước thì nhân, cộng như truy hồi; tạo mới thì $1\le D_r(u)$; xóa không đổi điểm còn lại."
- Sửa chú giải (2) thành "tổng mọi điểm thật (`s05-03`)". Thêm nhãn cho dấu "≤" ở giữa: "theo (a), thêm điểm không giữ".
- Dòng thay số, theo thứ tự:
  1. "$c=\theta=1/2$: cận 4; chạy tay giữ ≤ 2."
  2. "$c=10^{-6}$: dưới $2\cdot10^6$ điểm, dưới 2% của $10^8$ sản phẩm."
  3. "Bỏ *nhân suy giảm*: giữ $r$ điểm."
- "**Diễn giải:** phần tử được báo đều có điểm thật ≥ θ; có thể bỏ sót." Đây là hệ quả trực tiếp của (a) và của đoạn cuối §5.
- Số đếm: trang tính đúng, trần 50. Hiện khoảng 35 token, thêm khoảng 15 nên phải đo lại. Nếu chật, chuyển dòng "Bỏ nhân suy giảm" xuống ghi chú diễn giả.
- Ghi chú diễn giả nên trả lời trước câu sinh viên sẽ hỏi: với $\Lambda$ tới $2\cdot10^6$, mỗi phần tử tốn tới chừng ấy phép nhân. Ghi chú nói thời gian "tỷ lệ với số điểm". Cách nhân trễ không có trong ghi chú, nên không đưa lên trang (P1).

### `s05-07`
- Lời giải $r=4$ ghi đủ: "xóa a (1/8); b:5/4, c:1/2."
- Thêm "**Kiểm tra lại:** 3 điểm < 8 = $1/(c\theta)$; với θ = 1/2, $r=5$ chỉ giữ 2." Dòng này nối bài tập với cận và với `s05-05`.

### `s01-12` (ngoài mạch)
Thêm hàng "Nhân Linux: tải trung bình, truy hồi $D_r$ (`kernel/sched/loadavg.c`)" vào ô của bài toán 2. Nếu bảng đã đủ hàng thì đưa vào ghi chú diễn giả của `s01-12`. Như vậy ứng dụng vẫn chỉ nêu một lần, ở mạch 1, và mạch 5 không cần thêm trang.

## Ngân sách trang

| Thay đổi | Trang |
|---|---|
| H19 trên `s05-03`, hàng bảng, dòng chữ mới | 0 (trong trang cũ, đo lại trần chữ) |
| Fragment chia bước trên `s05-05` | 0 |
| Hàng Linux ở `s01-12` | 0 |
| **Tổng phần giảng** | vẫn **71/72** |

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |

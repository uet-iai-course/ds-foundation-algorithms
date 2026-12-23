# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Cửa sổ suy giảm mũ và phần tử phổ biến", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Cửa sổ suy giảm mũ và phần tử phổ biến", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát lần hai: storyboard mạch 5 "Cửa sổ suy giảm mũ và phần tử phổ biến" (Bài 09)

Tôi đã đọc `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md` và §5 của `ghi-chu.md`, rồi chạy tay lại bảng vết của `lec09-s05-05` và bài tập ở `s05-07`. Mọi số trên mặt trang đều khớp ghi chú. Trong báo cáo, mã trang viết gọn là `s05-0x`, tức `lec09-s05-0x`.

---

## Kể lại như sinh viên

*(Tôi chỉ dựa vào mục "Mặt trang" của tám trang và hai hình H16, H17.)*

### 1. Ý đồ của phần này

Mạch hỏi "sản phẩm nào đang được mua nhiều?" (`s05-01`). Dùng một DGIM cho mỗi sản phẩm thì $10^8$ sản phẩm tốn 26,6 GB. Ví dụ hai phim cho thấy cửa sổ một tuần "cắt" và xếp B trên A, còn cách cân $0{,}9^i$ xếp A trên B. Từ đó mạch định nghĩa cửa sổ suy giảm mũ, "điểm" của mỗi phần tử, và một thuật toán chỉ giữ các điểm từ ngưỡng $\theta$ trở lên. Tiếp theo là chạy tay, định lý chặn số điểm được giữ, và bài tập.

Sinh viên vẫn không tự kể được ba chỗ sau:
- **Vì sao mỗi sản phẩm cần một DGIM.** Trang không nói mỗi sản phẩm sinh ra một dòng bit "lượt này có mua nó không". → *không rút ra được từ trang chiếu (`s05-01`).*
- **Vì sao cách mới bỏ được con số 26,6 GB.** Lập luận đầy đủ có ba nấc: DGIM tốn 266 byte cho mỗi sản phẩm; cửa sổ suy giảm chỉ cần một số cho mỗi sản phẩm, nhưng vẫn là $d$ số; ngưỡng $\theta$ hạ xuống dưới $1/(c\theta)$ số. Trên mặt trang không có nấc thứ hai ("giữ hết tốn $d$ số"), và nấc thứ ba không được nối lại với $10^8$ sản phẩm. → *không rút ra được từ trang chiếu (`s05-02`, `s05-04`, `s05-06`).*
- **Vì sao xếp A trên B mới là đúng.** Hình cho thấy hai cách xếp khác nhau, nhưng không có câu nào nói lý do: cửa sổ một tuần bỏ qua chín tuần A bán đều. Một sinh viên có thể cãi rằng B mới là sản phẩm "đang" bán chạy. Điểm này nhẹ, vì hình có mười cột của A.

### 2. Từng phương pháp

**(a) Cửa sổ suy giảm mũ (`s05-02`)**
- *Ý tưởng:* phần tử càng cũ càng nhẹ, nhưng không bao giờ bị cắt hẳn. Kể lại được.
- *Cách làm:* nhân tổng cũ với một hệ số nhỏ hơn 1, rồi cộng phần tử mới. Kể lại được nhờ hai nhãn (1), (2).
- *Vì sao giải được vấn đề:* "không cắt" thì kể được, nhờ H17 và nhãn "0,35". Lợi ích so với DGIM thì không: cập nhật không cần biết phần tử nào vừa rời cửa sổ. → *không rút ra được (`s05-02`).*
- *Khác DGIM ở đâu:* DGIM giữ nhiều thùng, cách này chỉ giữ một số. → *không rút ra được (`s05-02`).*
- *Còn thiếu:*
  - $c$ không có tên, và trang không nói $c$ lớn thì quên nhanh.
  - Trang không nói hai phim chính là trường hợp $c=0{,}1$. Sinh viên chỉ tự nối được nếu để ý $1-c=0{,}9$.
  - $x_i$ ở đây là một số, khác với $x_i$ là phần tử ở các mạch trước. Phải sang `s05-03` ("dòng chỉ báo") mới rõ.

**(b) Điểm của phần tử (`s05-03`)**
- *Ý tưởng:* điểm là số lần xuất hiện, mỗi lần nặng theo tuổi của nó. Kể lại được.
- *Vì sao b đứng đầu:* hàng mới "tuổi cuối" giúp được: b xuất hiện ở tuổi 0 nên riêng lần đó đã nặng 1. Sinh viên còn phải tự suy ra từ `s05-02` rằng với $c=1/2$ trọng số giảm một nửa sau mỗi tuổi.
- *Tự tính lại 0,768 thì chưa được*, vì trang thiếu cả dòng mười lăm phần tử lẫn các tuổi của từng lần xuất hiện. → *không rút ra được (`s05-03`).*
- *Dòng "Mỗi vị trí góp cho một phần tử: tổng $<1/c$":* lý do nay đã có. Nhưng dòng này nói tắt ("góp" cái gì?) và không chỉ về dòng toàn số 1 ở `s05-02`. Kể lại được một phần.

**(c) PHẦN-TỬ-PHỔ-BIẾN (`s05-04`, `s05-05`)**
- *Ý tưởng:* chỉ giữ điểm từ $\theta$ trở lên; giá phải trả là điểm bị xóa rồi tạo lại sẽ mất phần cũ. Đủ hai nửa, kể lại được.
- *Các bước:* mỗi lượt nhân mọi điểm với $(1-c)$; cộng 1 nếu phần tử đã có điểm, chưa có thì tạo điểm 1; cuối cùng xóa các điểm dưới $\theta$. Kể lại được. Hai nhãn "(1)", "(2)" trong listing nối hai bước đầu về truy hồi ở `s05-02`, chỗ này tốt.
- *Vì sao giải được vấn đề:* số điểm được giữ ít ("dưới $1/(c\theta)$ phần tử đạt" ở `s05-03`, định lý ở `s05-06`). Kể lại được.
- *Khác cách giữ mọi điểm:* trang không nói giữ hết tốn $d$ số. → *không rút ra được (`s05-03`, `s05-04`).*
- *Bảng vết:*
  - Các hàng 1–6, 14, 15 và câu hỏi ở $r=14$ kể lại được.
  - Hàng 7–13 ("cũ nhất 1/4 | cũ nhất | hai cuối") chỉ cho biết quy luật. Sinh viên không thấy a bị xóa ở $r=8$ và $r=11$, nên không giải thích được vì sao cuối dòng a chỉ còn $3/4<0{,}768$. → *không rút ra được (`s05-05`).*

### 3. Từng công thức

- **$D_r=\sum x_{r-i}(1-c)^i=(1-c)D_{r-1}+x_r$ (`s05-02`).** $x_{r-i}$ là giá trị có tuổi $i$, $(1-c)^i$ là trọng số của nó; (1) là tổng cũ bị giảm, (2) là phần tử mới. Kể lại được.
- **$D_r=10(1-0{,}9^r)<10$ (`s05-02`).** Nếu mọi giá trị bằng 1, tổng tăng dần tới 10 mà không đạt; nhãn "cùng tổng 10" cho thấy 10 đóng vai độ dài cửa sổ. Nhưng chữ "$1/c$" không xuất hiện ở `s05-02` (nhãn cũ "tổng = 1/c" đã bị đổi), mà `s05-03` lại dùng "tổng $<1/c$". Sinh viên phải tự khái quát 10 thành $1/c$. → *kể lại được một phần (`s05-02`).*
- **$D_r(u)$ là $D_r$ của dòng chỉ báo (`s05-03`).** Đọc được như công thức. Nghĩa "chỉ những vị trí có $u$ góp trọng số" thì không được nói ra; chưa có ví dụ số tính từ các tuổi.
- **"Tổng điểm $<1/c$, dưới $1/(c\theta)$ phần tử đạt" (`s05-03`).** Có lý do vắn tắt và kể lại được. Chưa thay số với ví dụ: $\theta=1/2$ thì chỉ a, b đạt, $2<4$.
- **$\Lambda\theta\le\sum\widehat D\le\sum D<1/c$ (`s05-06`).**
  - Vế trái kể lại được nhờ nhãn (1).
  - Dấu "≤" ở giữa cần phần (a). Trang chỉ ghi "quy nạp theo $r$", không nói vì sao mỗi bước giữ được bất biến. → *không rút ra được (`s05-06`).*
  - Nhãn (2) "tổng điểm thật" không nói rõ tổng này gồm cả các phần tử không được giữ.
- **Dòng thay số $c=10^{-6}$ (`s05-06`).** Tính được, nhưng không nối với $10^8$ sản phẩm của `s05-01`, cũng không nối với chạy tay (cận 4, thực tế giữ nhiều nhất 2). → *không rút ra được (`s05-06`).*

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| `s05-00` | lead mới | **đã làm tốt** | Đúng câu đề xuất, 15 âm tiết. |
| `s05-01` | dòng "Câu hỏi:" mở trang | **làm một phần** | Có câu hỏi nhưng thiếu "gần đây". "Đang" tạm thay được. |
| `s05-01` | "mỗi sản phẩm một dòng bit, một DGIM 266 byte" | **chưa làm** | Vẫn chỉ "Mỗi sản phẩm một DGIM". |
| `s05-01` | dải hồ sơ trọng số hai hàng trên H16 | **đã làm tốt** | Vạch "cắt" cho thấy cửa sổ nào cũng có biên cứng. |
| `s05-02` | dòng "Ký hiệu:" cho $x_i$, $c$ | **chưa làm** | |
| `s05-02` | "không cần biết phần tử nào rời đi" | **chưa làm** | Đây là lợi ích chính so với DGIM. |
| `s05-02` | nối hai phim với $c=0{,}1$ | **chưa làm** | |
| `s05-02` | nhãn "cùng tổng 10", đổi việc của sinh viên | **đã làm** | Nhưng nhãn mới vẫn cho sẵn đáp án của việc mới (xem đề xuất). |
| `s05-03` | bài toán trước ví dụ | **đã làm** | Dòng bài toán lại dùng chữ "điểm" trước dòng định nghĩa điểm. |
| `s05-03` | hàng "tuổi lần cuối" | **đã làm** | Giải được câu "vì sao b đứng đầu"; chưa đủ để tính lại 0,768. |
| `s05-03` | lý do "mỗi vị trí góp cho đúng một phần tử" | **làm một phần** | Có, nhưng nói tắt; thiếu "giữ mọi điểm tốn $d$ số" và thiếu dòng thay số $\theta=1/2$. |
| `s05-03` | hình H19 dòng mười lăm ô | **chưa làm** | Không ghi lý do. Đề xuất dưới đây thay hình bằng một hàng bảng, rẻ hơn. |
| `s05-04` | ý tưởng đủ hai nửa | **đã làm tốt** | |
| `s05-04` | nối hai bước đầu với (1), (2) | **đã làm** | Đặt trong chú thích `▷` của listing; cách ngắt dòng chưa nhất quán. |
| `s05-05` | hàng 1–2 ghi "a:1, rồi a:1/2, b:1" | **đã làm tốt** | |
| `s05-05` | hàng 3 chia ba lượt theo tên bước | **đã làm tốt** | |
| `s05-05` | câu hỏi chuyển sang $r=14$ | **đã làm tốt** | Ba đáp án 1, 3/2, 2 ứng đúng ba cách hiểu sai hay đúng: tạo mới, nhân rồi cộng, quên nhân. |
| `s05-05` | hàng 7–13 viết cụ thể | **làm một phần** | Có liệt kê $x_r$; chưa nêu phần tử bị xóa (a ở $r=8$, 11). |
| `s05-05` | dòng "Cuối dòng" đặt 3/4 cạnh 0,768 | **làm một phần** | Có số, chưa có lời giải thích và chưa có "giữ nhiều nhất 2 điểm". |
| `s05-06` | nhãn "Bất biến:" và bước quy nạp | **làm một phần** | Có nhãn, nhưng chỉ ghi "quy nạp theo $r$", không có cách giữ bất biến. |
| `s05-06` | thay số $c=\theta=1/2$, nối với $10^8$ | **chưa làm** | Chỉ ghi trong trường Quyết định, không lên mặt trang. |
| `s05-06` | dòng "Diễn giải:" | **làm một phần** | Thiếu vế "có thể bỏ sót", là hệ quả trực tiếp của phần (a). |
| `s05-06` | sửa chỗ ghi chi phí lệch | **đã làm** | |
| `s05-07` | lời giải $r=4$ ghi đủ | **đã làm** | |
| `s05-07` | kiểm tra lại, nối về `s05-05` | **làm một phần** | Có "3 điểm < 8"; thiếu so sánh với $\theta=1/2$. |
| ngoài mạch | Linux ở trang ứng dụng mạch 1 | **đã làm** | Nay nằm ở `s01-13` (phần chung, mục 0.7). |
| phần chung 0.3 | ghi rõ "vòng rút gọn giữ listing, chạy tay" | **chưa làm** | |

Tóm lại: các đề xuất cho `s05-04` và `s05-05` được làm tốt. `s05-02` gần như chưa sửa, `s05-03` và `s05-06` mới sửa một nửa. Đó cũng chính là các trang còn chỗ "không rút ra được".

---

## Đối chiếu trình tự NT-DSFA-14

Trình tự hiện tại: giới hạn (`s05-01`) → ý tưởng và định nghĩa (`s05-02`) → bài toán con, ví dụ, tính chất (`s05-03`) → mã giả (`s05-04`) → chạy tay (`s05-05`) → đánh giá (`s05-06`) → bài tập (`s05-07`). Khung lớn đúng với một cải tiến lặp lại từ bước ý tưởng. Các chỗ lệch:

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| 1 | **Ghi loại vòng.** Mạch đi vòng rút gọn nhưng có thêm bài toán con, ví dụ, chạy tay và định lý có chứng minh, tức kiểu "rút gọn mở rộng" như AMS và Count-Min. Mục 0.3 của phần chung ghi rõ "giữ listing, chạy tay" cho AMS và Count-Min, còn với PHẦN-TỬ-PHỔ-BIẾN chỉ ghi "vòng rút gọn có định lý". Cần ghi cho đồng bộ. | phần chung 0.3 | nhẹ |
| 2 | **Thứ tự trong bước bài toán.** Dòng bài toán ("điểm $\ge\theta$") đứng trước dòng định nghĩa "điểm". Nên xếp: định nghĩa điểm → bài toán → bảng ví dụ → tính chất. | `s05-03` | nhẹ |
| 3 | **Thiếu cách làm hiển nhiên.** Bước tính chất phải cho thấy vì sao không giữ hết điểm, tức "giữ hết tốn $d$ số". Mặt trang chưa có câu này. | `s05-03`/`s05-04` | vừa |
| 4 | **Chạy tay chỉ chia bước ở hàng 3.** Hàng 14 là hàng của câu hỏi, mà câu hỏi kiểm đúng thứ tự *nhân suy giảm* rồi *cộng điểm*, vậy mà ô của hàng này gộp thành "a:3/2" và bỏ mất giá trị trung gian a:1/2. | `s05-05` | vừa |
| 5 | **"Lời giải:" không phải lượt cuối.** Phần chung, mục 2, quy định dòng "Lời giải:" là fragment cuối. Ở đây nó hiện ở lượt 9, còn lượt 10 hiện tiếp hàng 15. Cần ghi đây là ngoại lệ trong trường Quyết định, hoặc đổi cách xếp (xem đề xuất). | `s05-05` | nhẹ |
| 6 | **Bất biến chưa có cách giữ.** Có hai bất biến: (i) sau *xóa dưới ngưỡng*, mọi điểm giữ $\ge\theta$; (ii) điểm giữ $\le$ điểm thật, nhờ *nhân suy giảm* và *cộng điểm* làm đúng như truy hồi, điểm tạo mới bằng $1\le D_r(u)$, và phép xóa không đổi các điểm còn lại. Mặt trang chỉ có nhãn của (ii) kèm chữ "quy nạp". | `s05-06` | nặng |
| 7 | **Đánh giá thiếu thời gian xấu nhất và vai trò của suy giảm.** Thời gian $O(\Lambda)$ ở `s05-04` và cận bộ nhớ ở `s05-06` chưa được ghép lại thành "mỗi phần tử tới $1/(c\theta)$ phép nhân". Chưa so cận 4 với thực tế 2. Thiếu dòng "bỏ *nhân suy giảm* thì giữ $r$ điểm" (ghi chú có nêu). | `s05-06` | vừa |
| 8 | **Cài đặt.** Vòng rút gọn được phép bỏ bước này, còn bảng băm đã ở ghi chú diễn giả. Có thể ghi "bảng băm" ngay trong `<pre>`, không tốn số đếm. | `s05-04` | đạt |
| 9 | **Ứng dụng.** Linux đã được nêu một lần ở `s01-13`, và mạch 5 không có trang ứng dụng riêng. | — | đạt |
| 10 | **Bài tập cuối mạch.** Đúng vị trí, có lời giải trên mặt trang. | `s05-07` | đạt |

---

## Đề xuất theo trang

Không thêm trang. Mạch vẫn 8 trang, phần giảng vẫn 72/72. Số đếm ghi dưới đây là ước lượng theo quy tắc ở phần chung, mục 2; người viết deck phải đo lại bằng `deck_lint.py`.

### `s05-01` (trang có hình, trần 30; hiện khoảng 30)
- Đổi dòng 2 thành: "Mỗi sản phẩm một dòng bit, một DGIM: $10^8$ cái, 26,6 GB." Thêm khoảng 2 token.
- Đổi câu hỏi thành "**Câu hỏi:** sản phẩm nào gần đây được mua nhiều?" Không đổi số token.
- Để bù 2 token, rút dòng 3 thành "Cửa sổ một tuần chọn B; $0{,}9^i$ chọn A." Lời giải thích "A bán đều mười tuần" đưa vào hình.
- **H16:** thay hai nhãn "A: 6,51", "B: 2" bằng hai nhãn đặt ở cuối hai hàng hồ sơ trọng số: "A 1 < B 2" ở hàng cửa sổ, "A 6,51 > B 2" ở hàng $0{,}9^i$. Vẫn 7 nhãn. Sinh viên đọc được kết quả của hai cách cân ngay trên hai hàng.

### `s05-02` (trang có hình, trần 30; hiện khoảng 30): sửa trước hết
- Đổi dòng "Trực quan." thành "**Trực quan.** Không cắt, không nhớ phần tử rời đi." Đây là lợi ích so với DGIM. Con số 0,35 đã có trên nhãn H17.
- Rút chú giải thành "(1) tổng cũ giảm · (2) mới" để bù token.
- Viết thêm ngay trong dòng thay số hiển thị (công thức hiển thị không tính số đếm): $c=0{,}1\ (\text{hai phim}),\ x_i=1:\ D_r=10(1-0{,}9^r)<10=1/c$. Dòng này nối với `s05-01` và đưa "$1/c$" lên trang trước khi `s05-03` dùng tới.
- Tên "hằng số suy giảm" và câu "$c$ lớn thì quên nhanh" để ở ghi chú diễn giả, nếu trang hết chỗ.
- **Việc của sinh viên:** nhãn "cùng tổng 10" đã cho sẵn đáp án của việc hiện tại. Đổi thành "chọn $c$ để có cùng tổng với cửa sổ 100" (đáp án $c=0{,}01$). Việc này kiểm đúng ý "$1/c$ đóng vai độ dài cửa sổ".

### `s05-03` (trang chữ, trần 40; hiện khoảng 35)
- **Thứ tự:** định nghĩa điểm → bài toán → bảng → tính chất.
- **Dòng điểm:** "Điểm (score) $D_r(u)$: $D_r$ của dòng bit của $u$ (1 khi $x_i=u$)." Cách gọi "dòng bit của $u$" đã quen từ mạch 1 và mạch 4. Nó cũng nối thẳng với `s05-01`: cùng một dòng bit, DGIM tóm thành nhiều thùng, còn cách mới tóm thành một số.
- **Bài toán:** "Phần tử phổ biến (popular elements): điểm $\ge$ ngưỡng $\theta$."
- **Bảng:**
  - Thêm một dòng ngay trên bảng: "Dòng: $\mathrm{a,b,c,b,d,a,c,d,a,b,d,c,a,a,b}$". Chỉ khoảng 2 token.
  - Thay hàng "tuổi cuối" bằng hàng "tuổi" ghi đủ các tuổi: a: 1, 2, 6, 9, 14; b: 0, 5, 11, 13; c: 3, 8, 12; d: 4, 7, 10. Ô chỉ có số nên không tính vào số đếm, và tuổi nhỏ nhất vẫn là "tuổi cuối".
  - Nhãn hàng điểm: "$D_{15}(u)=\sum2^{-\text{tuổi}}$".

  Nhờ vậy sinh viên tự tính được $0{,}768=2^{-1}+2^{-2}+2^{-6}+2^{-9}+2^{-14}$, và thấy b đứng đầu vì có tuổi 0.
- **Tô ô:** viền đậm hai ô 1,032 và 0,768, là hai điểm $\ge\theta=1/2$.
- **Dòng tính chất:** "Mỗi vị trí góp trọng số cho đúng một phần tử: tổng điểm $<1/c$ như `s05-02`; dưới $1/(c\theta)$ phần tử đạt." Nếu số đếm vượt 40, bỏ cụm "như `s05-02`" và để người giảng nói.

### `s05-04` (listing, chữ ngoài `<pre>` trần 40; hiện khoảng 32)
- Đổi dòng ý tưởng thành "Giữ hết tốn $d$ số. Chỉ giữ điểm $\ge\theta$; xóa rồi tạo lại thì mất phần cũ." Thêm khoảng 4 token. Đây là bước "hai nấc" còn thiếu trong phần ý đồ.
- **Trong `<pre>`** (không tính số đếm):
  - Đổi "điểm ← bảng rỗng" thành "điểm ← bảng băm rỗng".
  - Ngắt chú thích `▷` thống nhất cho ba dòng gọi: hoặc cả ba nằm cuối dòng, hoặc cả ba xuống dòng thụt vào. Hiện chỉ CỘNG-ĐIỂM nằm cùng dòng.
  - Thêm "(mới)" vào chú thích của XÓA-DƯỚI-NGƯỠNG cho đối xứng với (1), (2).

### `s05-05` (trang ▶)
- **Hàng 7–13:**
  - cột "xóa": "$x_{r-2}$ (a ở $r=8$, 11)";
  - cột "giữ": "$x_{r-1}{:}\,1/2$, $x_r{:}\,1$".

  Tôi đã kiểm: với mọi $r$ từ 7 tới 13, phần tử bị xóa đúng là $x_{r-2}$.
- **Hàng 14 chia ba lượt** như hàng 3:
  1. *nhân suy giảm*: a:1/2, c:1/4;
  2. *cộng điểm*: a:3/2, cùng lượt với dòng "Lời giải:";
  3. *xóa dưới ngưỡng*: c.

  Tổng thành 12 lượt. Thứ tự này khớp đúng câu hỏi.
- **Dòng cuối:** "Cuối dòng: a $3/4<0{,}768$ (xóa ở $r=3,8,11$), b $1<1{,}032$; giữ nhiều nhất 2."
- **Trường Quyết định:** ghi ngoại lệ NT33: "Lời giải:" đi cùng bước *cộng điểm* của hàng 14, sau đó còn hàng 15.

### `s05-06` (trang tính đúng, trần 50; hiện khoảng 48): viết lại để không vượt trần
1. "**Định lý.** (a) $\widehat D_r(u)\le D_r(u)$; (b) dưới $1/(c\theta)$ điểm được giữ." (khoảng 10)
2. "**Bất biến:** điểm giữ $\le$ điểm thật. Giữ từ trước: nhân, cộng như truy hồi; tạo mới: $1\le D_r(u)$." (khoảng 17)
3. Công thức hiển thị giữ nguyên, chú giải "(1) mỗi điểm $\ge\theta$ · (2) cả điểm không giữ". (khoảng 9)
4. "$c=\theta=1/2$: cận 4, chạy tay giữ 2; $c=10^{-6}$: dưới $2\cdot10^6$ điểm." (khoảng 11)

Tổng khoảng 47.
- Ba ý chuyển xuống ghi chú diễn giả:
  - xóa không đổi các điểm còn lại;
  - bỏ *nhân suy giảm* thì giữ $r$ điểm;
  - $2\cdot10^6$ là dưới 2% của $10^8$ sản phẩm, đồng thời trả lời câu hỏi ở `s05-01`.
- Ý "có thể bỏ sót" đã nằm ở dòng cuối `s05-05`. Nếu đo xong còn chỗ, thêm "**Diễn giải:** báo thì đúng; có thể sót."
- **Việc của sinh viên:** đổi thành "tính cận khi $c=\theta=1/2$ rồi so với `s05-05`". Đáp án của việc hiện tại ($c=10^{-6}$) đã in sẵn trên trang.

### `s05-07`
- Thêm hàng "1–2 | như ví dụ | —" để lời giải đủ "sau mỗi bước".
- Viền đậm hai ô bằng đúng ngưỡng: a:1/4 ở $r=3$ và c:1/4 ở $r=5$.
- Đổi dòng kiểm tra thành "Kiểm tra: 3 điểm < 8; với $\theta=1/2$, $r=5$ chỉ giữ b, d." Câu này nối với hàng 5 của `s05-05`.

### Phần chung, mục 0.3
Ghi cho PHẦN-TỬ-PHỔ-BIẾN: "vòng rút gọn, giữ listing, chạy tay và định lý chính", như đã ghi cho AMS và Count-Min.

## Ngân sách trang

| Thay đổi | Trang thêm |
|---|---|
| Hàng "tuổi" và dòng mười lăm phần tử ở `s05-03` (thay cho H19) | 0 |
| Chia lượt hàng 14 của `s05-05` | 0 |
| Viết lại `s05-02`, `s05-06` trong trần | 0 |
| **Phần giảng** | vẫn **72/72** |

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |

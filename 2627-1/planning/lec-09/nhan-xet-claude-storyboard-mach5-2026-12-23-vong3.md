# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Cửa sổ suy giảm mũ và phần tử phổ biến", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `a46d209` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Rà soát vòng 3: storyboard mạch 5 "Cửa sổ suy giảm mũ và phần tử phổ biến" (Bài 09)

Tôi đã đọc `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md` và §5 của `ghi-chu.md`. Tôi chạy tay lại bảng vết `s05-05` và bài tập `s05-07`, rồi tính lại bốn điểm ở `s05-03` từ hàng "tuổi". Mọi số trên mặt trang khớp với ghi chú. Ở mỗi $r$ từ 7 tới 13, phần tử bị xóa đúng là $x_{r-2}$, vì ba phần tử liên tiếp luôn khác nhau. Trong báo cáo, mã trang viết gọn `s05-0x`, tức `lec09-s05-0x`.

---

## Kể lại như sinh viên

*(Tôi chỉ dựa vào mục "Mặt trang" của tám trang và hai hình H16, H17.)*

### 1. Ý đồ của phần này

Một cửa hàng muốn biết sản phẩm nào đang được mua nhiều (`s05-01`). Dùng một DGIM cho mỗi sản phẩm thì $10^8$ sản phẩm tốn 26,6 GB. Cửa sổ một tuần lại "cắt" cứng: nó xếp phim B trên phim A dù A bán đều mười tuần (H16). Mạch thay cửa sổ cắt bằng trọng số giảm dần theo tuổi, cập nhật bằng một phép nhân và một phép cộng. Mỗi phần tử có một "điểm", và thuật toán chỉ giữ các điểm từ ngưỡng trở lên. Lời mở mạch ở `s05-00` hứa rằng số điểm phải giữ ít, bất kể có bao nhiêu sản phẩm. Sau đó là chạy tay, định lý chặn số điểm, và bài tập.

Ba chỗ sinh viên vẫn không tự kể được:
- **Vì sao chỉ đổi cách cân vẫn chưa đủ, mà phải thêm ngưỡng.** Giữ điểm cho mọi sản phẩm vẫn tốn $10^8$ số. Mặt trang không có câu "giữ hết tốn $d$ số". Đọc xong `s05-02`, sinh viên dễ nghĩ cửa sổ suy giảm một mình đã giải xong bài toán bộ nhớ. → *không rút ra được từ trang chiếu (`s05-02`, `s05-03`, `s05-04`).* Đây là câu đã đề xuất ở vòng trước và vẫn chưa làm.
- **Câu trả lời cuối cho $10^8$ sản phẩm.** `s05-06` ghi "$c=10^{-6}$: dưới $2\cdot10^6$ điểm", nhưng không đặt con số này cạnh $10^8$. Trang cũng không nói vì sao chọn $c=10^{-6}$ (vì $1/c$ đóng vai độ dài cửa sổ). → *kể lại được một phần (`s05-06`).* Lời mở mạch "bất kể số sản phẩm" bù được một phần.
- **Vì sao mỗi sản phẩm cần một DGIM.** Câu nối "mỗi sản phẩm là một dòng bit" chỉ xuất hiện ở `s05-03`, muộn hai trang. Sinh viên đã học mạch 4 thì đoán được. → *kể lại được một phần (`s05-01`).*

### 2. Từng phương pháp

**(a) Cửa sổ suy giảm mũ (`s05-02`)**
- *Ý tưởng:* phần tử càng cũ càng nhẹ, nhưng không bao giờ bị cắt hẳn. Kể lại được.
- *Cách làm:* nhân tổng cũ với một hệ số nhỏ hơn 1, rồi cộng giá trị mới. Kể lại được nhờ hai nhãn (1), (2).
- *Vì sao giải được vấn đề:* "không cắt" kể lại được, nhờ H17 (tuổi 10 còn 0,35) và hàng $0{,}9^i$ trên H16.
- *Khác DGIM ở đâu:* trang chỉ ghi "không nhớ phần tử rời đi". Câu này vấp ngay với "Không cắt" đứng trước nó: nếu không cắt thì phần tử nào rời đi? Ý thật là "không cần biết phần tử nào ra khỏi cửa sổ, và mỗi dòng chỉ giữ một số thay cho nhiều thùng". Trang không nói ra ý đó. → *không rút ra được (`s05-02`).*
- *Ký hiệu $x_i$:* ở đây là một số, còn ở các mạch trước là một phần tử. Sinh viên chỉ đoán được qua dòng "$x_i=1$".

**(b) Điểm và phần tử phổ biến (`s05-03`)**
- *Ý tưởng:* điểm của một phần tử là tổng trọng số của những vị trí mang phần tử đó. Kể lại được nhờ cụm "dòng bit “$x_i=u$”".
- *Tính lại:* hàng "tuổi" cho phép tính $0{,}768=2^{-1}+2^{-2}+2^{-6}+2^{-9}+2^{-14}$. Lý do b đứng đầu (tuổi 0, nặng 1) kể lại được. Tốt.
- *Ngưỡng $\theta$:* hai ô viền đậm "điểm $\ge\theta=1/2$", nhưng giá trị $\theta=1/2$ không có chữ nào trên mặt trang. Mô tả "trình bày" chỉ nằm trong storyboard. Chữ "ngưỡng" cũng không xuất hiện. → *không rút ra được (`s05-03`).*
- *Dòng tính chất:* "Mỗi vị trí góp cho một phần tử: tổng $<1/c$" đọc được, nhưng nói tắt ("góp" cái gì?). Có một bẫy: sinh viên cộng bốn ô của bảng được $0{,}768+1{,}032+0{,}129+0{,}071=2{,}000$, tức bằng đúng $1/c=2$. Con số này mâu thuẫn với "$<1/c$" vì làm tròn; tổng thật là $2(1-2^{-15})$. → *kể lại được một phần, có chỗ gây hiểu sai (`s05-03`).*

**(c) PHẦN-TỬ-PHỔ-BIẾN (`s05-04`, `s05-05`)**
- *Ý tưởng:* chỉ giữ điểm từ $\theta$ trở lên; giá phải trả là điểm bị xóa rồi tạo lại sẽ mất phần cũ. Kể lại được.
- *Các bước:* nhân mọi điểm, cộng 1 hoặc tạo điểm 1, xóa các điểm dưới ngưỡng. Kể lại được. Nhãn (1), (2), (mới) trong `▷` nối listing với truy hồi ở `s05-02`.
- *Vì sao giải được vấn đề:* "dưới $1/(c\theta)$ phần tử đạt" (`s05-03`) cùng định lý (`s05-06`). Kể lại được.
- *Khác cách giữ mọi điểm:* → *không rút ra được (`s05-04`)*, vì thiếu câu "giữ hết tốn $d$ số".
- *Bảo đảm của đầu ra:* phần tử được báo ra chắc chắn có điểm thật $\ge\theta$, nhưng có thể sót phần tử phổ biến. Không trang nào của mạch 5 nói câu này. Trường "Quyết định" của `s05-06` cho rằng ý này nằm ở dòng cuối `s05-05`, nhưng dòng đó chỉ ghi hai cặp số. → *không rút ra được (`s05-05`, `s05-06`).*
- *Bảng vết:*
  - Hàng 1–6, 14, 15 và câu hỏi kể lại được.
  - Hàng 7–13 cho quy luật "$x_{r-2}$ bị xóa". Muốn biết a bị xóa ở $r=8$, $r=11$ và được tạo lại ở $r=13$, sinh viên phải tự dò từng $r$. Vì vậy câu "Cuối dòng: a $3/4<0{,}768$" chưa kèm được lý do. → *kể lại được một phần (`s05-05`).*

### 3. Từng công thức

- **$D_r=\sum x_{r-i}(1-c)^i=(1-c)D_{r-1}+x_r$ (`s05-02`).** $x_{r-i}$ là giá trị có tuổi $i$, $(1-c)^i$ là trọng số của nó; (1) là tổng cũ bị giảm, (2) là giá trị mới. Kể lại được.
- **$c=0{,}1$, $x_i=1$: $D_r=10(1-0{,}9^r)<10=1/c$ (`s05-02`).** Dòng toàn số 1 có tổng tăng dần tới 10 mà không đạt; 10 chính là $1/c$; nhãn "cùng tổng 10" cho thấy $1/c$ đóng vai độ dài cửa sổ. Kể lại được. Chữ "hai phim" chỉ ghi trong mô tả của storyboard, không chắc nằm trên trang.
- **$D_r(u)$ và bảng điểm (`s05-03`).** Kể lại được, trừ chỗ thiếu giá trị $\theta$ (đã nêu).
- **"Tổng $<1/c$, dưới $1/(c\theta)$ phần tử đạt" (`s05-03`).** Kể lại được, nhưng có bẫy làm tròn 2,000 và chưa có dòng thay số "$\theta=1/2$: dưới 4 phần tử đạt; bảng có 2".
- **$\Lambda\theta\le\sum\widehat D\le\sum D<1/c$ (`s05-06`).**
  - Vế trái: mỗi điểm được giữ $\ge\theta$. Kể lại được.
  - Dấu "≤" ở giữa: dòng "Bất biến" nay nói rõ cách giữ (nhân, cộng như truy hồi; tạo mới bằng $1\le D_r(u)$). Kể lại được.
  - Nhãn (2) "cả điểm không giữ": kể lại được.
- **$O(\Lambda)$ mỗi phần tử (`s05-04`).** Đọc được. Nhưng không trang nào ghép nó với cận $\Lambda<1/(c\theta)$ thành chi phí xấu nhất. Với $c=10^{-6}$, đó là tới $2\cdot10^6$ phép nhân cho mỗi lượt mua, một con số sinh viên sẽ hỏi.

**Kết luận phần kể lại:** ý 3 gần đủ, ý 2 còn hai lỗ (khác cách giữ hết; đầu ra báo đúng nhưng có thể sót), ý 1 còn thiếu nấc "giữ hết tốn $d$ số".

---

## Đề xuất vòng trước đã được thực hiện đến đâu

| Trang | Đề xuất vòng trước | Trạng thái | Nhận xét |
|---|---|---|---|
| `s05-01` | "mỗi sản phẩm một dòng bit, một DGIM" | **chưa làm** | Vẫn chỉ "Mỗi sản phẩm một DGIM". |
| `s05-01` | "gần đây" trong câu hỏi | **chưa làm** | "Đang" tạm thay được. |
| `s05-01` | nhãn hai kết quả ở cuối hai hàng hồ sơ của H16 | **đã làm tốt** | Đọc được kết quả của hai cách cân ngay trên hai hàng. |
| `s05-02` | dòng "Trực quan." nói lợi ích so với DGIM | **làm một phần** | "Không nhớ phần tử rời đi" vấp với "Không cắt"; thiếu ý "một số thay cho nhiều thùng". |
| `s05-02` | rút chú giải; "$=1/c$" vào dòng thay số | **đã làm tốt** | Nhờ vậy `s05-03` dùng $1/c$ có cơ sở. |
| `s05-02` | ghi "(hai phim)" trong dòng thay số | **không rõ** | Chỉ có trong mô tả, công thức không mang chữ đó. |
| `s05-02` | việc "chọn $c$ cho cửa sổ 100" | **đã làm tốt** | Đáp án không in sẵn trên trang. |
| `s05-03` | thứ tự định nghĩa điểm, bài toán, bảng, tính chất | **đã làm tốt** | |
| `s05-03` | cụm "dòng bit “$x_i=u$”" | **đã làm tốt** | |
| `s05-03` | dòng mười lăm phần tử, hàng "tuổi" đủ | **đã làm tốt** | Sinh viên tính lại được 0,768. |
| `s05-03` | viền đậm hai ô $\ge\theta$ | **làm một phần** | Có viền, nhưng $\theta=1/2$ không lên mặt trang. |
| `s05-03` | "ngưỡng $\theta$"; "góp trọng số cho đúng một phần tử" | **chưa làm** | |
| `s05-04` | "Giữ hết tốn $d$ số." | **chưa làm** | Chỗ thiếu quan trọng nhất của phần ý đồ. |
| `s05-04` | bảng băm, chú thích `▷` thống nhất, "(mới)" | **đã làm tốt** | |
| `s05-05` | hàng 7–13 theo $x_{r-2}$, $x_{r-1}$, $x_r$ | **làm một phần** | "a ở $r=8$, 11" chỉ ghi trong trường Quyết định, không lên trang. |
| `s05-05` | hàng 14 chia ba lượt | **làm một phần** | Phần fragment có lượt *nhân suy giảm* hiện "a:1/2", nhưng ô trên mặt trang chỉ ghi "c:1/4, a:3/2". Hai chỗ mâu thuẫn, và khi hiện hết thì trang không còn đủ mọi bước như NT23 yêu cầu. |
| `s05-05` | dòng cuối có lý do và "giữ nhiều nhất 2" | **làm một phần** | Có "giữ nhiều nhất 2"; chưa có "a tạo lại ở $r=13$". |
| `s05-05` | ghi ngoại lệ NT33 | **đã làm** | Bảng mạch ở phần chung vẫn ghi "lượt 9", trong khi "Lời giải:" nay ở lượt 10. |
| `s05-06` | bất biến kèm cách giữ | **đã làm tốt** | Chỗ tiến bộ lớn nhất của vòng này. |
| `s05-06` | dòng số nối với chạy tay | **đã làm** | Thiếu $10^8$. |
| `s05-06` | đổi việc của sinh viên thành "tính cận rồi so với chạy tay" | **đã làm, nhưng sinh lỗi** | Dòng số trên cùng trang in sẵn "cận 4, chạy tay giữ 2", đúng là đáp án của việc này. Lỗi bắt nguồn từ chính đề xuất vòng trước. |
| `s05-06` | "Diễn giải: báo thì đúng; có thể sót" nếu còn chỗ | **chưa làm** | Ý này không còn chỗ nào trên mặt trang của mạch 5. |
| `s05-07` | hàng 1–2, viền hai ô bằng ngưỡng | **đã làm tốt** | |
| `s05-07` | so với $\theta=1/2$ | **chưa làm** | Thay bằng "điểm bằng $\theta$ được giữ", cũng hợp lý. |
| phần chung 0.3 | "vòng rút gọn, giữ listing, chạy tay và định lý" | **chưa làm** | |

**Tóm lại:** `s05-03` và `s05-06` tiến rõ. Hai đề xuất nặng nhất ("giữ hết tốn $d$ số" và câu "báo đúng, có thể sót") vẫn chưa lên trang. `s05-05` có một mâu thuẫn mới giữa ô bảng và phần fragment.

---

## Đối chiếu trình tự NT-DSFA-14

Trình tự hiện tại: giới hạn (`s05-01`) → ý tưởng và định nghĩa cửa sổ (`s05-02`) → bài toán con, ví dụ, tính chất (`s05-03`) → ý tưởng một câu và mã giả (`s05-04`) → chạy tay (`s05-05`) → đánh giá (`s05-06`) → bài tập (`s05-07`). Khung đúng với một cải tiến lặp lại từ bước ý tưởng, đi theo vòng rút gọn mở rộng (có thêm bài toán con, chạy tay, định lý).

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| 1 | **Tính chất chưa cho thấy cách làm hiển nhiên thất bại.** Bước tính chất phải nói vì sao không giữ hết điểm ("giữ hết tốn $d$ số") rồi mới tới "dưới $1/(c\theta)$ đạt". | `s05-03`/`s05-04` | vừa |
| 2 | **Bài toán con thiếu phần đầu ra.** "Phần tử phổ biến: điểm $\ge\theta$" là định nghĩa. Bài toán cần nói thêm: sau mỗi phần tử, liệt kê các phần tử đó cùng điểm. Thiếu cả chữ "ngưỡng". | `s05-03` | nhẹ |
| 3 | **Đánh giá thiếu tốt nhất, xấu nhất và bộ nhớ trong một bước.** Chưa ghép $O(\Lambda)$ với $\Lambda<1/(c\theta)$. Tốt nhất là $\Lambda=1$, khi dòng chỉ có một phần tử. Ghi chú có "nhiều nhất $\Lambda+1$ cặp trong một bước". Trường hợp trung bình không có trong ghi chú, nên ghi "không xét". | `s05-04`, `s05-06` | vừa |
| 4 | **Đánh giá thiếu nghĩa của bảo đảm.** Hệ quả của (a) là "báo ra thì đúng, có thể sót", và hệ quả này không lên trang. | `s05-06` | vừa |
| 5 | **Chạy tay: ô hàng 14 thiếu giá trị trung gian.** Mặt trang và phần fragment ghi khác nhau. | `s05-05` | vừa |
| 6 | **Ghi lượt "Lời giải:" lệch.** Bảng mạch (phần chung, mục 1) ghi "lượt 9", còn trang ghi lượt 10. | phần chung | nhẹ |
| 7 | **Ghi loại vòng.** Mục 0.3 vẫn chỉ ghi "vòng rút gọn có định lý". | phần chung | nhẹ |
| 8 | **Cài đặt.** Được phép bỏ ở vòng rút gọn; bảng băm đã nằm trong `<pre>`. | `s05-04` | đạt |
| 9 | **Ứng dụng.** Linux (tải trung bình) nêu một lần ở `s01-13`, mạch 5 không lặp lại. Ghi chú diễn giả `s05-02` nên nhắc lại `s01-13` một câu, vì truy hồi trên trang này chính là công thức của Linux. | — | đạt |
| 10 | **Bài tập cuối mạch.** Đúng vị trí, có "Lời giải:". | `s05-07` | đạt |

**Lệch đồng bộ trong storyboard** (người dựng deck có thể lấy nhầm chữ):
- Mục 4 (công thức trung tâm) và mục 5 (H17) vẫn ghi dòng "Trực quan." của `s05-02` là "Không cắt; tuổi 10 còn 0,35", khác mặt trang.
- Mục 4 ghi `s05-06` có "Trực quan. Tổng trọng số bị chặn…" và nhãn "(2) tổng trọng số", nhưng mặt trang đã thay bằng dòng bất biến và nhãn "cả điểm không giữ".
- Mục 4 ghi Mệnh đề 09.37(c) "ở ghi chú diễn giả", nhưng nó đã lên mặt trang `s05-03`.
- Bảng listing ở mục 4 ghi PHẦN-TỬ-PHỔ-BIẾN 9 dòng; nay cột trái có 10 dòng, vì ba chú thích `▷` xuống dòng.

---

## Đề xuất theo trang

Không thêm trang. Mạch vẫn 8 trang, phần giảng vẫn 72/72. Số đếm là ước lượng; cần đo lại bằng `deck_lint.py`.

### `s05-01` (có hình, trần 30)
- Dòng 2: "Mỗi sản phẩm một dòng bit, một DGIM: $10^8$ cái, 26,6 GB." (thêm khoảng 2 token).
- Để bù, dòng 3 bỏ chữ "trọng số", vì nhãn H16 đã ghi: "Cửa sổ một tuần chọn B; $0{,}9^i$ chọn A." (bớt 2 token).
- "**Câu hỏi:**" ở trang này không có "Lời giải:", nên dễ bị đọc nhầm là câu hỏi của mạch (NT33, câu hỏi thật ở `s05-05`). Nên viết thành câu thường: "Cửa hàng hỏi: sản phẩm nào gần đây được mua nhiều?" Câu trả lời đặt ở `s05-06` (xem dưới).

### `s05-02` (có hình, trần 30): sửa dòng "Trực quan."
- Đổi thành "**Trực quan.** Không biên cắt; mỗi dòng chỉ một số, không thùng." Câu này bỏ chỗ vấp "rời đi" và nói đúng điểm khác DGIM.
- Rút chú giải còn "(1) cũ giảm · (2) mới" để bù token.
- Ý "không cần biết phần tử nào rời cửa sổ" đưa vào ghi chú diễn giả, cùng câu nhắc Linux ở `s01-13`.
- Ghi rõ trong công thức hiển thị: $c=0{,}1\ (\text{hai phim}),\ x_i=1:\ \ldots$ (công thức hiển thị không tính vào số đếm).

### `s05-03` (trang chữ, trần 40)
- Nhãn hàng điểm đổi thành "$D_{15}(u)$, $c=\theta=1/2$". Giá trị ngưỡng nay lên trang, và hai ô viền đậm có lý do.
- Dòng bài toán: "Phần tử phổ biến (popular elements): điểm $\ge$ ngưỡng $\theta$." (thêm 1 token).
- **Thêm cột "tổng"** vào bảng. Ô chỉ có số nên gần như không tính vào số đếm.
  - Hàng $f_u$: "15".
  - Hàng tuổi: để trống.
  - Hàng điểm: "$2(1-2^{-15})<2$".

  Cột này là hình trực quan rẻ nhất cho tính chất: tần suất cộng lại thành $r$ và tăng mãi, còn điểm cộng lại luôn dưới $1/c$. Nó cũng gỡ bẫy làm tròn 2,000.
- Dòng tính chất: "Mỗi vị trí góp trọng số cho đúng một phần tử: tổng $<1/c$; dưới $1/(c\theta)=4$ phần tử đạt." Phần "$=4$" là dòng thay số, nối thẳng với hai ô viền đậm.

### `s05-04` (listing, chữ ngoài `<pre>` khoảng 27/40, còn chỗ)
- Dòng ý tưởng: "**Giữ hết tốn $d$ số.** Chỉ giữ điểm $\ge\theta$; xóa rồi tạo lại thì mất phần cũ." (thêm khoảng 4 token). Đây là nấc còn thiếu của phần ý đồ.
- Dòng chi phí: "Mỗi phần tử $O(\Lambda)$ phép tính; xấu nhất $\Lambda<1/(c\theta)$ (định lý sau), tốt nhất $\Lambda=1$." (thêm khoảng 6 token). Dòng này đóng lỗ "tốt nhất, xấu nhất".

### `s05-05` (trang ▶, còn khoảng 10 token)
- **Ô "nhân, cộng" của hàng 14:** "$\mathrm c{:}\,1/4$, $\mathrm a{:}\,1/2$, rồi $\mathrm a{:}\,3/2$", cùng kiểu với hàng 1–2. Ô này khớp ba lượt fragment, và khi hiện hết thì trang chứa đủ mọi bước.
- **Dòng cuối:** "Cuối dòng: $\mathrm a{:}\,3/4<0{,}768$ (xóa ở $r=3,8,11$; tạo lại ở $r=13$), $\mathrm b{:}\,1<1{,}032$; giữ nhiều nhất 2." Sinh viên đọc được ngay lý do của "mất phần cũ".
- **Tùy chọn:** hàng 7–13, cột "xóa" ghi "$x_{r-2}$ (có $\mathrm a$ ở $r=8$, 11)" thay cho phần ngoặc ở dòng cuối, nếu số đếm chặt.
- **Phần chung, mục 1:** sửa "lượt 9" thành "lượt 10".

### `s05-06` (tính đúng, trần 50): đưa số vào bảng để có chỗ cho phần diễn giải
1. Dòng định lý: giữ nguyên.
2. Dòng bất biến: bỏ chữ "bằng": "…; tạo mới $1\le D_r(u)$."
3. Chú giải: "(1) mỗi điểm $\ge\theta$ · (2) cả điểm không giữ" (bớt 2 token).
4. **Thêm:** "**Diễn giải:** báo ra thì điểm thật $\ge\theta$; có thể sót." (khoảng 10 token). Đây là hệ quả của (a), và là bảo đảm người dùng nhận được.
5. **Thay dòng số bằng bảng** `$c$ | $\theta$ | cận $\Lambda$ | so với`:
   - $1/2$ | $1/2$ | 4 | chạy tay giữ 2;
   - $10^{-6}$ | $1/2$ | $2\cdot10^6$ | $10^8$ sản phẩm.

   Ô số không tính vào số đếm. Hàng 2 trả lời câu hỏi mở mạch ở `s05-01`.

Tổng ước lượng khoảng 48–50; cần đo lại. Nếu vượt, bỏ cột "so với" của hàng 1, vì `s05-05` đã có "giữ nhiều nhất 2".
- **Việc của sinh viên:** đáp án hiện tại đã in trên trang. Đổi thành "với $c=10^{-6}$, $\theta=1/10$: cận bao nhiêu, bằng mấy phần trăm của $10^8$?" (đáp án $10^7$, 10%). Việc mới kiểm đúng sự đánh đổi: ngưỡng thấp thì tốn bộ nhớ hơn.
- Ghi chú diễn giả có thể thêm một câu: nhân mọi điểm ở mỗi bước tốn tới $1/(c\theta)$ phép nhân. Không đưa cách làm khác (như hệ số nhân chung) lên mặt trang, vì ghi chú bài giảng không có.

### `s05-07`
- Dòng kiểm tra: "Kiểm tra: 3 điểm, dưới $1/(c\theta)=8$; $\theta=1/2$ chỉ giữ $\mathrm b$, $\mathrm d$ ở $r=5$; điểm bằng $\theta$ được giữ." Câu này nối với hàng 5 của `s05-05` và cho thấy ngưỡng thấp thì giữ nhiều hơn, khớp với việc mới ở `s05-06`.
- Theo NT-DSFA-16 c, "Lời giải:" hiện cùng lúc với đề. Ghi chú diễn giả nên dặn: cho sinh viên làm trên giấy trước khi chiếu trang này.

### Phần chung
- Mục 0.3: "PHẦN-TỬ-PHỔ-BIẾN …, vòng rút gọn, giữ listing, chạy tay và định lý chính".
- Đồng bộ mục 4 (ba hàng của mạch 5 và bảng listing) và mục 5 (khẳng định của H17) với mặt trang hiện tại.
- H20 `tk-pho-bien.svg` ở `s06-04`: dựng từ số của `s05-05` hàng 3 (a:1/4 dưới vạch $\theta=1/2$, gạch chéo "xóa"), để hình tổng kết dùng lại ví dụ chính của mạch như bốn hình còn lại.

## Ngân sách trang

| Thay đổi | Trang thêm |
|---|---|
| Cột "tổng", $\theta$ trên nhãn hàng (`s05-03`) | 0 |
| "Giữ hết tốn $d$ số", chi phí xấu nhất và tốt nhất (`s05-04`) | 0 |
| Ô hàng 14 và dòng cuối (`s05-05`) | 0 |
| Diễn giải và bảng số (`s05-06`) | 0 |
| **Phần giảng** | vẫn **72/72** |

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |

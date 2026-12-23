# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `216ee54` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà storyboard mạch 1 "Mở đầu", Bài 09, bản sau chỉnh sửa (vòng 3)

Trong báo cáo, mã trang viết tắt: `s01-06` là `lec09-s01-06`. Mã trang trùng với nhận xét trước, vì bản trước đã có 13 trang. Số đếm chữ trong báo cáo là ước lượng tay, cần đo lại bằng `deck_lint.py`.

---

## Kể lại như sinh viên

*Em chỉ đọc mục "Mặt trang" và hình dự kiến. Em không đọc ghi chú diễn giả, trường "Mục đích" hay "Quyết định".*

### 1. Ý đồ của phần này

Một trang web muốn đếm ba thứ: số IPv4 khác nhau, số yêu cầu của từng IP, và số yêu cầu của từng IP trong $10^9$ yêu cầu cuối. Đếm đúng thì tốn $2^{32}$ bit (512 MiB), một bộ đếm 30 bit cho mỗi IP, và $10^9$ bit (125 MB) cho mỗi IP. Câu hỏi đặt ra là nhớ ít hơn nhiều thì sai bao nhiêu (`s01-05`).

Phần này đi từ một dòng 15 phần tử với bốn câu hỏi đếm (`s01-06`), đặt tên $f_u$, $F_p$ (`s01-07`), rồi nêu hai bài toán. Mỗi bài toán có đặc tả, một ví dụ và một bảng hệ thống thật: đếm trên toàn dòng (`s01-08`–`s01-10`) và đếm bit 1 trong cửa sổ (`s01-11`–`s01-13`).

Những chỗ em chưa kể được:
- **Hàng giữa của bảng ở `s01-05`.** Em biết mỗi IP tốn 30 bit, nhưng không biết có bao nhiêu IP. Vì thế em không so được hàng này với 512 MiB và 125 MB: **không rút ra được từ trang chiếu (`s01-05`)**.
- **Vì sao $2^{32}$ bit.** Em đoán là "mỗi địa chỉ có thể một bit", nhưng trang không nói, và em cũng không chắc IPv4 có 32 bit (`s01-05`).
- **$F_2$ dùng để làm gì trong tình huống trang web.** Ba yêu cầu ở `s01-05` không có yêu cầu nào cần $F_2$. Bảng ứng dụng `s01-10` cũng không có hàng $F_2$. Trang `s01-09` chỉ nói $F_2$ "tách được hai dòng". Vì sao cần tách hai dòng thì **không rút ra được từ trang chiếu (`s01-05`, `s01-09`, `s01-10`)**.

### 2. Các phương pháp xuất hiện

Mạch 1 không có thuật toán chính. Em gặp các lời giải chính xác và tên các cấu trúc gần đúng.

**(a) Lời giải chính xác của bài toán 1** (`s01-05`, `s01-08`)
- **Ý tưởng:** nhớ mọi thứ đã gặp. Với $F_0$, giữ một bảng băm các phần tử đã gặp, hoặc một bit cho mỗi địa chỉ có thể ($2^{32}$ bit). Với số lần của từng IP, giữ mỗi IP một bộ đếm 30 bit.
- **Kể lại:** lần này em kể được, vì `s01-08` gộp hai cách vào một dòng và `s01-05` nói rõ mỗi hàng giữ gì.
- **Còn thiếu:** khi nào bảng băm nhỏ hơn véc-tơ bit (chẳng hạn khi chỉ có 1 000 IP), và vì sao `s01-05` chỉ ghi 512 MiB: **không rút ra được (`s01-08`)**.
- Trang không nói lời giải chính xác của $F_2$ (cộng bình phương các bộ đếm). Em đoán được từ `s01-07`.

**(b) Lời giải chính xác của bài toán 2** (`s01-11`, `s01-12`)
- **Từ H3 em kể được:**
  - cửa sổ 8 ô trượt sang phải;
  - bit 16 là 0, $y_8$ vẫn bằng 3;
  - bit 17 cũng là 0, nhưng bit 1 ở vị trí 9 rời cửa sổ, nên $y_8$ còn 2;
  - trong khi đó "tổng vẫn 5", nên bộ đếm tổng không đủ, phải nhớ vị trí.
- Đây là chỗ em kể rõ nhất trong mạch.
- **Đặc tả ở `s01-11` thì em kể không trọn:**
  - "dòng bit" xuất hiện mà không nói nó là câu (4) "$\mathrm a$ trong 8 vị trí cuối" đổi sang bit. Phải sang trang sau mới thấy nhãn "a ↦ 1": **không rút ra được từ `s01-11`**;
  - trang không có giới hạn bộ nhớ, nên em tưởng cứ giữ $N$ bit cuối là xong bài toán: **không rút ra được từ `s01-11`**;
  - $k$ khác $N$ ở chỗ nào, và vì sao cần trả lời mọi $k$: ví dụ chỉ có $k=N=8$, nên **không rút ra được (`s01-11`, `s01-12`)**.

**(c) Các cấu trúc trong hệ thống thật** (`s01-10`, `s01-13`)
- **`s01-10`:**
  - Cột "Cấu trúc gần đúng" cho em biết chúng *không* đếm đúng. Đã rõ hơn lần trước.
  - "HyperLogLog: đuôi dài nhất mỗi nhóm giá trị băm." Em chưa biết "đuôi" là gì, và không biết HyperLogLog liên quan gì tới Flajolet–Martin ở mục 2 của trang "Nội dung": **không rút ra được (`s01-10`)**.
  - "gộp ngày" là gộp cái gì vào cái gì: **không rút ra được (`s01-10`)**.
- **`s01-13`:**
  - Hai hàng Flink cho em thấy: lưu từng phần tử thì mỗi phần tử bị lưu $86\,400$ lần; gộp dần thì còn $86\,400$ giá trị.
  - $86\,400$ giá trị nghe nhỏ hơn nhiều so với 125 MB, nên em nghĩ `AggregateFunction` đã giải xong bài toán. Vì sao chưa xong: **không rút ra được (`s01-13`)**.
  - Hàng "nhân Linux | tải trung bình | trọng số giảm theo tuổi": em chỉ đoán nó dính tới "suy giảm mũ" ở mục 5 của trang "Nội dung". Nó là bài toán cửa sổ ở chỗ nào, và "giảm theo tuổi" làm thế nào: **không rút ra được (`s01-13`)**.

**(d) Flajolet–Martin, AMS, Count-Min, DGIM, suy giảm** (`s01-03`, `s01-04`): trang chỉ cho tên. Lưới hai cột cho em thấy hai nhánh của bài. Ở mạch mở đầu như vậy là đủ.

### 3. Các công thức chính

- **$\lceil\log_2(r+1)\rceil$ bit** (`s01-02`): em tính ra 30 bit cho $10^9$, và gặp lại số 30 ở `s01-05`. Đủ.
- **Cận hợp, độc lập, Markov** (`s01-02`): em đọc được từng vế. Mạch 1 không dùng chúng; một trang nhắc lại như vậy là chấp nhận được.
- **$F_p=\sum_u f_u^{\,p}$, $0^0=0$** (`s01-07`):
  - $f_u$ là số lần $u$ xuất hiện, $p$ là bậc, cộng trên mọi $u$. Em hiểu $0^0=0$ là để phần tử vắng mặt không được tính vào $F_0$.
  - Dòng thay số có đánh dấu phần của $\mathrm a$ là 25 trong 59. Tuy vậy, $F_1=15$ không tách thành $5+4+3+3$, nên em không thấy phần của $\mathrm a$ là 5/15 ở $F_1$. Câu "bậc cao nhấn phần tử lặp nhiều" vì thế chỉ có một nửa phép so sánh để nhìn.
  - Em cũng không biết 16, 9, 9 là của $\mathrm b$, $\mathrm c$ hay $\mathrm d$. Số lần của $\mathrm b$, $\mathrm c$, $\mathrm d$ không có trên trang nào.
- **H2 hình vuông** (`s01-09`): số hình là $F_0$, bề rộng là $F_1$, diện tích là $F_2$. Em thấy cả ba mômen cùng lúc và tự kiểm được $910$ và $8\,110$. Đủ, và rất trực quan.
- **$\delta$** (`s01-08`): xác suất được phép sai quá mức. "Mức" tính theo hệ số hay theo lượng thì chưa rõ, nhưng mạch sau sẽ nói.
- **$y_k$, $\widehat y_k$** (`s01-11`): em hiểu nghĩa của hai ký hiệu. Vai của $k$ so với $N$ thì chưa (xem 2(b)).

**Tóm lại:** so với lần trước, các chỗ hổng về giá của lời giải chính xác ở `s01-05` và `s01-08` đã gần hết. Còn bốn cụm, xếp theo thứ tự cần sửa:
1. `s01-11`: mối nối với câu (4), giới hạn bộ nhớ, vai của $k$.
2. `s01-13`: vì sao Flink chưa đóng bài toán, và hàng Linux nghĩa là gì.
3. `s01-10`: chữ "đuôi" chưa định nghĩa, và mối nối HyperLogLog với Flajolet–Martin.
4. Vai của $F_2$ trong tình huống trang web.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trang | Đã làm? | Đánh giá |
|---|---|---|---|
| 1. Bảng giá cùng đơn vị, bỏ $d$, dùng 30 bit | `s01-05` | Đủ | Tốt: ba hàng nói rõ giữ gì, số 30 bit của `s01-02` được dùng ngay. Còn thiếu "mỗi địa chỉ một bit" cạnh $2^{32}$ bit. Có lỗi mới: hàng 2–3 viết "IP", trong khi ghi chú (đoạn mở, §1.3, §4) và bảng mạch hàng 4 ("125 MB mỗi URL") đều dùng URL. |
| 2. Gộp hai lời giải chính xác vào một dòng; thêm "đọc một lượt" | `s01-08` | Phần lớn | Dòng gộp đã hết vẻ mâu thuẫn. Chưa có "đọc một lượt" trong "Đầu vào" (`s01-02` có nhắc, nhưng đặc tả nên tự đủ). "$2^{32}$ bit" là số của IPv4, trong khi "Đầu vào" nói $\mathcal U$ chung: nên viết $\lvert\mathcal U\rvert$ bit ($2^{32}$ với IPv4). |
| 3. Nói vai của cấu trúc; nối HyperLogLog với Flajolet–Martin; "gộp ngày thành tháng" | `s01-10` | Một phần | Tiêu đề cột "Cấu trúc gần đúng" làm thay câu "đổi sai số lấy bộ nhớ": gọn, tốt. Dòng HyperLogLog dùng chữ "đuôi" chưa được định nghĩa, và không có tên Flajolet–Martin. Bỏ câu nối vì luật không câu chỉ đường là đúng, nhưng nêu tên thuật toán *bên trong* HyperLogLog là một sự kiện chứ không phải câu chỉ đường. "gộp ngày" giữ nguyên. |
| 4. H2 hình vuông cạnh $f_u$ | `s01-09` | Đủ, đúng phương án nên làm | Tốt nhất của vòng này. Chỉnh nhỏ ở mục đề xuất 7. |
| 5. Bảng $u \mid f_u \mid f_u^2$ | `s01-07` | Thay bằng dòng thay số có đánh dấu $\mathrm a$ | Hướng hợp lý, vì giữ được số đếm. Mục "Quyết định" ghi "5/15 của $F_1$, 25/59 của $F_2$", nhưng dòng hiển thị chỉ viết $F_1=15$, nên 5/15 không có trên mặt trang. |
| 6. "$\mathrm a$ thành 1" ở `s01-11` | `s01-11` | Không | Mối nối với câu (4) vẫn chỉ hiện ở trang sau. Dòng giá bị bỏ, nhưng giới hạn bộ nhớ của bài toán cũng mất theo (xem đề xuất 1). |
| 7. H3: số vị trí, ô "?", "tổng vẫn 5", khoảng cách nhãn | `s01-12` | Đủ | Tốt. Mục H3 ở `storyboard-chung.md` §5 đã thêm số vị trí và nhãn mới, nhưng **vẫn chưa có hàng chữ $\mathrm{a\,b\,c\,b\,d}\ldots$**, trong khi "Quyết định" vòng 1 của `s01-12` có. Hai nơi lệch nhau. |
| 8. `s01-13`: 86 400 giá trị mỗi khóa; "(mạch 5)"; câu chuyển | `s01-13` | Một phần | Có "$86\,400$ giá trị", nhưng chữ "mỗi khóa" chỉ có trong "Quyết định", không có trên mặt trang. Không ghi "(mạch 5)", không câu chuyển (lý do VP đã ghi). Hai câu hỏi của sinh viên về Flink và Linux vẫn còn. |
| 9. `s01-06`: "Câu 1–3: số lần; câu 4: vị trí"; không tô sẵn đáp số trên H1 | `s01-06` | Không | H1 ở §5 vẫn tô sẵn năm ô $\mathrm a$ và ba ô trong ngoặc, nên đáp số câu 2 và câu 4 lộ trước fragment. |
| L6: ứng dụng chỉ nêu một lần | cả bài | Ghi quyết định ở `s01-10` ("`PFMERGE` chỉ nêu ở đây") | Còn phải kiểm `CMS.INITBYPROB`: nó có trong danh sách tên giữ nguyên của chung §0.10, nên có lẽ có trên mặt trang mạch 3. Nếu có, nó chỉ được đứng như điểm cài đặt, không thành ứng dụng lần hai. |
| L7: ghi rõ không có bài tập cuối mạch 1 | chung §0.9 | Đủ | Đã ghi 09.1 ở `s06-06`. |
| (mới) Dòng mở của storyboard-mạch | đầu tệp | — | Còn ghi "Giá của lời giải chính xác (512 MiB, $d$ bộ đếm, 125 MB)", nhưng `s01-05` nay ghi "mỗi IP một bộ đếm 30 bit". Cần sửa cho khớp. |

---

## Kiểm trình tự NT-DSFA-14

Mạch 1 chỉ làm bước 1–3 (bài toán, ví dụ, ứng dụng) cho hai bài toán. Bước 4–10 nằm ở mạch 2–5 theo bảng mạch: tính chất ở `s02-01` và `s04-01`, listing và chạy tay ở `s02-05`/`s02-06` và `s04-04`/`s04-05`, v.v. Vì vậy dưới đây chỉ ghi chỗ lệch *trong* mạch 1 và ở các mối nối của nó.

| # | Trang | Trình tự chuẩn | Thực tế | Mức |
|---|---|---|---|---|
| T1 | `s01-06`, `s01-07` | bài toán, rồi ví dụ | Dữ liệu (Ví dụ 09.1) và định nghĩa đứng trước đặc tả `s01-08`. Đây là "dữ liệu mở bài toán": hợp lý, vì đặc tả cần $F_p$. | nhẹ, chấp nhận |
| T2 | `s01-09` | ví dụ *của bài toán* | Là ví dụ của đại lượng $F_2$. Câu "Đầu ra cần thêm $F_2$" có nối về đầu ra, nhưng không nối về tình huống thật (không có yêu cầu nào ở `s01-05` cần $F_2$). | nhẹ |
| T3 | `s01-11` | bài toán 2 sinh ra từ dữ liệu đã có | Mặt trang không nhắc câu (4); mối nối chỉ có ở nhãn hình trang sau. Đặc tả thiếu phần giới hạn, trong khi `s01-08` có: hai đặc tả không cùng khuôn. | **vừa (cần sửa trước)** |
| T4 | `s01-10` | ứng dụng = vai của thuật toán trong hệ thống | Có vai ("gần đúng", "đuôi dài nhất mỗi nhóm"), nhưng dùng thuật ngữ chưa dạy và không nêu thuật toán của bài mà hệ thống dùng. | vừa |
| T5 | `s01-13` | ứng dụng của bài toán 2 | Hàng Flink nêu cách lưu, không nêu vì sao cách lưu đó là vấn đề. Hàng Linux là ứng dụng của cải tiến (mạch 5), nhưng mặt trang không cho biết nó là biến thể nào. Đúng luật "mỗi bài toán một lần ở mạch 1" chỉ khi coi cửa sổ suy giảm là cùng bài toán 2; khi đó hàng này phải nói được vì sao nó là bài toán cửa sổ. | vừa |
| T6 | cả bài | ứng dụng nêu một lần | `PFMERGE` đã khóa ở `s01-10`. `CMS.INITBYPROB` (mạch 3) cần kiểm. | cần kiểm |
| T7 | cuối mạch | bài tập cuối mạch | Không có; 09.1 dời sang `s06-06`, đã ghi ở chung §0.9. Câu hỏi `s01-12` thay vai này. Bài tập 09.1(b) ("5 phần tử cuối, $\mathrm b$ mấy lần", bảng tần suất có đủ không) là cầu nối rất tốt từ bài toán 1 sang bài toán 2; nên dùng làm *việc của sinh viên* ở `s01-11` (hỏi miệng, không thêm chữ). | nhẹ |
| T8 | đầu mạch | nối từ bài trước | Bảng mạch ghi "Đầu vào: Bài 08 (hồ chứa, Bloom)", nhưng không trang nào của mạch 1 nhắc rằng hai công cụ này không cho số phần tử khác nhau (đoạn mở §1 của ghi chú). Hoặc thêm vào mặt trang, hoặc sửa cột "Đầu vào". | nhẹ |

---

## Vấn đề và đề xuất theo trang (theo thứ tự ưu tiên)

### 1. `s01-11`: đặc tả bài toán 2 phải tự đủ
- **Vấn đề:**
  - không có mối nối với câu (4);
  - không có giới hạn bộ nhớ, nên đặc tả không loại lời giải giữ $N$ bit cuối;
  - không có lý do cho $k$.
- **Đề xuất mặt trang:**
  - "**Đầu vào:** dòng bit ($\mathrm a$ thành 1); cửa sổ trượt (sliding window) $N$ bit; truy vấn mọi $k\le N$."
  - "**Đầu ra:** $\widehat y_k$ sai tương đối chặn trước; $y_k$: bit 1 trong $k$ vị trí cuối." (giữ nguyên)
  - "Nhớ ít hơn nhiều so với $N$ bit."
- **Số đếm:** khoảng 30 thành 40. Nếu vượt, bỏ "mọi".
- **Việc của sinh viên:** giữ việc "đổi câu (4) thành đếm bit 1", thêm câu hỏi miệng của Bài tập 09.1(b): bảng tần suất trả lời được câu này không?
- **Lợi ích:**
  - sinh viên thấy bài toán 2 sinh ra từ câu (4);
  - hai đặc tả `s01-08` và `s01-11` cùng khuôn đầu vào, đầu ra, bộ nhớ;
  - "phải nhớ vị trí" ở `s01-12` thành mâu thuẫn thật với giới hạn bộ nhớ. Đó chính là thứ DGIM gỡ ở mạch 4.

### 2. `s01-13`: cho thấy vì sao cách lưu của hệ thống là vấn đề
- **Vấn đề:**
  - "$86\,400$ giá trị" trông như đã giải xong;
  - hàng Linux không nói nó là bài toán cửa sổ gì;
  - cột "Bài toán" của hai hàng Flink thực ra ghi tham số cửa sổ.
- **Đề xuất:**
  - Đổi tiêu đề cột thành `Hệ thống | Cửa sổ | Cách lưu`.
  - Ô `AggregateFunction`: "một giá trị mỗi cửa sổ: $86\,400$ giá trị mỗi khóa". Chữ "mỗi khóa" đã có trong "Quyết định"; nay đưa lên mặt trang.
  - Hàng Linux viết theo truy hồi của Nhận xét 09.40: "nhân Linux | tải gần đây, không cắt | số cũ nhân $e<1$, cộng số đo mới". Sinh viên thấy được một cửa sổ "mềm", và khi gặp $D_r=(1-c)D_{r-1}+x_r$ ở `s05-02` sẽ nhận ra ngay.
  - Một dòng "**Kết luận:**" dưới bảng, là khẳng định chứ không phải câu chỉ đường: "Flink nhớ theo số cửa sổ đang mở, nhân số khóa."
  - Nếu tác giả muốn nói thêm rằng `AggregateFunction` chỉ trả lời một độ dài cửa sổ cố định, chưa trả lời mọi $k\le N$, thì phải bổ sung ý này vào ghi chú trước (ghi chú §1.3 hiện chưa nói).
- **Số đếm:** khoảng +12; trang bảng không hình nên trần 40, cần đo lại.

### 3. `s01-05`: thống nhất URL và nêu nguồn của $2^{32}$
- **Vấn đề:**
  - hàng 2–3 dùng "IP", trong khi ghi chú và mạch 4 ("125 MB mỗi URL") dùng URL, nên mối nối 1 → 4 lệch;
  - "$2^{32}$ bit" chưa nói là một bit cho mỗi địa chỉ.
- **Đề xuất bảng `Yêu cầu | Đếm đúng giữ`:**
  - IPv4 khác nhau trong tháng | mỗi địa chỉ một bit: $2^{32}$ bit, 512 MiB
  - lượt truy cập của từng URL | mỗi URL một bộ đếm 30 bit
  - như trên, trong $10^9$ lượt cuối | mỗi URL $10^9$ bit, 125 MB
- **Phải đồng bộ cùng lúc:** `s06-01` (H18, nhãn "$10^9$ yêu cầu cuối" đổi thành "$10^9$ lượt cuối"), `s06-02`, và dòng mở của storyboard-mạch.
- **Số đếm:** khoảng +4 chữ trong ô.

### 4. `s01-10`: dòng HyperLogLog bằng từ đã có
- **Vấn đề:** "đuôi" chưa được định nghĩa (định nghĩa ở `s02-03`); không có tên Flajolet–Martin; "gộp ngày" mơ hồ.
- **Đề xuất:**
  - Thay dòng dưới bảng bằng "HyperLogLog: mỗi nhóm giá trị băm một Flajolet–Martin." Câu này lấy từ Nhận xét 09.12 ("giữ một $R$ cho mỗi nhóm"). Nó nêu một sự kiện chứ không chỉ đường, và tên Flajolet–Martin sinh viên đã thấy ở `s01-04`.
  - Ô "khách khác nhau, gộp ngày" thay bằng "khách trong tháng, gộp từ các ngày".
- **Số đếm:** trang đang ở 40 (đã nhận phần bù từ `s01-11`), mà hai đề xuất trên thêm khoảng 2–3 chữ. Bù bằng cách bỏ "Spark SQL" khỏi ô (giữ "BigQuery"; Spark còn ở ghi chú diễn giả), hoặc đo lại trước khi quyết.

### 5. `s01-06`: đừng lộ đáp số trên H1, nói đủ hai nửa của khẳng định
- **Đề xuất hình:** đổi H1 thành chồng lớp `dong-muoi-lam-run-0..2.svg` (`figure.handrun-stack`, fragment được phép ở trang này):
  - **lớp 0:** mười lăm ô chữ, số vị trí 1–15, ngoặc "8 vị trí cuối"; không tô ô nào;
  - **lớp 1** (cùng fragment đáp số câu 2): năm ô $\mathrm a$ nền nhạt;
  - **lớp 2** (cùng fragment câu 4): ba ô $\mathrm a$ trong ngoặc viền đậm.
- Nhãn vẫn chỉ có "8 vị trí cuối". Cập nhật chung §5 (H1 thành chồng lớp; chồng lớp từ bốn thành năm, 28 tệp thành 30) và chung §0.5 (danh sách fragment).
- **Đề xuất mặt trang:** "Câu 1–3: số lần; câu 4: vị trí." thay cho "Câu cuối cần vị trí." Số đếm +3; bỏ "của" ở câu 2 để giữ ≤ 30.
- **Lợi ích:** sinh viên tự đếm trước khi bấm. Nửa "số lần" của khẳng định chính là lý do có `s01-07`; nửa "vị trí" là lý do có `s01-11`.

### 6. `s01-07`: cho thấy đủ "bậc cao nhấn phần tử lặp nhiều"
- **Đề xuất dòng thay số hiển thị** (công thức hiển thị không tính vào số đếm):
  $F_0=\underbrace{1}_{\mathrm a}+1+1+1=4,\quad F_1=\underbrace{5}_{\mathrm a}+4+3+3=15,\quad F_2=\underbrace{25}_{\mathrm a}+16+9+9=59$
- **Sửa dòng "Trực quan.":** "**Trực quan.** Phần của $\mathrm a$: $1/4$, $5/15$, $25/59$, tăng theo bậc."
- Thứ tự $\mathrm a,\mathrm b,\mathrm c,\mathrm d$ của các số hạng cần nói một lần, ví dụ trong chú giải: "(1) tần suất · (2) bậc; số hạng theo $\mathrm a,\mathrm b,\mathrm c,\mathrm d$."
- **Lợi ích:**
  - sinh viên *thấy* phần của phần tử lặp nhiều tăng dần từ 25% lên 33% rồi 42%;
  - `s01-09` khi ấy là trường hợp cực đoan của cùng hiện tượng: vuông $90\times90$ chiếm gần trọn diện tích.

### 7. `s01-09`: vai của $F_2$, và tinh chỉnh H2
- **Mặt trang:** thay "Đầu ra cần thêm $F_2$: $F_0$, $F_1$ chưa tách được hai dòng." bằng "Chỉ $F_2$ tách hai dòng: một phần tử chiếm gần hết diện tích." Số đếm gần như không đổi. Câu này lấy ý "$F_2$ đo mức lặp lại mà $F_0$ không thấy" của ghi chú, nên sinh viên kể được $F_2$ đo cái gì, không chỉ biết là nó khác.
- **Hình H2:**
  - nhãn "rộng 100" đặt dưới *cả hai* bảng, vì phép so sánh cần thấy cùng bề rộng;
  - thêm một nhãn có đường dẫn mảnh chỉ vào mười chấm của bảng phải: "mười ô cạnh 1". Ở tỉ lệ 4 px mỗi đơn vị, các ô này chỉ khoảng 5 px khi trình chiếu; không có nhãn thì sinh viên không đếm được 11 hình;
  - tổng 7 nhãn, vừa giới hạn.
- **Bố cục:** vuông $90\times90$ cao 360 px; cần kiểm cả trang vừa 720 px (tiêu đề, ba dòng chữ, công thức hiển thị). Nếu chật, hạ tỉ lệ còn 3,5 px mỗi đơn vị, giữ nguyên cho cả hai bảng.

### 8. `s01-08`: đặc tả tự đủ
- "**Đầu vào:** dòng trên $\mathcal U$, đọc một lượt." (+3 chữ)
- Dòng bộ nhớ: "... bảng băm $d$ phần tử hay $\lvert\mathcal U\rvert$ bit ($2^{32}$ với IPv4)."
- **Việc của sinh viên:** thay việc "đọc giá" (thụ động) bằng câu tự kiểm tra 3 của §1, hỏi miệng: "$d=1\,000$: cách nào nhỏ hơn?" Đáp án (bảng băm, khoảng $32\,000$ bit) để ở ghi chú diễn giả. Câu hỏi này gỡ luôn thắc mắc "vì sao `s01-05` chỉ ghi 512 MiB".

### 9. Đồng bộ tài liệu (không đổi mặt trang)
- Chung §5, H3: thêm hàng chữ $\mathrm{a\,b\,c\,b\,d\,a\,c\,d\,a\,b\,d\,c\,a\,a\,b}$ phía trên hàng bit ở lớp 0, cho khớp "Quyết định" của `s01-12`. Hàng chữ không tính là nhãn (mỗi ô một `<text>`), nhưng cần kiểm `SVGLABEL5` khi chữ và bit cùng cột $x$: hai hàng phải cách nhau hơn 1,5 cỡ chữ.
- Dòng mở của storyboard-mạch: thay "$d$ bộ đếm" bằng "mỗi URL một bộ đếm 30 bit" (hoặc "mỗi IP", nếu không theo đề xuất 3).
- Bảng mạch, mạch 1, cột "Đầu vào": hoặc bỏ "hồ chứa, Bloom", hoặc thêm vào `s01-02` một dòng "Hồ chứa, bộ lọc Bloom không cho số phần tử khác nhau" (đoạn mở §1 của ghi chú), nếu số đếm còn chỗ.
- Kiểm mạch 3 về `CMS.INITBYPROB` (T6).

### Cân trần trang
- Mọi đề xuất trên **không thêm trang**. Mạch 1 giữ 13 trang, phần giảng giữ 72/72 (NT-DSFA-16).
- Đề xuất 5 thêm hai tệp SVG, không thêm trang.
- Nếu sau này cần một trang cho mạch 1 (ví dụ tách `s01-13` thành bảng và hình cửa sổ chồng nhau), ứng viên gộp vẫn là `s01-06` với `s01-07`: dòng thay số của đề xuất 6 thành fragment cuối của `s01-06`, định nghĩa $F_p$ chuyển lên đầu `s01-08`.

---

## Chấm điểm

- **Ý đồ của mạch** và **Hiểu trực quan thuật toán** dưới 9: phần Kể lại còn ô "không rút ra được" ở `s01-05` (tổng của hàng giữa, vai của $F_2$), `s01-08`, `s01-10`, `s01-11`, `s01-13`.
- **Liên kết ví dụ–toán** dưới 9: ý 3 còn hở ở 5/15 của $F_1$ (`s01-07`) và vai của $k$ (`s01-11`).
- **Mức tăng so với vòng trước:**
  - Trực quan hóa tăng nhờ H2 hình vuông và H3 có "tổng vẫn 5".
  - Ý đồ tăng nhờ bảng giá cùng đơn vị ở `s01-05`.
  - Mạch dẫn dắt tăng nhẹ; còn kẹt ở `s01-11` và ở lệch IP/URL giữa mạch 1 và mạch 4.
- Storyboard ghi ba tiêu chí được miễn ở vòng rà; ở đây vẫn chấm theo yêu cầu.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

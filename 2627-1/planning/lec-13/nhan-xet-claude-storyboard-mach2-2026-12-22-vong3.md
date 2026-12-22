# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 6,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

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
# Rà soát storyboard mạch 2, Bài 13 (sắp xếp–trộn ngoài bộ nhớ), vòng sau chỉnh sửa

Mã trang viết tắt dạng `s02-xx`, tức `lec13-s02-xx`.

**Tóm tắt.**

Vòng này đã sửa ba chỗ mâu thuẫn mà nhận xét trước xếp ưu tiên 1:
- `s02-06`: lý do của mệnh đề nay gắn đúng vế.
- `s02-10`: dòng Mô hình đã rút gọn, lý do định vị chuyển vào cột "Phần".
- `s02-08`: dòng về `Dia` đã thay.

Bản sửa còn thêm hàng mốc "qua chỉ mục 41 000 ms" ở `s02-11` và sửa "Mục đích" của `s02-08` cho khớp bốn điểm.

Phần còn lại của ưu tiên 1 chưa làm:
- listing ghi ra đĩa hai lần, không có nhánh cho lượt cuối;
- bảng vết `s02-07` không ghi đoạn nguồn, không có bước nạp khối đầu.

Toàn bộ ưu tiên 2 cũng chưa làm: `s02-01`, `s02-02`, `s02-03`, `s02-05`, `s02-09`, `s02-12`, các hình mới và câu chuyển sang mạch 3. Mạch vẫn chỉ có hai trang có hình (`s02-03`, `s02-05`).

Bản sửa sinh ra ba lỗi nhỏ mới:
- `s02-08` dùng từ "lô", nhưng khái niệm này tới `s03-01` mới định nghĩa.
- `s02-08` ghi `ghi_ra=False`, nhưng listing không có tham số này.
- `s02-05` ghi kế thừa "$D=4$, $p=2$ (`s02-03`)", trong khi `s02-03` đã bỏ dòng đó.

---

## 1. Kể lại như sinh viên

Tôi chỉ dùng mục "Mặt trang" và hình dự kiến của `s02-00` … `s02-12`.

### 1.1 Ý đồ của mạch

> Cần sắp một bảng lớn hơn bộ nhớ. Đọc khối liền nhau rẻ hơn hẳn: 400 khối tốn 44 so với 1 640 ms. Vì vậy thuật toán sắp từng phần $M$ khối trong bộ nhớ thành các đoạn đã sắp, rồi trộn các đoạn qua vài lượt; mỗi lượt đọc và ghi mỗi khối một lần. Mạch đi từ bốn tính chất, qua ý tưởng, hai listing, mỗi listing có một lần chạy tay trên mười hai bản ghi, rồi cài đặt, tính đúng, tới bảng chi phí. Cuối cùng, bảng đăng ký học được sắp trong 25 752 ms với $M=3$ và 1 848 ms với $M=25$, so với 41 000 ms nếu sắp qua chỉ mục (`s02-11`).

Đã kể được đích đến của mạch nhờ hàng mốc mới ở `s02-11`. Còn ba chỗ hở:

- **Thuật toán phải thắng cái gì.** Mốc 41 000 ms chỉ xuất hiện ở trang chi phí cuối mạch. Lúc mở mạch, sinh viên chỉ thấy "400 khối: 44 so với 1 640 ms". Ô này không nói con số nào là liền, con số nào là rải rác, cũng không nói 1 640 liên quan gì tới 41 000 ở mạch 1. **Không rút ra được từ trang chiếu (`s02-00`, `s02-01`).** Tới `s02-11` mới rút ra được.
- **Vì sao qua chỉ mục tốn 41 000 ms.** Hàng mốc cho 10 000 lần định vị. Sinh viên đoán được "mỗi bản ghi một lần định vị", nhưng chỉ là đoán.
- **Đầu vào ở `s02-04`** vẫn là "$r$, $M\ge3$": không có $b_r$, không có $A$.

### 1.2 Các thuật toán

**a) SẮP-XẾP-NGOÀI, gồm TẠO-ĐOẠN và MỘT-LƯỢT-TRỘN (thuật toán chính)**

- **Ý tưởng trong một câu.** Sắp từng phần $M$ khối thành đoạn, rồi trộn $M-1$ đoạn một lúc cho tới khi còn một dãy (tiêu đề `s02-03`). Kể được.
- **Các bước.** Kể được từ listing `s02-04` và ba lớp hình `s02-05`:
  1. đọc ba khối, sắp, ghi liền thành một đoạn; ra bốn đoạn, bộ đếm 24 · 8;
  2. còn hơn $K$ đoạn thì trộn từng cặp; ra hai đoạn, bộ đếm 48 · 32;
  3. trộn lần cuối, chuyển thẳng ra; bộ đếm 60 · 44.
- **Vì sao giải được vấn đề.** Đã khá hơn. Hàng mốc ở `s02-11` cho thấy số lần định vị giảm từ 10 000 xuống 6 268 rồi 432. Câu "Mỗi lượt đọc, ghi mỗi khối một lần" (`s02-10`) và "số lượt cỡ $\log$" (`s02-01`) cho lý do. Còn hở một chỗ: vì sao với $M=3$ vẫn còn 6 268 lần định vị. Trang chỉ có chữ "xen kẽ" ở cột "Phần" (`s02-10`) và câu "Mỗi lô một lần định vị" (`s02-08`), mà sinh viên chưa biết "lô" là gì. **Kể được một nửa (`s02-08`, `s02-10`).**
- **Khác sắp xếp trộn trong bộ nhớ ở đâu.** Trang chỉ ghi "nhưng đọc ghi theo khối" (`s02-03`). Hai điểm "đoạn đầu dài $M$ khối" và "trộn $M-1$ đường" phải ghép từ tiêu đề. Điểm "đoạn nằm trên đĩa" phải tự suy.
- **Nhóm cuối ít hơn $K$ đoạn.** `s02-08` nay có câu "Nhóm cuối có thể dưới $K$ đoạn", nên sinh viên biết trường hợp này có thể xảy ra. Nhưng listing không nói thuật toán xử lý nhóm đó thế nào, ví dụ mười hai bản ghi lại chia đều, và trang không nối trường hợp này với dấu làm tròn lên. **Không rút ra được từ trang chiếu (`s02-02`, `s02-04`).**
- **Lượt cuối có ghi ra đĩa không.** Ý thì kể được: "chuyển thẳng ra" (`s02-04`), "Lượt cuối không ghi" (`s02-08`), "bỏ lần ghi cuối" (`s02-10`). Listing thì không khớp:
  - MỘT-LƯỢT-TRỘN có dòng "ghi đoạn mới ra đĩa", trong khi TRỘN-NHIỀU-ĐƯỜNG đã "khối ra đầy thì ghi ra đĩa". Đọc theo nghĩa đen, mỗi lượt ghi hai lần.
  - Lượt cuối gọi cùng TRỘN-NHIỀU-ĐƯỜNG, mà thủ tục này luôn ghi.

  **Không kể nhất quán được từ listing (`s02-04`, `s02-06`).**
- **Số lượt có tính lượt cuối không.** Listing đặt *lượt trộn j* (vòng lặp) tách khỏi *lượt cuối*. Câu hỏi "mấy lượt trộn?" ở `s02-05` vì thế dễ bị trả lời "1", tức chỉ đếm số lần gọi MỘT-LƯỢT-TRỘN. Lời giải "2 lượt, $p=\lceil\log_24\rceil$" không nói rõ $p$ tính cả lượt cuối và không phân biệt 3 lần trộn với 2 lượt. **Mục đích "phân biệt số lần trộn và số lượt" không rút ra được từ trang chiếu (`s02-05`).**

**b) TRỘN-NHIỀU-ĐƯỜNG (thủ tục con)**

- **Ý tưởng.** Heap giữ bản ghi đầu của mỗi đoạn. Lấy đỉnh ra, rồi đẩy vào bản ghi kế của cùng đoạn (`s02-06`). Kể được.
- **Vì sao đầu ra đúng thứ tự.** Nay lý do đã gắn đúng vế: "đầu ra không giảm: heap giữ bản ghi nhỏ nhất chưa lấy của mỗi đoạn". Sinh viên vẫn phải tự thêm bước "mỗi đoạn đã sắp, nên đỉnh heap nhỏ nhất trong mọi bản ghi chưa lấy". Kể được, còn hở một bước suy luận.
- **Mỗi khối đọc một lần.** Lý do "chỉ đọc khi khối trước của đoạn đã hết" nay đúng chỗ. Kể được.
- **Chạy tay `s02-07`.** Đọc cột "Lấy ra" từ trên xuống thì kể được thứ tự đầu ra a19, b14, c33, d31, e16, g24. Ba điều không kể được:
  - bản ghi nào thuộc đoạn nào: d31 được đọc vì a19 cùng đoạn 1 vừa ra; muốn biết phải lật lại `s02-05`;
  - bước *nạp khối đầu* (a19, b14) không có hàng, nên sinh viên đếm được 4 lần đọc thay vì 6;
  - bộ nhớ ba khối "vào 1, vào 2, ra" và các lần ghi khối ra không được vẽ.

  Mục "Sản phẩm" đòi sinh viên giải thích "vì sao khối của đoạn 2 chỉ được đọc khi b14 ra". **Không rút ra được từ trang chiếu (`s02-07`).**
- **Khác trộn hai dãy ở CTDL.** Có $q$ đầu dãy nên cần heap. Trang không nói, sinh viên phải tự suy.

### 1.3 Các công thức chính

**$p=\lceil\log_{M-1}D\rceil$, $D=\lceil b_r/M\rceil$ (`s02-03`)**
- $D$ là số đoạn ban đầu (chú giải "(1)"). Phép chia cho $M$ đến từ "đoạn đầu dài $M$ khối". Kể được.
- Cơ số $M-1$ là số khối vào, một khối còn lại dành cho đầu ra (hình `bo-nho-tron-slide.svg`). Kể được.
- $\log$ đến từ câu "Mỗi lượt chia số đoạn cho $M-1$". Kể được.
- Hai dấu làm tròn lên (đoạn cuối ngắn, nhóm cuối thiếu). **Không rút ra được từ trang chiếu (`s02-03`).**
- Vì sao $D=134$ cho $p=8$: sinh viên phải tự tính $\log_2134$. Trang không có chuỗi 134 → 67 → … → 1.

**Lần truyền $b_r(2p+1)$ (`s02-10`)**

Kể được trọn. Cột "Số lần" ghi 1, $p-1$, 1. Cột truyền ghi $2b_r$, $2b_r$, $b_r$. Lượt cuối không ghi ra đĩa. Dòng thay số $12\cdot5=60$ khớp bộ đếm ở `s02-05`.

**Lần định vị $2\lceil b_r/M\rceil+b_r(2p-1)$ (`s02-10`)**
- Mâu thuẫn của vòng trước đã gỡ. Cột "Phần" ghi "đọc ghi liền" cho hàng (1) và "xen kẽ" cho hàng (2), (3).
- Từ "liền" suy ra "một lần định vị cho mỗi đoạn" chỉ được nếu sinh viên nhớ dòng "Khối liền nhau chung một lần định vị" của mạch 1 (`s01-08`). Trên các trang mạch 2 không có câu này. **Kể được một phần (`s02-10`).**
- Từ "xen kẽ" suy ra "mỗi khối một lần định vị" phải đi qua câu "Mỗi lô một lần định vị" ở `s02-08`, mà sinh viên chưa học "lô".
- Bảng chỉ cho tổng. Sinh viên không thấy hàng (1) ứng với 24 · 8, hàng (2) ứng với +24 · +24, hàng (3) ứng với +12 · +12 của ba lớp bộ đếm.

**Cột ms ở `s02-11`**

Cột này tính bằng $0{,}1\cdot\text{truyền}+4\cdot\text{định vị}$, nhưng cả công thức lẫn $t_T$, $t_S$ đều không có trên mặt trang mạch 2. **Không rút ra được từ trang chiếu (`s02-11`).**

**"Một lượt khi $M\ge21$" (`s02-11`)**

Bước nối $D\le M-1$ với $D=\lceil400/M\rceil$ không có trên trang, nên chỉ kể được một phần.

---

## 2. Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Tách đúng hai lý do của mệnh đề trộn | `s02-06` | **Đã làm, khá** | Mỗi vế nay có lý do của nó. Vế thứ tự còn thiếu "mỗi đoạn đã sắp, nên đỉnh nhỏ nhất trong mọi bản ghi chưa lấy". Mục "Mật độ" vẫn ghi "chữ ngoài `<pre>` khoảng 22", trong khi "Số đếm" ghi khoảng 37. |
| Rút dòng Mô hình, đưa "liền / xen kẽ" vào cột Phần | `s02-10` | **Đã làm, tốt** | Đúng nguyên văn đề xuất; mâu thuẫn với hàng (1) đã hết. |
| Sửa dòng về `Dia` | `s02-08` | **Đã làm, sinh lỗi mới** | "Mỗi lô một lần định vị, kể cả lô liền sau" khớp mô hình ghi chú §1.1, nhưng "lô" chỉ được định nghĩa ở `s03-01`. |
| Thêm $b_r\le M$, $K\ge2$, vai trò chỉ số đoạn | `s02-08` | Chưa | Chỉ thêm "Nhóm cuối có thể dưới $K$ đoạn". Câu "Khóa trùng" chưa nói vì sao cần chỉ số đoạn. |
| Sửa "Mục đích" ba chỗ / bốn điểm | `s02-08` | **Đã làm** | |
| Hàng mốc 41 000 ms | `s02-11` | **Đã làm, tốt** | Sinh viên tự thấy số lần định vị giảm 10 000 → 6 268 → 432. Tiêu đề cột đầu vẫn là "$M$", nên hàng "qua chỉ mục" đứng sai cột. Dòng tỉ số 1,6 và 22 lần của bản trước đã bị bỏ. |
| Công thức ms, bước $D\le M-1$, "tốt nhất = xấu nhất", câu chuyển sang mạch 3 | `s02-11` | Chưa | |
| Một chỗ ghi duy nhất; nhánh lượt cuối; "(nhóm cuối có thể ít hơn)", "(hay phần còn lại)" | `s02-04`, `s02-06` | Chưa | Mâu thuẫn ghi hai lần còn nguyên. `s02-08` nay nhắc `ghi_ra=False`, nên lệch với listing càng rõ. |
| Đầu vào "$r$ trên $b_r$ khối, thuộc tính $A$" | `s02-04` | Chưa | |
| Đoạn nguồn trong ô, hàng *nạp khối đầu*, dòng chân "6 khối, mỗi khối đọc một lần" | `s02-07` | Chưa | Cột "Đọc, đẩy vào" đổi thành "Đọc vào", mất chữ "đẩy vào", tức bước ĐẨY-VÀO của listing. |
| "2 lượt, 3 lần trộn"; nhãn $D=4,2,1$ dưới các cột | `s02-05` | Chưa | |
| Ô "liền 44, rải rác 1 640"; đánh số tính chất, cột "Dùng ở"; hàng 3 thêm "đã sắp" | `s02-01` | Chưa | |
| Hình H1, phi ví dụ, "nhóm cuối có thể ít hơn" | `s02-02` | Chưa | |
| Câu so sánh ba điểm; hình H2 | `s02-03` | Chưa | |
| Viết lại bất biến, thêm vế dừng | `s02-09` | Chưa | Trang không đổi. |
| Dòng bộ nhớ | `s02-10` | Chưa | |
| Gợi ý $K=M-1=2$ | `s02-12` | Chưa | |
| Số dòng TRỘN-NHIỀU-ĐƯỜNG (12/11) và số từ (24/22/37) không thống nhất | tệp chung mục 4, `s02-06` | Chưa | |

Theo số đề xuất, khoảng 6 trên 18 mục đã được làm, phần lớn là những mục chỉ sửa chữ. Chưa mục nào về hình được làm.

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Lệch |
|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 | **Lệch nhẹ.** Thiết kế chung đặt ba bước này ở mạch 1, chấp nhận được. Mạch 2 không có dòng "Nhắc lại:" bài toán và mốc 41 000 / 44 ms ở trang mở đầu, nên lúc bắt đầu sinh viên không biết thuật toán phải thắng cái gì. |
| 4. Tính chất | `s02-01`, `s02-02` | **Lệch thứ tự bên trong bước.** `s02-01` dùng "đoạn", "dãy", $D$, $K$ trước khi `s02-02` định nghĩa chúng. Không tính chất nào có lý do trên mặt trang. BĐ 13.7 (số lượt) chỉ có trực giác, dấu làm tròn lên không có lý do, quy nạp để ở ghi chú diễn giả. Tính chất của thủ tục trộn (MĐ 13.6) đứng sau listing `s02-06`; vì nó là tính chất của thủ tục con nên chấp nhận được. |
| 5. Ý tưởng | `s02-03` | Đúng chỗ. Dòng thay số 400 khối ($D=134$, $p=8$) là số liệu đánh giá và trùng với `s02-11`. Câu so sánh chỉ nêu một trong ba điểm khác. |
| 6. Mã giả, chạy tay ngay sau, hiện dần | `s02-04` → `s02-05` ▶ → `s02-06` → `s02-07` ▶ | Đúng thứ tự. Còn ba điểm: (a) chạy tay `s02-07` bỏ bước *nạp khối đầu*, dù listing có nhãn này; (b) listing mơ hồ về việc ghi ra đĩa; (c) không bước nào của listing hay của chạy tay gặp nhóm cuối thiếu. |
| 7. Cài đặt | `s02-08` | Thiếu trường hợp biên $b_r\le M$. Dùng "lô" trước khi định nghĩa. `ghi_ra` không có trong listing. |
| 8. Đánh giá | `s02-09` … `s02-11` | **Bất biến:** chưa nói được cách giữ. Ô khởi tạo chỉ nói "đã sắp", không nói "rời nhau, phủ $r$". Ô duy trì không nói "giữ đủ bản ghi". Ô kết thúc không có vế dừng ($K\ge2$ nên số đoạn giảm) và không kết luận gì. **Thời gian:** đủ. **Bộ nhớ:** thiếu ($M$ khối: $K$ vào, 1 ra; chi phí CPU của heap). **Tốt nhất, xấu nhất, trung bình:** chỉ có ý ("không phụ thuộc thứ tự đầu vào"), chưa gọi tên ba trường hợp. |
| 9. Cải tiến | mạch 3 | **Lệch:** `s02-11` không có câu chuyển. Ghi chú có sẵn câu "Hai phần của chi phí còn lớn": định vị mỗi khối, và số lượt tăng theo $D$. Với $M=3$, định vị chiếm 97% thời gian. |
| 10. Bài tập | `s02-12` | Đúng chỗ. Thiếu gợi ý $K=2$, trong khi ghi chú cảnh báo sách giải bài này bằng trộn ba đường. |
| Thủ tục con (vòng rút gọn) | TRỘN-NHIỀU-ĐƯỜNG | Có ý tưởng (`s02-01`, hàng 3), mã giả, chạy tay và chi phí I/O. Độ phức tạp CPU (mỗi bản ghi một LẤY-ĐỈNH và một ĐẨY-VÀO, $O(\log q)$) không có. |

---

## 4. Vấn đề và đề xuất theo trang

### Ưu tiên 1: chỗ sai, mâu thuẫn, hay chỗ sinh viên không kể lại được

**`s02-04` và `s02-06`: một chỗ ghi duy nhất và nhánh cho lượt cuối.** Chữ trong `<pre>` không tính số đếm, nên sửa listing không tốn gì về trần chữ.

```
SẮP-XẾP-NGOÀI(r, M)
  ...
  TRỘN-NHIỀU-ĐƯỜNG(L, chuyển thẳng ra)   ▷ lượt cuối

TẠO-ĐOẠN(r, M)
  ...
    đọc M khối kế tiếp (hay phần còn lại); sắp theo A

MỘT-LƯỢT-TRỘN(L, K)
  L′ ← dãy rỗng
  với mỗi nhóm K đoạn liền nhau của L (nhóm cuối có thể ít hơn):
    đoạn mới ← TRỘN-NHIỀU-ĐƯỜNG(nhóm, ghi ra đĩa)
    thêm đoạn mới vào L′
  trả L′
```

- Ở TRỘN-NHIỀU-ĐƯỜNG, đổi dòng khối ra thành `thêm t vào khối ra; khối ra đầy: ghi ra đĩa hay chuyển thẳng ra`. Cách viết này khớp tham số `ghi_ra` của gói và điểm cài đặt thứ hai ở `s02-08`.
- Đổi đầu vào thành "$r$ trên $b_r$ khối, thuộc tính $A$, $M\ge3$". Trang đang ở khoảng 16 từ trên trần 40, nên dư chỗ.

**`s02-07`: cho thấy đoạn nguồn, bước nạp khối đầu và lần ghi.** Cách rẻ nhất, không cần hình:
- Thêm cột đầu "Bước" hay ghi nhãn bước ở đầu mỗi hàng. Hàng 0 là "*nạp khối đầu* | — | — | a19 (1), b14 (2)".
- Ghi đoạn nguồn bằng số trong ngoặc ở mọi ô: "a19 (1)", "d31 (1)", "c33 (2)". Cụm số không có chữ cái nên không tính vào số đếm.
- Đổi tiêu đề cột thành `Heap | Lấy ra, ghi ra | Đọc, đẩy vào`. Với $f_r=1$, mỗi bản ghi lấy ra làm đầy khối ra, nên được ghi ngay.
- Thêm dòng chân bảng: "Đọc 6, ghi 6: nhóm đầu của lượt 1." Sinh viên đối chiếu được với `s02-05`: lượt 1 cộng thêm 24 lần truyền, tức hai nhóm, mỗi nhóm 12.

Nếu dựng được hình thì xem H4 ở mục 5.

**`s02-08`: bỏ từ "lô", thêm trường hợp biên, giữ trần 40.** Đề xuất năm dòng (khoảng 40 từ, cần đo lại):
- "Heap giữ (khóa, đoạn, bản ghi): biết đoạn cần nạp tiếp."
- "Lượt cuối không ghi ra đĩa (`ghi_ra`)."
- "Đọc hay ghi một khối: một lần định vị, kể cả khối liền sau."
- "Nhóm cuối có thể dưới $K$ đoạn; $b_r\le M$: sắp một lần."
- "Gói đếm: 60 lần truyền, 44 lần định vị."

**`s02-05`: gỡ chỗ mơ hồ của câu hỏi của mạch.**
- Câu hỏi đổi thành: "bốn đoạn, $K=2$: mấy lượt trộn, kể cả lượt cuối?"
- Lời giải đổi thành: "2 lượt: lượt 1 trộn 2 lần, lượt cuối trộn 1 lần; $\tC p=\lceil\log_24\rceil$."
- Dưới ba cột hình, ghi "D = 4", "D = 2", "D = 1" (nhãn ≤ 5 âm tiết). Ba nhãn này là biểu diễn thứ hai của chuỗi chia số đoạn cho $K$ ở `s02-03`.
- Sửa mục "Dữ kiện kế thừa": $D=4$, $p=2$ không còn ở `s02-03`.

**`s02-11`: đóng câu hỏi trung tâm và mở mạch 3.**
- Đổi cột đầu thành "Cách": "qua chỉ mục", "trộn, $M=3$", "trộn, $M=25$". Hiện hàng mốc nằm sai cột "$M$".
- Thêm công thức hiển thị (không tính số đếm): $\text{ms}=0{,}1\cdot\text{truyền}+4\cdot\text{định vị}$.
- Viết lại nhận xét: "**Nhận xét.** Tốt nhất = xấu nhất: chỉ phụ thuộc $b_r$, $M$. Một lượt khi $D\le M-1$, tức $M\ge21$."
- Thêm câu chuyển: "**Còn tốn:** định vị chiếm 97% khi $M=3$; mỗi khối trộn một lần định vị."
- Hình H6 ở mục 5 biến 97% thành điều nhìn thấy được.

**`s02-06`: hoàn tất lý do thứ tự và sửa số đếm.**
- Viết vế đầu thành "ra theo $A$: mỗi đoạn đã sắp, nên đỉnh heap nhỏ nhất trong mọi bản ghi chưa lấy;" (khoảng +3 từ, tổng khoảng 40).
- Sửa "chữ ngoài `<pre>` khoảng 22" thành số đo thật.
- Sửa bảng listing ở mục 4 của tệp chung thành 11 dòng.

### Ưu tiên 2: ba trang mở mạch, bất biến, chi phí, bài tập

**Đổi chỗ `s02-01` và `s02-02`: định nghĩa trước, tính chất sau.** Bốn tính chất dùng "đoạn", "dãy", $D$, $K$, nên các định nghĩa phải đứng trước.
- **Trang định nghĩa (mới `s02-01`).** Dựng hình H1, bỏ cột ví dụ của bảng (hình đã mang ví dụ), để dưới trần 30. Định nghĩa lượt trộn viết thành "nhóm $K$ đoạn liền nhau, nhóm cuối có thể ít hơn". Nhờ vậy phi ví dụ mà mục "Việc" và "Sản phẩm" đòi mới có trên trang.
- **Trang tính chất (mới `s02-02`).**
  - Đánh số (1)–(4) trong cột tính chất. Việc của sinh viên ở `s02-04` ("chỉ ra dòng dùng tính chất 2, 4") khi đó mới có chỗ dựa.
  - Ô hàng 1 đổi thành "liền 44 · rải rác 1 640 · qua chỉ mục 41 000 ms". Chỉ thêm khoảng 3 từ, vì số trong ô không tính. Một ô này nối mạch 1 với mạch 2 và trả lời "thắng cái gì".
  - Hàng 3 viết "trộn dãy đã sắp chỉ cần đầu mỗi dãy".
  - Hàng 4 viết "số lượt cỡ $\log_K$(số đoạn)", vì $D$ chưa được định nghĩa ở trang này.

**`s02-03`.**
- Câu so sánh viết lại: "Như sắp xếp trộn trong bộ nhớ, nhưng đoạn đầu dài $M$ khối, nằm trên đĩa, trộn $M-1$ đường."
- Thêm hình H2: chuỗi 400 khối, không dùng mười hai bản ghi để khỏi lộ lời giải của `s02-05`.
- Màu `\tC` của $p$ chỉ hợp quy ước NT32 khi trang có biểu diễn thứ hai của $p$, tức hình H2 với nhãn "p = 8". Hiện hình bộ nhớ không biểu diễn $p$.

**`s02-09`: bất biến có đủ cách giữ và vế dừng.** Bản dưới đây khoảng 42 từ, cần rút thêm vài từ để dưới trần 40:
- "**Bất biến:** đoạn của $L$ đã sắp, rời nhau, phủ $r$."
- khởi tạo | "*tạo đoạn*: sắp từng nhóm rời nhau"
- duy trì | "*lượt trộn j*: trộn giữ đủ bản ghi, ra đã sắp"
- kết thúc | "$K\ge2$: số đoạn giảm; *lượt cuối* ra một dãy"

Việc của sinh viên giữ nguyên: kiểm trên ba cột hình `s02-05` (4, 2, 1 đoạn, mỗi cột đủ 12 bản ghi).

**`s02-10`: nối từng hàng với bộ đếm và thêm bộ nhớ.**
- Thêm cột cuối "12 bản ghi" với các ô "24 · 8", "24 · 24", "12 · 12". Số trong ô không tính. Sinh viên thấy mỗi hàng của bảng là một lớp bộ đếm ở `s02-05`.
- Trong ô hàng (1), cụm "đọc ghi liền" có thể thêm "mỗi đoạn 1 + 1".
- Nếu còn chỗ: "**Bộ nhớ:** $M$ khối ($K$ vào, 1 ra); heap $O(\log K)$ mỗi bản ghi."

**`s02-12`.** Thêm "**Gợi ý:** $K=M-1=2$; viết bốn đoạn trước."

---

## 5. Hình đề xuất (mô tả bằng lời)

**H2, `s02-03`: "Số đoạn qua từng lượt", đặt cạnh hình bộ nhớ.**
- Một hàng chín ô số: 134 → 67 → 34 → 17 → 9 → 5 → 3 → 2 → 1. Mỗi mũi tên ghi "÷2".
- Các bước có số lẻ (67 → 34, 17 → 9, 9 → 5, 5 → 3, 3 → 2) có ô cuối viền đậm, nhãn "nhóm cuối 1 đoạn". Đây là lý do của dấu làm tròn lên.
- Ngoặc dưới tám mũi tên, nhãn "p = 8" tô `term-c`.
- Không vẽ chuỗi 4 → 2 → 1 của mười hai bản ghi, để khỏi lộ câu hỏi ở `s02-05`.

**H4, `s02-07`: "Trộn nhóm đầu", 7 lớp.** Đây là bản thay bảng vết, nếu dựng được.
- Trái: hai dải "đoạn 1" a19 | d31 | g24 và "đoạn 2" b14 | c33 | e16.
- Giữa: hộp "bộ nhớ 3 khối" chia ba ô "vào 1", "vào 2", "ra"; bên dưới là heap hai ô.
- Phải: dải "đoạn mới" dài dần.
- Lớp 0, *nạp khối đầu*: a19 và b14 vào ô "vào 1", "vào 2"; nhãn "đọc"; bộ đếm "đọc 2 · ghi 0".
- Lớp 1–6: bản ghi lấy ra viền đậm, đi qua ô "ra" sang đoạn mới; khối vừa đọc viền đậm. Bộ đếm cộng dồn tới "đọc 6 · ghi 6".
- Lớp 5 và 6 có nhãn "đoạn 2 hết", "đoạn 1 hết".

**H6, `s02-11`: "Thời gian chia hai phần".** Ba thanh ngang trên cùng trục tuyến tính 0 – 41 000 ms, theo kiểu `sap-qua-chi-muc-thoi-gian-slide.svg` của `s01-08`:
- "qua chỉ mục": định vị 40 000 (`term-b`) + truyền 1 000 (`term-a`);
- "M = 3": 25 072 + 680, nhãn "p = 8";
- "M = 25": 1 728 + 120, nhãn "p = 1".

Phần định vị chiếm gần trọn mỗi thanh, và sinh viên nhìn thấy ngay đó là thứ mạch 3 phải cắt. Trang thành trang có hình, trần 30. Mặt trang hiện khoảng 22 từ, cộng câu "Còn tốn" vẫn vừa trần. Nếu không đủ chỗ cho cả bảng và hình, bỏ hai cột Truyền và Định vị của bảng; hình đã mang hai con số đó.

**H1, `s02-02` (trang định nghĩa sau khi đổi chỗ).** Giữ đặc tả của nhận xét trước:
- hàng trên: mười hai ô, ngoặc gom từng ba ô;
- hàng giữa: đoạn [a19, d31, g24] viền đậm; trộn hai đoạn đầu thành sáu bản ghi;
- hàng dưới: phi ví dụ [g24, a19, d31] và [c33, b14, e16] cho ra c33 trước b14, khoanh đậm, nhãn "sai thứ tự".

---

## 6. Bất nhất nội bộ còn lại

- `s02-05` kế thừa "$D=4$, $p=2$ (`s02-03`)", nhưng `s02-03` đã bỏ dòng này (v4). `s02-05` cũng kế thừa "mười hai bản ghi (`s02-02`)", nhưng `s02-02` chỉ có [a19, d31, g24].
- `s02-06`: "Mật độ" ghi khoảng 22 từ, "Số đếm" ghi khoảng 37. Tệp chung mục 4 ghi 12 dòng và khoảng 24 từ, trong khi listing thực có 11 dòng.
- `s02-08` nhắc `ghi_ra=False`, nhưng listing không có tham số này.
- `s02-03` giao việc "tính $D$ và $p$", nhưng đáp án in sẵn trên trang và trang không có fragment.
- `s02-07`: mục "Sản phẩm" đòi giải thích qua đoạn nguồn, nhưng bảng không ghi đoạn nguồn. Fragment ghi theo hai nhãn, bỏ nhãn *nạp khối đầu* của listing.
- `s02-02`: "Mạch / bước" ghi "kèm ví dụ và phi ví dụ", "Sản phẩm" ghi "c33 ra trước b14", nhưng mặt trang không có phi ví dụ.

---

## 7. Chấm điểm

Mục Kể lại như sinh viên vẫn chưa làm được đầy đủ chỉ từ mặt trang. Bốn chỗ thiếu: lý do của lần định vị xen kẽ, nhóm cuối thiếu, listing ghi hai lần, và đoạn nguồn trong bảng vết `s02-07`. Ý 3 cũng chưa đầy đủ: thiếu công thức ms, dấu làm tròn lên và bước $D\le M-1$. Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" chưa thể từ 9 trở lên.

Điểm tăng nhờ bốn sửa đổi: gỡ mâu thuẫn ở `s02-10`, gắn đúng lý do ở `s02-06`, thêm hàng mốc 41 000 ms ở `s02-11`, và bỏ lỗi về `Dia` ở `s02-08`. "Trực quan hóa" giữ nguyên vì không có hình mới.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

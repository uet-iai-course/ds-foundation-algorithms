# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 6,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 2 (Bài 13): sắp xếp–trộn ngoài bộ nhớ, `s02-00` … `s02-12`

Đầu vào là `storyboard-mach.md` mạch 2. Tôi đối chiếu với `storyboard-chung.md` và ghi chú §1.2 và §2.

---

## 1. Kể lại như sinh viên

Tôi chỉ dùng mục "Mặt trang" và hình dự kiến của mạch 2.

### 1.1 Ý đồ của phần này

Bảng cần sắp lớn hơn bộ nhớ. Đọc khối liền nhau rẻ hơn nhiều so với đọc khối rải rác: 400 khối mất 44 ms so với 1 640 ms (`s02-01`). Vì vậy thuật toán cắt bảng thành các đoạn đã sắp, mỗi đoạn vừa bộ nhớ, rồi trộn chúng qua vài lượt, mỗi lượt đọc tuần tự. Phần này đi từ bốn tính chất, qua ý tưởng, mã giả và chạy tay trên mười hai bản ghi, tới tính đúng và chi phí: 25 752 ms với $M=3$ và 1 848 ms với $M=25$ cho bảng đăng ký học.

Ba chỗ không kể lại được:

- **Bài toán đúng ra là gì.** Đầu vào ($r$, $b_r$, $A$, $M<b_r$), đầu ra, và quy ước "không tính lần ghi kết quả cuối" không có trên mặt trang nào của mạch 2. Không rút ra được từ trang chiếu (`s02-00`, `s02-01`). Sinh viên phải nhớ từ mạch 1.
- **Vì sao cách đang có không dùng được.** Con số 41 000 ms của cách sắp qua chỉ mục không xuất hiện trong mạch 2. `s02-01` dùng 1 640 ms, một số mới so với `s01-08`. Không rút ra được từ trang chiếu (`s02-01`).
- **Đích đến.** `s02-11` cho 25 752 và 1 848 ms nhưng không so với 41 000 ms. Sinh viên không biết thuật toán đã thắng bao nhiêu, nên không đóng được câu hỏi trung tâm. Không rút ra được từ trang chiếu (`s02-11`). Mục "Mục đích" của trang có nêu phép so này, nhưng mặt trang thì không.

### 1.2 Các thuật toán

**a) SẮP-XẾP-NGOÀI, thuật toán chính, gồm TẠO-ĐOẠN và MỘT-LƯỢT-TRỘN**

- **Ý tưởng trong một câu.** Sắp từng phần $M$ khối trong bộ nhớ để có các đoạn, rồi trộn $M-1$ đoạn một lúc cho tới khi còn một dãy. Câu này lấy được từ tiêu đề `s02-03`.
- **Các bước, kể bằng lời.**
  1. Đọc lần lượt từng phần $M$ khối, sắp trong bộ nhớ, ghi ra thành một đoạn.
  2. Khi còn hơn $K=M-1$ đoạn, gom từng nhóm $K$ đoạn liền nhau, trộn mỗi nhóm thành một đoạn mới và ghi ra đĩa.
  3. Khi còn không quá $K$ đoạn, trộn chúng lần cuối và chuyển thẳng ra, không ghi đĩa.

  Phần này lấy được từ `s02-04` và lớp hình của `s02-06`.
- **Vì sao giải được vấn đề.** Sinh viên kể được ý "mỗi lượt đọc, ghi mỗi khối một lần" (`s02-10`) và "số lượt cỡ $\log$" (`s02-01`). Còn ý vì sao cách này tránh được lần định vị rải rác, tức đọc và ghi cả đoạn liền một mạch, thì không rút ra được từ trang chiếu (`s02-03`, `s02-10`). Dòng "đọc ghi xen kẽ" ở `s02-10` quá cô đọng để giải thích việc đó.
- **Vì sao $K=M-1$ chứ không phải $M$.** Rút ra được từ hình `bo-nho-tron-slide.svg` (`s02-03`): một khối dành cho đầu ra.
- **Khác phương pháp trước ở đâu.** `s02-03` chỉ ghi "Tương tự sắp xếp trộn trong bộ nhớ". Ba điểm khác trong ghi chú §2.2 không có trên trang: đoạn ban đầu dài $M$ khối thay vì một phần tử, đoạn nằm trên đĩa, và trộn $M-1$ đường thay vì hai. Không rút ra được từ trang chiếu (`s02-03`). Phần so với cách sắp qua chỉ mục của mạch 1 cũng không có (`s02-01`, `s02-11`).
- **Trường hợp nhóm cuối ít hơn $K$ đoạn.** Không rút ra được từ trang chiếu (`s02-02`, `s02-04`). Định nghĩa ghi "trộn mọi nhóm $K$ đoạn", và listing ghi "mỗi nhóm $K$ đoạn liền nhau".

**b) TRỘN-NHIỀU-ĐƯỜNG, thủ tục con**

- **Ý tưởng.** Giữ trong một cấu trúc heap bản ghi đầu của mỗi đoạn. Mỗi lần lấy ra bản ghi nhỏ nhất, rồi đẩy vào bản ghi kế của cùng đoạn. Lấy được từ `s02-05` và `s02-07`.
- **Các bước.** Nạp khối đầu của mỗi đoạn và vun heap. Lặp lại việc lấy đỉnh, thêm vào khối ra (khối ra đầy thì ghi), nạp khối kế khi khối đệm của đoạn đó hết, và đẩy bản ghi kế vào heap. Sinh viên kể được.
- **Vì sao ra đúng thứ tự.** Lý do "heap luôn giữ bản ghi nhỏ nhất chưa lấy của mỗi đoạn; mỗi đoạn đã sắp, nên đỉnh heap nhỏ nhất trong mọi bản ghi chưa lấy" không có trên mặt trang. `s02-05` chỉ phát biểu mệnh đề. Không rút ra được từ trang chiếu (`s02-05`). `storyboard-chung.md` mục 4 có hứa "một dòng" lý do này, nhưng mặt trang không có.
- **Vì sao mỗi khối chỉ đọc một lần.** Bảng vết `s02-07` không có cột đọc khối. Cột "Đẩy vào" gộp cả việc đọc khối lẫn việc đẩy vào heap. Câu "khối của đoạn 2 chỉ được đọc khi b14 ra" không đọc được trực tiếp từ bảng. Không rút ra được từ trang chiếu (`s02-07`), trừ khi sinh viên tự suy ra "mỗi khối một bản ghi, nên mỗi lần đẩy vào là một lần đọc".
- **Khác cách trộn hai dãy trong CTDL.** Có $q$ đầu dãy nên cần heap thay cho một phép so sánh. Sinh viên tự suy ra được, nhưng trang không nói.

### 1.3 Các công thức chính

**$p=\lceil\log_{M-1}D\rceil$, với $D=\lceil b_r/M\rceil$** (`s02-03`)

- $D$ là số đoạn sau bước tạo đoạn: có chú giải (1). Phép chia cho $M$ là "mỗi đoạn dài $M$ khối" (`s02-01`, hàng 2). Kể được.
- Cơ số $M-1$ là số đoạn trộn một lúc. Kể được từ hình.
- $\log$ là số lần chia $D$ cho $M-1$ tới khi còn 1, nhờ dòng "Trực quan. Mỗi lượt chia số đoạn cho $M-1$". Kể được.
- Dấu làm tròn lên (cả hai dấu $\lceil\ \rceil$) đến từ đoạn cuối ngắn hơn và nhóm cuối có thể ít hơn $K$ đoạn. Không rút ra được từ trang chiếu (`s02-03`).
- $p$ có tính cả lượt cuối hay không: chỉ biết được ở `s02-06` (đáp án 2). Ở `s02-03` thì chưa rõ, nhất là khi vòng lặp của `s02-04` chỉ chạy một lần.

**Lần truyền $b_r(2p+1)$** (`s02-10`)

Kể được từng phần:

- *Tạo đoạn* đọc và ghi mỗi khối: $2b_r$.
- $p-1$ lượt trộn giữa chừng cũng đọc và ghi mỗi khối: $2b_r(p-1)$.
- *Lượt cuối* chỉ đọc: $b_r$.

Vì sao lượt cuối không ghi thì trang chỉ ngầm nói qua chữ "chuyển thẳng ra" (`s02-04`). Quy ước không tính lần ghi kết quả cuối không có trên trang.

**Lần định vị $2\lceil b_r/M\rceil+b_r(2p-1)$** (`s02-10`)

- Hạng $2\lceil b_r/M\rceil$ nghĩa là mỗi đoạn được đọc liền một lần và ghi liền một lần, nên tốn hai lần định vị. Không rút ra được từ trang chiếu (`s02-10`).
- Hạng $2b_r$ mỗi lượt trộn và $b_r$ ở lượt cuối nghĩa là đầu đọc nhảy giữa các đoạn và đoạn ra, nên mỗi khối một lần định vị. Chỉ có cụm "đọc ghi xen kẽ". Không rút ra được từ trang chiếu (`s02-10`).

**Thời gian (cột ms của `s02-11`)**

Cột này tính bằng $\text{truyền}\cdot0{,}1+\text{định vị}\cdot4$. Cả công thức $b\,t_T+S\,t_S$ lẫn $t_T$, $t_S$ đều không có trên trang. Không rút ra được từ trang chiếu (`s02-11`).

**$b_r\le M(M-1)$ thì một lượt là đủ** (`s02-11`)

Muốn kể được, sinh viên phải tự nối "$D\le K$ thì đi thẳng vào lượt cuối" ở `s02-04` với $D=b_r/M$. Trang không viết bước nối này, nên chỉ kể được một phần (`s02-11`).

---

## 2. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá | Lệch |
|---|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-06` … `s01-08`, `s01-11`) | thiết kế chung đặt ở mạch 1 | **Lệch 1.** Mạch 2 không có dòng nhắc lại bài toán, con số 41 000 ms hay vai trò trong hệ thống thật (`ORDER BY`, chuẩn bị cho kết nối trộn, `GROUP BY`, `tuplesort.c`, MapReduce). Mạch mở thẳng bằng tính chất. |
| 4. Tính chất (có chứng minh nếu có) | `s02-01`, `s02-02` | bốn tính chất có số liệu; `s02-02` là định nghĩa, không phải tính chất | **Lệch 2.** Hai tính chất có chứng minh trong ghi chú là MĐ 13.6 (trộn $q$ đoạn với $q+1$ khối) và BĐ 13.7 (số lượt). MĐ 13.6 lùi xuống `s02-05` (sau listing) và chỉ có phát biểu. BĐ 13.7 nằm trong trang ý tưởng `s02-03` dưới dạng công thức trơn; phép quy nạp bị đẩy vào ghi chú diễn giả. Trên mặt trang, không tính chất nào có lý do hay chứng minh. |
| 5. Ý tưởng | `s02-03` | có hình bộ nhớ | **Lệch 3.** Trang ý tưởng chứa sẵn công thức và số liệu độ phức tạp ($p$, cùng $D=134$, $p=8$ cho bảng 400 khối), tức đem phần đánh giá lên trước mã giả. Phần ý tưởng thật, tức ba điểm khác sắp xếp trộn trong bộ nhớ, thì lại thiếu. |
| 6. Mã giả và chạy tay ngay sau | `s02-04`, `s02-05`, `s02-06` ▶, `s02-07` ▶ | listing đủ hàm con có tên và gọi lại; hai trang ▶ có fragment | **Lệch 4.** Chạy tay của SẮP-XẾP-NGOÀI (`s02-06`) không đứng ngay sau listing của nó (`s02-04`): listing `s02-05` chen giữa. Đề xuất đổi thành `s02-04`, `s02-06`, `s02-05`, `s02-07`, tức thủ tục chính kèm chạy tay của nó, rồi thủ tục trộn kèm chạy tay của nó. |
| 7. Cài đặt | `s02-08` | có trang | **Lệch 5.** Mục đích ghi bốn điểm nhưng mặt trang có ba. Các điểm thiếu lý do "vì sao dễ sai". Thiếu trường hợp biên $b_r\le M$, kiểm $K\ge2$ và nhóm cuối có một đoạn. |
| 8. Đánh giá | `s02-09`, `s02-10`, `s02-11` | có bất biến và thời gian | **Lệch 6.** Thiếu phần **tốt nhất, xấu nhất, trung bình**. NX 13.11 nói chi phí không phụ thuộc thứ tự đầu vào, nên ba trường hợp trùng nhau, nhưng ý này không lên trang. Thiếu **bộ nhớ**: $M$ khối gồm $K$ khối vào và một khối ra, cộng chỗ đĩa tạm cho đoạn mới. Thiếu thời gian CPU, hay ít nhất câu "mô hình chỉ đếm I/O". **Lệch 7.** Ở `s02-09`, phần "cách giữ" bất biến quá mỏng: không nói vì sao các đoạn phân hoạch $r$, không chỉ đúng chỗ dùng MĐ 13.6, thiếu vế **dừng** dù mục đích của trang có nêu. |
| 9. Cải tiến | mạch 3 | đã khai báo là vắng | **Lệch 8**, nhẹ. Mạch 2 không có câu chuyển "còn hai chỗ tốn: mỗi khối trộn tốn một lần định vị; số lượt tăng theo $D$", tức đoạn cuối §2.4 của ghi chú. `s02-11` chỉ có một nửa ý ("định vị chiếm 25 072 ms"). |
| 10. Bài tập | `s02-12` | đúng chỗ | Nên thêm gợi ý $K=M-1=2$. Lời giải của sách dùng trộn ba đường, như ghi chú đã cảnh báo. |

---

## 3. Vấn đề và đề xuất theo trang

Các chỗ rút ra từ mục 1 đứng trước.

### Ưu tiên 1: những chỗ sinh viên không kể lại được

**`s02-01`, thêm nhắc lại bài toán và mốc so sánh.**

- Thêm một dòng "**Nhắc lại:** sắp bảng 400 khối với $M=3$ hay $25$ khối; qua chỉ mục $41\,000$ ms, một lượt quét $44$ ms." Dòng này nối với `s01-08` và đặt đích cho mạch.
- Đổi hàng 1 sang cặp số 44 / 41 000 ms mà sinh viên đã thấy. Nếu giữ 1 640 ms thì ghi rõ "400 khối rải rác".
- Thêm cột thứ ba **"Dùng ở"** với các giá trị TẠO-ĐOẠN (hàng 1, 2), khối đệm của TRỘN-NHIỀU-ĐƯỜNG (hàng 3), vòng `trong khi` của SẮP-XẾP-NGOÀI (hàng 4). Cột này biến việc "nối tính chất với listing" thành chữ trên trang, và phục vụ tiêu chí *Từ lý thuyết đến thuật toán*.
- Hàng 3 thêm lý do: "mỗi dãy đã sắp, nên bản ghi nhỏ nhất của cả $K$ dãy nằm trong $K$ bản ghi đầu".

**`s02-03`, thêm điểm khác biệt và hình cây trộn.**

- Thay câu "Tương tự sắp xếp trộn trong bộ nhớ" bằng bảng ba hàng `Trong bộ nhớ | Ngoài bộ nhớ`:
  - đoạn ban đầu: 1 phần tử | $M$ khối;
  - nơi lưu: bộ nhớ | đĩa, trên khối liền nhau;
  - số đường mỗi lần trộn: 2 | $M-1$.
- Thêm **hình cây trộn** (mô tả ở mục 4, hình H2) để "chia lặp cho $M-1$" thành $\log$ hiện ra bằng mắt, và để giải thích dấu làm tròn lên (nhóm cuối thiếu).
- Nếu cần chỗ trên trang, chuyển dòng $b_r=400$, $D=134$, $p=8$ sang `s02-11`, nơi nó vốn được dùng. Cách này cũng gỡ Lệch 3.

**`s02-05`, thêm dòng lý do.**

- Thêm dưới mệnh đề: "**Vì:** heap luôn giữ bản ghi nhỏ nhất chưa lấy của mỗi đoạn; mỗi đoạn đã sắp nên đỉnh heap nhỏ nhất trong mọi bản ghi chưa lấy." Dòng này khoảng 25 từ, nên trang lên khoảng 49 từ, quá trần 40. Cần rút gọn mệnh đề thành "$q$ đoạn, $q+1$ khối: ra theo $A$; mỗi khối vào đọc một lần".
- Đây là chứng minh ngắn của tính chất (bước 4). Nếu theo Lệch 2, có thể đưa cả mệnh đề lẫn dòng lý do lên `s02-02`, đúng như `storyboard-chung.md` mục 4 đã ghi.

**`s02-07`, làm lộ việc đọc khối và đoạn ra.**

- Đổi cột "Đẩy vào" thành "Đọc khối, đẩy vào", và ghi đoạn của mỗi bản ghi, ví dụ "d31 (đ.1)".
- Ghi hai đoạn vào phía trên bảng: đoạn 1 [a19, d31, g24], đoạn 2 [b14, c33, e16].
- Tốt hơn nữa, thay bảng bằng hình chồng lớp (hình H4). Đó là trang có hình nên trần 30, nhưng bản ghi trong hình không bị tính, nên lại nhẹ hơn bảng (đang 35 từ).
- Ghi thêm "khối ra: ghi sau mỗi bản ghi ($f_r=1$)" để thấy 6 lần ghi.

**`s02-10`, giải thích lần định vị bằng hình.**

- Thêm hình "đầu đọc" (hình H5) và hai dòng thay cho "đọc ghi xen kẽ":
  - "*Tạo đoạn*: đọc liền, ghi liền mỗi đoạn, hai lần định vị mỗi đoạn."
  - "*Trộn*: đầu đọc nhảy giữa các đoạn, mỗi khối một lần định vị."
- Thêm vào dòng "Mô hình:" cụm "không tính ghi kết quả cuối".
- Thêm dòng "**Nhận xét.** Chi phí chỉ phụ thuộc $b_r$, $M$: tốt nhất = xấu nhất = trung bình." Dòng này gỡ Lệch 6.
- Thêm dòng **bộ nhớ**: "$M$ khối ($M-1$ vào, 1 ra); đĩa tạm thêm $b_r$ khối mỗi lượt."

**`s02-11`, đóng câu hỏi trung tâm.**

- Thêm cột hay dòng "so với 41 000 ms: nhanh 1,6 lần ($M=3$), 22 lần ($M=25$)".
- Thêm dòng "Mô hình: ms $=0{,}1\cdot$truyền $+\,4\cdot$định vị".
- Viết rõ bước nối: "một lượt khi $D\le M-1$, tức $b_r\le M(M-1)$".
- Câu chuyển sang mạch 3: "Còn tốn: mỗi khối trộn một lần định vị; $M$ nhỏ thì nhiều lượt."
- Thêm hình bậc thang (hình H6) nếu tách được bảng.

### Ưu tiên 2: trình tự và tính đúng

**`s02-04` và `s02-06`.**

- Đổi thứ tự trang như ở Lệch 4.
- Trong listing, thêm chú thích `▷ chạy p − 1 lần` cạnh vòng `trong khi` và `▷ lượt thứ p` ở dòng lượt cuối. Như vậy câu hỏi "mấy lượt?" ở `s02-06` không bị nhầm giữa "số lần lặp" (1) và "số lượt" (2).
- Thêm $A$ vào phần đầu vào: "$r$ trên $b_r$ khối, thuộc tính $A$, $M\ge3$".

**`s02-06`.**

- Mục đích của trang là "phân biệt số lần trộn và số lượt", nhưng mặt trang không có con số số lần trộn. Thêm vào lời giải: "3 lần trộn (2 ở lượt 1, 1 ở lượt cuối), 2 lượt".
- Dưới mỗi cột của hình, ghi số đoạn $D=4$, $2$, $1$ và **bộ đếm I/O cộng dồn**: truyền 24, 48, 60; định vị 8, 32, 44. Bộ đếm này là cầu nối ví dụ–toán sang `s02-10` (hình H3).

**`s02-02`.**

- Mục "Việc" và mục "Bằng chứng" nhắc tới phi ví dụ (c33 ra trước b14), nhưng mặt trang không có phi ví dụ.
- Mười hai bản ghi đầu vào cũng không có trên trang, dù `s02-06` ghi kế thừa chúng từ `s02-02`.
- Đề xuất đổi trang thành trang có hình (hình H1): đầu vào, một đoạn, trộn hai đoạn, và phi ví dụ.
- Sửa định nghĩa lượt trộn thành "nhóm $K$ đoạn liền nhau, nhóm cuối có thể ít hơn".

**`s02-09`.**

- Viết lại bảng như sau:
  - khởi tạo: "nhóm $M$ khối rời nhau, mỗi nhóm sắp xong";
  - duy trì: "trộn giữ đúng tập bản ghi và thứ tự (mệnh đề `s02-05`)";
  - kết thúc: "vòng dừng khi $\le K$ đoạn; lượt cuối ra một dãy".
- Thêm dòng **dừng**: "mỗi lượt số đoạn giảm vì $K\ge2$".
- Giải thích "phân hoạch" bằng cụm "mỗi bản ghi ở đúng một đoạn".
- Gắn vào hình `s02-06`: "cột 2: 4 đoạn đã sắp, đủ 12 bản ghi".

**`s02-08`.** Nêu đủ bốn điểm, mỗi điểm kèm một cụm "vì sao":

- phần tử heap có chỉ số đoạn, để biết đoạn nào cần nạp và để không phải so hai bản ghi khi khóa bằng nhau;
- `ghi_ra=False` ở lượt cuối, vì quy ước không tính ghi kết quả;
- $b_r\le M$ thì sắp một lần rồi trả kết quả;
- $K=\lfloor M/b_b\rfloor-1$ phải $\ge2$.

Thêm thêm dòng "Chạy `sap_xep_ngoai.py`: 60 lần truyền, 44 lần định vị". `s02-10` ghi kế thừa hai số này từ `s02-08`, nhưng chúng chưa có trên mặt trang `s02-08`.

**`s02-12`.** Thêm "**Gợi ý:** $K=M-1=2$; viết bốn đoạn trước."

### Bất nhất nội bộ storyboard

- MĐ 13.6: `storyboard-chung.md` mục 4 ghi phát biểu ở `s02-02` kèm một dòng lý do. Tệp mạch đặt ở `s02-05` và không có dòng lý do.
- TRỘN-NHIỀU-ĐƯỜNG: mục 4 của tệp chung ghi 12 dòng, tệp mạch ghi 11 dòng.
- `s02-08`: mục đích ghi "bốn điểm", mặt trang có "ba mục".
- `s02-10` ghi kế thừa "60 và 44 (`s02-08`)", nhưng hai số này không có trên `s02-08`.
- `s02-06` ghi kế thừa "mười hai bản ghi (`s02-02`)", nhưng `s02-02` không liệt kê mười hai bản ghi.
- `s02-03` giao việc "tính $D$, $p$", nhưng đáp án in sẵn trên mặt trang và trang không có fragment. Nên để lời hỏi ở ghi chú diễn giả, hoặc ghi rõ đây là trang xác nhận.

---

## 4. Hình đề xuất (mô tả bằng lời)

**H1, `s02-02`: "Đoạn, trộn, phi ví dụ"** (sửa thành trang có hình)

- Hàng trên: mười hai ô theo thứ tự vào g24, a19, d31, c33, b14, e16, r16, d21, m3, p2, d7, a14. Ngoặc gom từng ba ô, nhãn "khối liền nhau".
- Hàng giữa, trái: ô [a19, d31, g24] viền đậm, nhãn "đoạn". Hàng giữa, phải: hai đoạn [a19, d31, g24] và [b14, c33, e16], mũi tên "trộn 2 đường" tới [a19, b14, c33, d31, e16, g24].
- Hàng dưới: phi ví dụ. Hai nhóm chưa sắp [g24, a19, d31] và [c33, b14, e16], mũi tên "cùng cách trộn" tới c33, b14, e16, g24, a19, d31. Cặp c33, b14 khoanh đậm, nhãn "sai thứ tự".

**H2, `s02-03`: "Cây trộn"**, đặt cạnh `bo-nho-tron-slide.svg`

- Bên trái: cây của mười hai bản ghi gồm bốn lá "đoạn" (mức "tạo đoạn"), hai nút (mức "lượt 1"), một gốc (mức "lượt cuối"), nhãn "K = 2".
- Bên phải: một cột số đoạn 134, 67, 34, 17, 9, 5, 3, 2, 1, có tám mũi tên "÷2, làm tròn lên", nhãn "p = 8".
- Số 67 và 17 có dấu "nhóm cuối thiếu" để giải thích dấu làm tròn lên.
- Tô $p$ bằng `term-c`, vì trang đã có công thức của cùng đại lượng.

**H3, `s02-06`: bổ sung cho lớp 1–3 của `sap-xep-12-run`**

- Dưới mỗi cột có hai dòng: "D = 4" và "truyền 24 · định vị 8" (lớp 1); "D = 2" và "48 · 32" (lớp 2); "D = 1" và "60 · 44" (lớp 3).
- Số truyền tô `term-a`, số định vị tô `term-b`, khớp bảng `s02-10`.

**H4, `s02-07`: "Trộn nhóm đầu", chồng 6 lớp, thay cho bảng vết**

- Hai dải ngang "đoạn 1" a19 | d31 | g24 và "đoạn 2" b14 | c33 | e16. Mỗi ô là một khối; con trỏ đặt ở khối đang trong bộ nhớ.
- Hộp "heap" giữ hai bản ghi. Dải "đoạn mới" dài dần.
- Mỗi lớp thêm ba thứ: bản ghi lấy ra (viền đậm, mũi tên "lấy" sang đoạn mới), khối vừa đọc (viền đậm, nhãn "đọc"), và bản ghi đẩy vào heap.
- Lớp 5 và 6 có nhãn "đoạn 2 hết", "đoạn 1 hết".
- Có một bộ đếm nhỏ "đọc: 6 khối, mỗi khối một lần".

**H5, `s02-10`: "Đầu đọc nhảy bao nhiêu lần"**

- Trái, "tạo đoạn": một dải 12 khối. Mỗi nhóm ba khối có một mũi tên cong "đọc liền" và một mũi tên "ghi liền", nhãn "2 lần định vị mỗi đoạn · 8".
- Phải, "trộn": ba dải "đoạn 1", "đoạn 2", "đoạn ra", với đường zigzag của đầu đọc đi qua lại, nhãn "mỗi khối 1 lần định vị · 24 (lượt 1), 12 (lượt cuối)".
- Tổng "44" tô `term-b`.

**H6, `s02-11`: "Thời gian theo $M$"**, đồ thị bậc thang

- Trục ngang $M$, trục dọc thời gian theo thang logarit.
- Các điểm, tôi tự tính lại theo ĐL 13.10 với $b_r=400$ và cần đối chiếu bằng gói mã:

| $M$ | $p$ | Thời gian |
|---|---|---|
| 3 | 8 | 25 752 ms |
| 5 | 4 | 12 200 ms |
| 9 | 2 | 5 360 ms |
| 20 | 2 | 5 160 ms |
| 21 | 1 | 1 880 ms |
| 25 | 1 | 1 848 ms |

- Vạch ngang tham chiếu "qua chỉ mục: 41 000 ms" và "một lượt quét: 44 ms".
- Bậc nhảy giữa $M=20$ và $M=21$ có nhãn "$p$: 2 → 1".
- Mỗi cột chia hai phần, định vị (`term-b`) và truyền (`term-a`), để thấy định vị chiếm gần hết.

---

## 5. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7 |

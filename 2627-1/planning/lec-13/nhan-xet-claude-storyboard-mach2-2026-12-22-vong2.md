# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 6,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Tôi đã đọc xong storyboard mạch 2, nhận xét trước và ghi chú §1–§2. Báo cáo đầy đủ ở dưới.

# Rà soát lại storyboard mạch 2 (Bài 13): sắp xếp–trộn ngoài bộ nhớ, `lec13-s02-00` … `s02-12`

Mã trang bên dưới viết tắt dạng `s02-xx`. Nhận xét trước được viết cho bản cũ, khi listing TRỘN-NHIỀU-ĐƯỜNG còn ở `s02-05` và trang chạy tay các lượt ở `s02-06`. Bản này đã đổi hai trang cho nhau, nên mọi mã trang dưới đây theo đánh số mới.

**Tóm tắt.** Bản sửa đã làm phần dễ của nhận xét trước:
- đổi thứ tự trang để listing đi ngay với chạy tay của nó;
- thêm bộ đếm I/O cộng dồn vào hình chạy tay;
- thêm cột "Số lần" vào bảng chi phí;
- ghi "bỏ lần ghi cuối";
- thêm tỉ số nhanh hơn 1,6 và 22 lần;
- đưa 60 và 44 lên `s02-08`.

Phần khó gần như chưa làm: ba trang mở mạch (`s02-01` … `s02-03`), hình mới, bất biến, và câu chuyển sang mạch 3. Bản sửa còn đưa vào ba chỗ mâu thuẫn mới. Lý do thêm ở `s02-06` gắn nhầm vào mệnh đề. Dòng "Mô hình" ở `s02-10` mâu thuẫn với hàng *tạo đoạn* trong chính bảng đó. Dòng về `Dia` ở `s02-08` trái với mô hình đếm định vị.

---

## 1. Kể lại như sinh viên

Tôi chỉ dùng mục "Mặt trang" và hình dự kiến của mạch 2.

### 1.1 Ý đồ

Một bảng lớn hơn bộ nhớ cần được sắp. Đọc khối liền nhau rẻ hơn hẳn: 400 khối tốn 44 so với 1 640 ms (`s02-01`). Vì thế thuật toán sắp từng phần $M$ khối trong bộ nhớ thành các đoạn, rồi trộn các đoạn qua vài lượt, và đếm được mọi lần đọc ghi (`s02-00`). Mạch đi từ bốn tính chất, qua ý tưởng, mã giả, hai lần chạy tay trên mười hai bản ghi, cài đặt và tính đúng, tới chi phí. Trên bảng đăng ký học, thuật toán nhanh hơn cách sắp qua chỉ mục 1,6 lần ($M=3$) và 22 lần ($M=25$) (`s02-11`).

So với lần trước, sinh viên đã kể được đích đến, nhờ dòng "Diễn giải" ở `s02-11`. Đầu vào và đầu ra cũng đã có trên `s02-04`. Còn thiếu ba chỗ:

- **Mốc so sánh.** Con số 41 000 ms và lý do của nó (mỗi bản ghi một lần định vị, 10 000 lần) vẫn không có trên trang nào của mạch. Sinh viên đọc "nhanh hơn 1,6 lần" mà không biết so với bao nhiêu, và không giải thích được vì sao chỉ 1,6 lần. **Không rút ra được từ trang chiếu (`s02-01`, `s02-11`).**
- **Số 1 640 ms.** Trang không nói đó là 400 khối *rải rác*, cũng không nói nó khác 41 000 ms ở `s01-08` thế nào. Sinh viên có thể đoán được từ chữ "liền nhau rẻ hơn", nhưng hai con số mâu thuẫn bề ngoài (`s02-01`).
- **Đầu vào trên `s02-04` thiếu.** Dòng "**Đầu vào:** $r$, $M\ge3$" không có $b_r$ và $A$. Điều kiện $M<b_r$ cũng không có.

### 1.2 Các thuật toán

**a) SẮP-XẾP-NGOÀI, gồm TẠO-ĐOẠN và MỘT-LƯỢT-TRỘN (thuật toán chính)**

- **Ý tưởng trong một câu.** Sắp từng phần $M$ khối thành đoạn, rồi trộn $M-1$ đoạn một lúc cho tới khi còn một dãy. Câu này lấy được từ tiêu đề `s02-03`.
- **Các bước.** Kể được từ `s02-04`, và nay có hình chạy tay ngay sau ở `s02-05`:
  1. Đọc từng phần $M$ khối, sắp, ghi liền thành một đoạn (bốn đoạn, bộ đếm 24 · 8).
  2. Khi còn hơn $K$ đoạn, trộn từng nhóm $K$ đoạn thành đoạn mới và ghi ra (hai đoạn, 48 · 32).
  3. Trộn lần cuối và chuyển thẳng ra (dãy đã sắp, 60 · 44).

  Trang này là chỗ tốt nhất của mạch.
- **Vì sao giải được vấn đề.** Sinh viên kể được ý "mỗi lượt đọc, ghi mỗi khối một lần" (`s02-10`) và "số lượt cỡ log" (`s02-01`). Lý do định lượng khiến cách này thắng thì không có: qua chỉ mục, *mỗi bản ghi* tốn một lần định vị; sắp xếp–trộn chỉ tốn một lần định vị *mỗi khối mỗi lượt*, và số lượt nhỏ. **Không rút ra được từ trang chiếu (`s02-11`).**
- **Khác sắp xếp trộn trong bộ nhớ ở đâu.** `s02-03` ghi "Như sắp xếp trộn trong bộ nhớ, nhưng đọc ghi theo khối". Sinh viên ghép được hai điểm khác từ tiêu đề trang: đoạn đầu dài $M$ khối, và trộn $M-1$ đường. Điểm "đoạn nằm trên đĩa" thì phải tự suy. Câu trên trang nêu đúng điểm mờ nhất trong ba điểm, nên kể được nhưng phải đoán (`s02-03`).
- **Vì sao $K=M-1$.** Kể được từ hình `bo-nho-tron-slide.svg` (`s02-03`): một khối dành cho đầu ra.
- **Nhóm cuối có ít hơn $K$ đoạn thì sao.** **Không rút ra được từ trang chiếu (`s02-02`, `s02-04`).** Ví dụ mười hai bản ghi chia đều, nên không bao giờ gặp trường hợp này.
- **Lượt cuối có ghi ra đĩa không, và mỗi lượt ghi mấy lần.** Mặt trang gây nhầm, chi tiết ở §1.2 b.

**b) TRỘN-NHIỀU-ĐƯỜNG (thủ tục con)**

- **Ý tưởng.** Cấu trúc heap giữ bản ghi đầu của mỗi đoạn. Mỗi lần lấy đỉnh ra, rồi đẩy vào bản ghi kế của cùng đoạn. Kể được từ `s02-06` và `s02-07`.
- **Các bước.** Kể được từ listing `s02-06`.
- **Vì sao đầu ra đúng thứ tự.** Lý do nửa chừng "heap luôn giữ bản ghi nhỏ nhất chưa lấy của mỗi đoạn" đã lên trang, nhưng có hai vấn đề:
  - Nó gắn sau mệnh đề **"mỗi khối đầu vào đọc đúng một lần"**. Lý do này không chứng minh được mệnh đề đó. Mệnh đề "đọc một lần" đúng vì khối kế chỉ được đọc khi khối trước của cùng đoạn đã hết.
  - Nó thiếu vế "mỗi đoạn đã sắp, nên đỉnh heap nhỏ nhất trong mọi bản ghi chưa lấy". Không có vế này thì không suy ra thứ tự ra.

  Sinh viên chép lại sẽ thành một lập luận sai. **Không rút ra được đúng từ trang chiếu (`s02-06`).**
- **Vì sao mỗi khối chỉ đọc một lần.** Đã khá hơn: cột "Đọc, đẩy vào" ở `s02-07` cho thấy mỗi lần lấy ra kéo theo đúng một lần đọc. Còn hai chỗ hở:
  - Bảng không ghi bản ghi nào thuộc đoạn nào. Muốn nói "c33 được đọc khi b14 ra vì cùng đoạn 2", sinh viên phải lật lại `s02-05`.
  - Bước *nạp khối đầu*, tức hai lần đọc a19 và b14, không có hàng nào. Sinh viên đếm được 4 lần đọc trong bảng thay vì 6.
- **Khối ra và lần ghi.** Ở `s02-06`, TRỘN-NHIỀU-ĐƯỜNG tự ghi khối ra khi đầy. Ở `s02-04`, MỘT-LƯỢT-TRỘN lại có dòng "ghi đoạn mới ra đĩa". Đọc theo nghĩa đen, mỗi lượt ghi hai lần. Ở lượt cuối, SẮP-XẾP-NGOÀI ghi "chuyển thẳng ra", nhưng listing TRỘN-NHIỀU-ĐƯỜNG không có nhánh nào "không ghi". **Không kể được nhất quán từ trang chiếu (`s02-04`, `s02-06`).**
- **Khác cách trộn hai dãy (CTDL).** Có $q$ đầu dãy nên cần heap. Sinh viên tự suy được, trang không nói.

### 1.3 Các công thức chính

**$p=\lceil\log_{M-1}D\rceil$, $D=\lceil b_r/M\rceil$ (`s02-03`)**
- $D$ là số đoạn ban đầu (chú giải (1)). Phép chia cho $M$ đến từ "đoạn đầu dài $M$ khối" (`s02-01`). Kể được.
- Cơ số $M-1$ là số đường trộn (hình). Kể được.
- $\log$ nghĩa là "mỗi lượt chia số đoạn cho $M-1$", theo dòng "Trực quan". Kể được.
- Hai dấu làm tròn lên đến từ đoạn cuối ngắn và nhóm cuối thiếu. **Không rút ra được từ trang chiếu (`s02-03`).**
- $p$ có tính lượt cuối không: nay rõ, vì trang chạy tay `s02-05` đứng ngay sau listing và cho "2 lượt" (lượt 1 và lượt cuối).
- $b_r$ là gì: trang không nhắc. Sinh viên phải nhớ "Ký hiệu" của `s01-02`.

**Lần truyền $b_r(2p+1)$ (`s02-10`)**

Kể được trọn: cột "Số lần" cho $1$, $p-1$, $1$, và cột truyền cho $2b_r$, $2b_r$, $b_r$. Lượt cuối không ghi vì "bỏ lần ghi cuối" (dòng Mô hình). Dòng thay số $12\cdot5=60$ khớp bộ đếm 60 của hình `s02-05`. Đây là cải thiện rõ nhất so với lần trước.

**Lần định vị $2\lceil b_r/M\rceil+b_r(2p-1)$ (`s02-10`)**
- Dòng "Mô hình" ghi "mỗi khối một lần định vị". Theo dòng đó, *tạo đoạn* phải tốn $2b_r$ lần định vị, nhưng bảng ghi $2\lceil b_r/M\rceil$. Lý do "đọc liền, ghi liền cả đoạn thì một lần định vị" không có trên trang. Sinh viên chỉ thấy số 8 ở bộ đếm `s02-05` mà không biết vì sao. **Không rút ra được từ trang chiếu (`s02-10`), và trang tự mâu thuẫn.**
- Hạng $2b_r$ mỗi lượt trộn kể được theo dòng Mô hình. Lý do (đọc xen kẽ các đoạn và ghi, nên đầu đọc nhảy mỗi khối) thì không có.

**Cột ms của `s02-11`**

Cột này tính bằng $0{,}1\cdot$truyền $+\,4\cdot$định vị. Cả công thức lẫn $t_T$, $t_S$ đều không có trên mặt trang mạch 2. **Không rút ra được từ trang chiếu (`s02-11`).**

**"Một lượt khi $M\ge21$" (`s02-11`)**

Muốn kể được, sinh viên phải tự nối $D\le M-1$ với $D=\lceil400/M\rceil$. Bước nối không có trên trang, nên chỉ kể được một phần (`s02-11`).

---

## 2. Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Trang (mã mới) | Trạng thái | Nhận xét |
|---|---|---|---|
| Đổi thứ tự: listing chính rồi chạy tay, listing trộn rồi chạy tay | `s02-04` … `s02-07` | **Đã làm, tốt** | Đúng NT-DSFA-14 bước 6. Câu hỏi của mạch nay đứng ngay sau listing. |
| Bộ đếm I/O cộng dồn dưới các cột hình | `s02-05` | **Đã làm, tốt** | "24 · 8", "48 · 32", "60 · 44", khớp bảng `s02-10`; số đã kiểm lại. Thiếu nhãn $D=4,2,1$ và màu `term-a`/`term-b` để nối với `s02-10`. |
| Ghi "3 lần trộn, 2 lượt" vào lời giải | `s02-05` | Chưa | Mục đích "phân biệt số lần trộn và số lượt" vẫn không có trên mặt trang. |
| Lý do của MĐ 13.6 | `s02-06` | **Một phần, có lỗi** | Có nửa lý do, nhưng gắn nhầm vào mệnh đề "đọc một lần" (§1.2 b). |
| Đổi cột "Đẩy vào" thành cột có chữ "đọc" | `s02-07` | Đã làm | "Đọc, đẩy vào". Chưa ghi đoạn của mỗi bản ghi, chưa có hàng *nạp khối đầu*, chưa có hình H4. |
| "Không tính ghi kết quả cuối" | `s02-10` | Đã làm | "bỏ lần ghi cuối". |
| Giải thích lần định vị (H5, hai dòng) | `s02-10` | **Chưa, và sinh lỗi mới** | Cụm "đọc ghi xen kẽ" đã bỏ, thay bằng "mỗi khối một lần định vị", sai với hàng (1). |
| Tốt nhất = xấu nhất = trung bình | `s02-11` | Một phần | "Không phụ thuộc thứ tự đầu vào". Ý đúng, nhưng chưa gọi tên ba trường hợp. |
| Dòng bộ nhớ | `s02-10` | Chưa | |
| So với 41 000 ms | `s02-11` | Một phần | Có tỉ số 1,6 và 22, nhưng không có 41 000 ms. |
| Công thức ms, bước nối $D\le M-1$, câu chuyển sang mạch 3, hình H6 | `s02-11` | Chưa | Bảng đã thêm cột $D$, $K$, $p$, tốt. |
| Dòng "Nhắc lại:" bài toán và mốc 41 000/44 | `s02-01` | Chưa | |
| Cột "Dùng ở" nối tính chất với listing | `s02-01` | Chưa | Việc của sinh viên ở `s02-04` ("chỉ ra dòng dùng tính chất 2, 4") vẫn không có chỗ dựa: bảng tính chất không đánh số. |
| Hàng 3 thêm lý do | `s02-01` | Chưa | |
| Ba điểm khác sắp xếp trộn trong bộ nhớ | `s02-03` | Một phần yếu | "nhưng đọc ghi theo khối" chỉ nêu điểm mờ nhất. |
| Hình cây trộn H2; chuyển dòng 400 khối | `s02-03` | Chưa | Dòng $D=134$, $p=8$ nay trùng cột của `s02-11`. |
| Hình H1, mười hai bản ghi, phi ví dụ, "nhóm cuối có thể ít hơn" | `s02-02` | Chưa | Trang không đổi. |
| Viết lại bất biến; thêm vế dừng; giải thích "phân hoạch" | `s02-09` | Một phần | Có gắn nhãn bước, nhưng hai hàng chỉ nói "đã sắp", không nói "phân hoạch"; thiếu vế dừng; hàng kết thúc không kết luận gì. |
| Bốn điểm cài đặt có "vì sao"; dòng 60/44 | `s02-08` | Một phần | Có dòng 60/44. Thiếu $b_r\le M$ và $K\ge2$. Dòng `Dia` mới sai mô hình (§4). |
| Chú thích "chạy $p-1$ lần" trong listing; thêm $A$ vào đầu vào | `s02-04` | Chưa / một phần | Có $A$ ở đầu ra, đầu vào chưa có. |
| Gợi ý $K=M-1=2$ | `s02-12` | Chưa | Ghi chú cảnh báo sách dùng trộn ba đường, nên gợi ý này cần cho sinh viên. |

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Lệch |
|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 | **Lệch 1 (còn).** Thiết kế chung đặt ba bước này ở mạch 1, chấp nhận được. Mạch 2 vẫn không nhắc lại mốc 41 000 ms, nên sinh viên không biết mạch đang thắng cái gì. Vai trò thực tế (`ORDER BY`, kết nối trộn, `GROUP BY`, `tuplesort.c`) không cần nhắc lại. Riêng mốc số thì cần. |
| 4. Tính chất (có chứng minh nếu có) | `s02-01`, `s02-02`; MĐ 13.6 ở `s02-06`; BĐ 13.7 ở `s02-03` | **Lệch 2 (còn).** Không tính chất nào có lý do trên mặt trang. MĐ 13.6 vẫn đứng sau listing, và lý do gắn sai chỗ. BĐ 13.7 không có lý do cho dấu làm tròn lên. `s02-02` là định nghĩa, không phải tính chất. |
| 5. Ý tưởng | `s02-03` | **Lệch 3 (nhẹ hơn).** Công thức $p$ là BĐ 13.7, một tính chất, nên đặt trước listing chấp nhận được. Dòng $b_r=400$: $D=134$, $p=8$ thì thuộc đánh giá và nay trùng với `s02-11`. Ba điểm khác biệt vẫn thiếu. |
| 6. Mã giả và chạy tay ngay sau, số liệu hiện dần | `s02-04` → `s02-05` ▶ → `s02-06` → `s02-07` ▶ | **Đã sửa Lệch 4.** Còn ba điểm. (a) Chạy tay `s02-07` thiếu bước *nạp khối đầu*: fragment chỉ theo hai nhãn *lấy bản ghi nhỏ nhất*, *nạp khối kế tiếp*. (b) Listing mơ hồ về việc ghi ra (§1.2 b). (c) Listing không xử lý nhóm cuối thiếu. |
| 7. Cài đặt | `s02-08` | **Lệch 5 (còn một phần).** Thiếu trường hợp biên $b_r\le M$ và kiểm $K\ge2$. Dòng `Dia` trái mô hình. |
| 8. Đánh giá: bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | `s02-09` … `s02-11` | **Lệch 6 (giảm).** Ba trường hợp đã có ý ("không phụ thuộc thứ tự"). Vẫn thiếu bộ nhớ và câu "mô hình chỉ đếm I/O". **Lệch 7 (còn).** Bất biến chưa giữ vế "phân hoạch", thiếu vế dừng. |
| 9. Cải tiến | mạch 3 | **Lệch 8 (còn).** `s02-11` không có câu chuyển. Ghi chú §2.4 có sẵn câu "hai phần của chi phí còn lớn": định vị mỗi khối, và số lượt tăng theo $D$. |
| 10. Bài tập | `s02-12` | Đúng chỗ; thiếu gợi ý. |
| Thủ tục phụ, vòng rút gọn | TRỘN-NHIỀU-ĐƯỜNG | Có ý tưởng (`s02-01`, hàng 3), mã giả, chạy tay và độ phức tạp I/O. Độ phức tạp CPU (mỗi bản ghi một LẤY-ĐỈNH, một ĐẨY-VÀO) không có, nên thêm một cụm ở `s02-10`. |

---

## 4. Vấn đề và đề xuất theo trang

### Ưu tiên 1: sửa chỗ sai hay mâu thuẫn, và chỗ sinh viên không kể lại được

**`s02-06`: tách đúng hai lý do của mệnh đề.** Thay hai dòng dưới listing bằng (khoảng 31 từ, dưới trần):

- "**Mệnh đề.** $q$ đoạn, $q+1$ khối bộ nhớ:"
  - "ra theo $A$: đỉnh heap nhỏ nhất trong các đầu đoạn, mỗi đoạn đã sắp;"
  - "mỗi khối đọc một lần: chỉ đọc khi khối trước cùng đoạn đã hết."

Mục "Mật độ trang listing" ghi "chữ ngoài `<pre>` khoảng 22", trong khi "Số đếm" ghi khoảng 38. Đếm lại mặt trang hiện tại ra 38, nên sửa con số 22.

**`s02-04` và `s02-06`: một chỗ ghi duy nhất, và nhánh lượt cuối.**

- Ở MỘT-LƯỢT-TRỘN, đổi hai dòng `đoạn mới ← TRỘN-NHIỀU-ĐƯỜNG(nhóm)` / `ghi đoạn mới ra đĩa; thêm vào L′` thành `đoạn mới ← TRỘN-NHIỀU-ĐƯỜNG(nhóm, ghi ra đĩa)` / `thêm đoạn mới vào L′`.
- Ở SẮP-XẾP-NGOÀI, viết `TRỘN-NHIỀU-ĐƯỜNG(L, chuyển thẳng ra)`.
- Ở dòng khối ra của TRỘN-NHIỀU-ĐƯỜNG, viết `khối ra đầy: ghi ra đĩa hay chuyển thẳng ra`.

Cách này khớp tham số `ghi_ra` của gói và điểm cài đặt thứ hai ở `s02-08`.

- Thêm "(nhóm cuối có thể ít hơn)" vào dòng `với mỗi nhóm K đoạn liền nhau` và "(hay phần còn lại)" vào `đọc M khối kế tiếp`.
- Đầu vào: "$r$ trên $b_r$ khối, thuộc tính $A$, $M\ge3$".

**`s02-10`: gỡ mâu thuẫn ở dòng Mô hình mà không vượt trần.**

- Rút dòng Mô hình thành "**Mô hình:** $b_b=1$; bỏ lần ghi cuối."
- Đưa lý do vào cột "Phần": "(1) *tạo đoạn*, đọc ghi liền", "(2) *lượt trộn j*, xen kẽ", "(3) *lượt cuối*, xen kẽ".

Số đếm gần như không đổi, và sinh viên đọc được ngay trên hàng: đọc ghi liền thì mỗi đoạn một lần định vị, xen kẽ thì mỗi khối một lần. Thêm hình H5 nếu tách được trang (mục 5).

**`s02-08`: sửa dòng `Dia`.** "`Dia` tính định vị khi đọc rời khối trước" trái với mô hình ở ghi chú §1.1 ("kể cả khi lần trước vừa đọc khối đứng ngay trước trong cùng tệp") và §2.3 ("luôn tính một lần định vị"). Đếm theo nghĩa đen của dòng này, lượt cuối của mười hai bản ghi tốn ít hơn 12 lần định vị (a14 rồi d7 là hai khối liền của đoạn 2), không ra 44. Đề xuất thay bằng "`Dia`: mỗi lần đọc hay ghi một khối rời là một lần định vị, kể cả khối liền sau". Cần đối chiếu `dem_khoi.py` trước khi chốt. Thêm hai điểm còn thiếu, mỗi điểm vài từ: "$b_r\le M$: sắp một lần" và "$K\ge2$, nên $M\ge3$". Điểm khóa trùng nên nói rõ vai trò của chỉ số đoạn: "chỉ số đoạn: biết đoạn nào cần nạp tiếp".

**`s02-11`: đóng câu hỏi trung tâm bằng một hàng mốc.**

- Thêm hàng mốc vào bảng: "qua chỉ mục | — | — | — | 10 000 | 10 000 | 41 000". Số trong ô không tính, nên chỉ thêm 3 từ. Sinh viên tự thấy định vị giảm từ 10 000 xuống 6 268 ($M=3$) và 432 ($M=25$), tức hiểu vì sao chỉ 1,6 lần khi $M=3$.
- Công thức hiển thị (không tính số đếm): $\text{ms}=\tA{0{,}1\cdot\text{truyền}}+\tB{4\cdot\text{định vị}}$.
- Sửa nhận xét: "một lượt khi $D\le M-1$, tức $M\ge21$; tốt nhất = xấu nhất".
- Câu chuyển sang mạch 3: "**Còn tốn:** định vị chiếm 97% ($M=3$); $M$ nhỏ thì 8 lượt."

**`s02-07`: cho thấy đoạn nguồn và bước nạp khối đầu, gần như miễn phí.**

- Ghi đoạn nguồn bằng chỉ số trong ô: "a19 (1)", "b14 (2)", "d31 (1)". Cụm "(1)" không có chữ cái, nên không tính vào số đếm.
- Thêm hàng đầu "— | — | a19 (1), b14 (2)", gắn nhãn fragment *nạp khối đầu*.
- Thêm dòng chân bảng "6 khối, mỗi khối đọc một lần". Số đếm khoảng 37.

### Ưu tiên 2: ba trang mở mạch, bất biến, bài tập

**`s02-01`.**

- Đổi ô hàng 1 thành "400 khối: liền 44 ms, rải rác 1 640 ms".
- Đánh số bốn hàng (1)–(4) trong cột tính chất. Thay cột "Hệ quả" bằng cột "Dùng ở" mang nhãn bước: *tạo đoạn* (1, 2); khối đệm của trộn (3); vòng *lượt trộn j* (4). Con số của "Hệ quả" có thể nằm ngay trong ô tính chất.
- Hàng 3 viết "trộn chỉ cần đầu mỗi dãy đã sắp".

**`s02-02`.** Đổi thành trang có hình H1 (mục 5), bỏ cột ví dụ của bảng định nghĩa để dưới trần 30. Sửa định nghĩa lượt trộn: "nhóm $K$ đoạn liền nhau, nhóm cuối có thể ít hơn". Nhờ đó mục "Dữ kiện kế thừa" của `s02-05` ("mười hai bản ghi từ `s02-02`") mới đúng, và phi ví dụ của mục "Việc" mới có trên trang.

**`s02-03`.** Viết lại câu so sánh: "Như sắp xếp trộn trong bộ nhớ, nhưng đoạn đầu dài $M$ khối, trộn $M-1$ đường, đoạn nằm trên đĩa." (khoảng +5 từ). Thay dòng thay số 400 khối bằng hình H2 (chuỗi số đoạn 134 → … → 1). Hình này giữ ví dụ 400 khối ở trang tính chất nhưng biến nó thành trực giác cho $\log$ và dấu làm tròn lên. Việc của sinh viên đổi thành "đếm mũi tên". Màu `\tC` cho $p$ cũng có lý do khi hình ghi "p = 8". Hiện trang chỉ có hình bộ nhớ, không có biểu diễn thứ hai của $p$, nên tô màu trái quy ước mục 2 của tệp chung.

**`s02-05`.** Lời giải ghi "2 lượt, 3 lần trộn". Dưới mỗi cột hình ghi "D = 4", "D = 2", "D = 1". Bộ đếm tô `term-a`/`term-b` cho khớp `s02-10`, vì trang đã có biểu diễn thứ hai là bảng chi phí. Nếu quy ước không cho tô màu trong lớp chạy tay, giữ nhãn "truyền · định vị" là đủ.

**`s02-09`: bản dưới trần 40 có đủ ba vế và vế dừng.**

- "**Bất biến:** đoạn của $L$ đã sắp, rời nhau, phủ $r$."
- khởi tạo | "*tạo đoạn*: nhóm rời nhau, sắp từng nhóm";
- duy trì | "*lượt trộn j*: trộn giữ đủ bản ghi, ra đã sắp";
- kết thúc | "$K\ge2$ nên số đoạn giảm; *lượt cuối* ra một dãy".

Việc của sinh viên giữ nguyên: kiểm trên ba cột hình `s02-05` (4, 2, 1 đoạn; đủ 12 bản ghi).

**`s02-10`, bộ nhớ.** Nếu còn chỗ sau khi rút dòng Mô hình, thêm "**Bộ nhớ:** $M$ khối, $K$ vào, 1 ra (hình `s02-03`); chỉ đếm I/O."

**`s02-12`.** Thêm "**Gợi ý:** $K=M-1=2$; viết bốn đoạn trước."

### Bất nhất nội bộ còn lại

- TRỘN-NHIỀU-ĐƯỜNG: bảng listing mục 4 của tệp chung ghi 12 dòng và khoảng 24 từ; tệp mạch ghi 11 dòng và khoảng 22 từ; mặt trang thực đếm khoảng 38 từ.
- `s02-08`: "Mục đích" ghi ba chỗ, "Đối tượng trung tâm" ghi bốn điểm.
- `s02-05` ghi kế thừa mười hai bản ghi từ `s02-02`, nhưng `s02-02` chỉ có [a19, d31, g24].
- `s02-03` giao việc "tính $D$, $p$" nhưng đáp án in sẵn, mà trang không có fragment.
- `s02-07`: mục "Sản phẩm" đòi "vì sao khối của đoạn 2 chỉ được đọc khi b14 ra", nhưng bảng không ghi đoạn nguồn.
- Bảng mạch trong tệp chung ghi đầu vào mạch 2 là "VD 13.2 (41 000 ms)", nhưng số này không lên mặt trang nào của mạch.

---

## 5. Hình đề xuất (mô tả bằng lời)

**H1, `s02-02`: "Đoạn, trộn, phi ví dụ".**
- Hàng trên: mười hai ô g24, a19, d31, c33, b14, e16, r16, d21, m3, p2, d7, a14; ngoặc gom từng ba ô, nhãn "khối liền nhau".
- Hàng giữa: [a19, d31, g24] viền đậm, nhãn "đoạn". Hai đoạn [a19, d31, g24], [b14, c33, e16], mũi tên "trộn 2 đường" tới [a19, b14, c33, d31, e16, g24].
- Hàng dưới: phi ví dụ. [g24, a19, d31] và [c33, b14, e16], mũi tên "cùng cách trộn" tới c33, b14, e16, g24, a19, d31; cặp c33, b14 khoanh đậm, nhãn "sai thứ tự".

**H2, `s02-03`: "Số đoạn qua từng lượt",** đặt cạnh hình bộ nhớ.
- Cột trái, mười hai bản ghi: 4 → 2 → 1, hai mũi tên "÷2".
- Cột phải, bảng 400 khối, $M=3$: 134 → 67 → 34 → 17 → 9 → 5 → 3 → 2 → 1, tám mũi tên, nhãn "p = 8" tô `term-c`.
- Mũi tên 67 → 34 và 17 → 9 có dấu "nhóm cuối 1 đoạn" để giải thích dấu làm tròn lên.

**H4, `s02-07` (nếu chọn hình thay bảng): "Trộn nhóm đầu", 7 lớp.**
- Hai dải ngang "đoạn 1" a19 | d31 | g24 và "đoạn 2" b14 | c33 | e16.
- Hộp "bộ nhớ 3 khối" chia "vào 1", "vào 2", "ra". Bên cạnh là heap hai ô, và dải "đoạn mới" dài dần.
- Lớp 0, *nạp khối đầu*: a19, b14 vào bộ nhớ, nhãn "đọc".
- Mỗi lớp sau: bản ghi lấy ra viền đậm, đi qua ô "ra" sang đoạn mới; khối vừa đọc viền đậm, nhãn "đọc"; bộ đếm "đọc: k/6".
- Lớp 5 và 6: nhãn "đoạn 2 hết", "đoạn 1 hết".

**H5, `s02-10`: "Đầu đọc nhảy bao nhiêu lần".**
- Trái, *tạo đoạn*: dải 12 khối; mỗi nhóm ba khối một mũi tên cong "đọc liền" và một mũi tên "ghi liền"; nhãn "2 mỗi đoạn · 8".
- Phải, *lượt trộn*: ba dải "đoạn 1", "đoạn 2", "đoạn ra", với đường zigzag của đầu đọc; nhãn "1 mỗi khối · 24".
- Tổng "44" tô `term-b`.

**H6, `s02-11`: "Thời gian theo $M$",** đồ thị bậc thang, trục dọc logarit.
- Điểm $M=3$, 5, 9, 20, 21, 25 với $p=8$, 4, 2, 2, 1, 1 và 25 752, 12 200, 5 360, 5 160, 1 880, 1 848 ms (tôi đã tính lại theo ĐL 13.10).
- Vạch ngang "qua chỉ mục 41 000" và "một lượt quét 44".
- Bậc giữa $M=20$ và $M=21$ có nhãn "p: 2 → 1".
- Mỗi cột chia phần định vị (`term-b`) và truyền (`term-a`).

H6 chỉ nên làm nếu tách được bảng sang một trang có hình. Hàng mốc 41 000 trong bảng (mục 4) đã gánh phần chính.

---

## 6. Chấm điểm

Mục Kể lại như sinh viên chưa làm được đầy đủ. Thiếu mốc 41 000 ms, thiếu lý do định vị của *tạo đoạn*, lý do thứ tự ra gắn sai chỗ, không có nhóm cuối thiếu, và không có công thức ms. Vì vậy hai tiêu chí đầu và tiêu chí Liên kết ví dụ–toán chưa thể từ 9 trở lên. Điểm tăng chủ yếu nhờ thứ tự trang, bộ đếm cộng dồn và cột "Số lần".

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |

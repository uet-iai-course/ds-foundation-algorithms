# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà lại storyboard Bài 13, mạch 1 "Mở đầu" (`lec13-s01-01` … `lec13-s01-11`), bản sau chỉnh sửa

Báo cáo viết mã trang dạng rút gọn `s01-kk`, tức `lec13-s01-kk`. Mục 1 chỉ dùng mục **Mặt trang**, trường **Hình** của từng trang và các dòng của mạch 1 trong bảng hình §5 của `storyboard-chung.md`. Các mục sau đối chiếu thêm với `nhan-xet-truoc.md`, `storyboard-chung.md` và `ghi-chu.md` §1.

**Tóm tắt.** Lần này bản sửa đã làm phần lớn các việc về hình và công thức:
- thêm H2 ở `s01-06`;
- sửa trục của hình `s01-08` thành trục tuyến tính;
- thêm nhãn "cao 4", "lá: ở bộ đệm" ở `s01-07`;
- sửa $\theta$ ở `s01-09`;
- đưa công thức vòng lặp lồng trở lại `s01-10`, có nhãn, kèm dòng giả thiết bộ nhớ.

Ba nhóm việc vẫn chưa làm:
- **Phần "vì sao cần" ở `s01-05`:** chưa có câu SQL, chưa nối với Bài 12, chưa có H1.
- **Phần đóng mạch ở `s01-11`:** chưa có câu kết luận, chưa có cầu sang mạch 2, chưa có bài tập 13.1, chưa nói bộ tối ưu chọn thuật toán.
- **Nửa định vị trong chi phí vòng lặp lồng ở `s01-10`.**

Bản này có hai chỗ **lùi** và hai **lỗi mới**:
- **Lùi:** hàng "tốt nhất, 58 ms" bị chuyển từ mặt trang `s01-10` xuống ghi chú diễn giả. Bảng mạch vẫn ghi đầu ra của mạch là "so với 58 ms".
- **Lùi:** tiêu đề `s01-06` và `s01-10` có tiếng Anh, trái quy ước §3 của `storyboard-chung.md`.
- **Lỗi mới:** H2 ở `s01-06` chia mười hai bản ghi thành 4 khối. Trong khi đó quy ước chung là mỗi khối một bản ghi, và trang chạy tay `s02-05` đếm theo 12 khối.
- **Lỗi mới:** luận đề `s01-01` nay hứa quá điều mà bài chứng minh được.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

"Bảng đăng ký học có 400 khối, bảng sinh viên có 100 khối, còn bộ nhớ chỉ có 3 hoặc 25 khối (`s01-05`). Câu hỏi là sắp một bảng, hay ghép hai bảng theo `ID`, thì phải đọc ghi đĩa bao nhiêu lần. Mạch phát biểu bài toán sắp xếp kèm ví dụ mười hai bản ghi (`s01-06`). Sau đó mạch thử cách đọc qua chỉ mục và thấy nó mất 41 000 ms, trong khi một lượt quét chỉ mất 44 ms (`s01-07`, `s01-08`). Tiếp theo là bài toán kết nối (`s01-09`) với cách thô vòng lặp lồng, mất 220 410 hoặc 141 640 ms (`s01-10`). Cuối cùng là bảng các hệ thống thật (`s01-11`)."

Những chỗ không kể được:
- **Vì sao phải sắp hay ghép *cả* bảng, và vì sao B+-Tree của Bài 12 không đủ:** không rút ra được từ trang chiếu (`s01-05`). Trang không có truy vấn nào. Mãi đến `s01-11` mới thấy "`ORDER BY` vượt bộ nhớ".
- **Mạch kết lại bằng bài học gì, và mạch 2 sẽ làm gì:** không rút ra được từ trang chiếu (`s01-11`). Sinh viên chỉ đoán được qua luận đề `s01-01` và dòng "Trực quan." ở `s01-08`.

### 1.2. Các phương pháp xuất hiện

**(a) Sắp bảng đăng ký học bằng cách đọc qua chỉ mục** (`s01-07`, `s01-08`)
- *Ý tưởng:* lá của B+-Tree đã xếp `ID` tăng dần. Đi dọc các lá và theo từng mũi tên là lấy được bản ghi đúng thứ tự.
- *Từng bước (theo hình):* các lá nằm sẵn trong bộ đệm. Đi từ lá trái sang lá phải. Mỗi mã `ID` trỏ tới một khối nằm rải rác trong 400 khối, nên mỗi lần phải nhảy tới khối đó, đọc xong mới sang mã kế.
- *Vì sao giải được:* kết quả ra đúng thứ tự `ID`.
- *Khác "quét, chưa sắp" ở đâu:* quét đọc 400 khối liền nhau, tốn 1 lần định vị nhưng không cho thứ tự. Qua chỉ mục thì mỗi bản ghi tốn một lần định vị, cộng lại 10 000 lần. Nay sinh viên chọn đáp án có lý do, và ba phương án đều có nghĩa: "4" là một lần đi xuống cây, "400" là mỗi khối một lần, "10 000" là mỗi bản ghi một lần. **Kể được trọn vẹn.**
- *Còn hổng:* sinh viên không biết vì sao lá nằm trong bộ đệm thì không tốn lần định vị. Trang `s01-02` không có dòng nhắc "khối ở bộ đệm: không tốn I/O". Chỗ này sinh viên đoán được, chưa phải lỗ hổng lớn.

**(b) Kết nối vòng lặp lồng** (`s01-10`)
- *Ý tưởng (đọc từ tiêu đề):* mỗi bản ghi của quan hệ ngoài quét cả quan hệ trong.
- *Từng bước:* bộ nhớ có 3 khối: một khối của $r$, một khối của $s$, một khối ra. Đọc lần lượt từng khối của $r$. Với mỗi bản ghi $t_r$ trong khối, quay về khối đầu của $s$ và đọc hết $s$. Cặp nào thỏa $\theta$ thì đưa vào khối ra.
- *Vì sao giải được:* thuật toán xét đủ mọi cặp, nên không sót cặp nào.
- *Chi phí lần truyền:* kể được. Số hạng (1) là 5 000 lần quét, mỗi lần 400 khối. Số hạng (2) là 100 khối của $r$. Đổi vai thì $10\,000\cdot100$ nhỏ hơn $5\,000\cdot400$.
- *Chưa kể được (`s01-10`):*
  - Vì sao có 5 100 và 10 400 lần định vị. Công thức định vị $n_r+b_r$ và lý do "mỗi lần quét $s$ một lần; mỗi khối $r$ một lần, vì đầu đọc vừa rời $s$" đều không có trên trang. Vì vậy nửa sau của câu "đổi vai giảm truyền nhưng tăng định vị" không có lý do.
  - Cách này thua cách tốt nhất bao xa. Hàng 58 ms đã bị chuyển khỏi mặt trang.
  - Vì sao vẫn giữ cách thô này: nó chạy với mọi $\theta$, không cần chỉ mục. Trang không nói ý này.
- *Khác (a) ở đâu:* đây là bài toán khác. Điểm chung "cả hai cách thô đều trả giá theo từng bản ghi" không rút ra được từ trang chiếu (`s01-10`, `s01-11`).

**(c) Các tên ở `s01-11`:** "sắp ngoài", "vòng lặp lồng, trộn, băm", "gửi bảng nhỏ", "sắp theo khóa" chỉ là tên. Mạch mở đầu thì chấp nhận được. Nhưng "gửi bảng nhỏ" (Spark) không nói gửi đi đâu và vì sao, nên sinh viên không hiểu.

### 1.3. Các công thức chính

| Công thức | Kể lại được | Chỗ hổng |
|---|---|---|
| $b\,t_T+S\,t_S$ (`s01-02`, `s01-06`, `s01-08`) | (1) là số khối truyền, mỗi khối 0,1 ms. (2) là số lần đầu đọc nhảy chỗ, mỗi lần 4 ms. Bảng thay số và hình trục tuyến tính cho thấy phần định vị chiếm gần hết 41 000 ms. | Quy ước "không tính lần ghi kết quả": không rút ra được từ trang chiếu (`s01-06`). Ở `s01-10` vì thế sinh viên không biết vì sao khối ra không được đếm. |
| $b_r=\lceil n_r/f_r\rceil$ (`s01-02`) | Ghép với bảng `s01-05` thì kiểm được 100 và 400. | Trang không gọi tên $f_r$. Việc "tính $b_r$ của hai bảng mẫu" vẫn giao ở `s01-02`, trước khi có bảng mẫu. |
| $M<b_r$ (`s01-06`) | Bộ nhớ nhỏ hơn bảng. | $A$ là thuộc tính nào: không rút ra được (`s01-06`, phần "Đầu vào" không nêu $A$). Ý "$M$ gồm cả khối vào và ra" chỉ thấy được ở `s01-10`. |
| $r\bowtie_\theta s$ (`s01-09`) | Đầu ra gồm mọi cặp thỏa $\theta$, ở đây là $r.A=s.A$. $\theta$ nay khớp hình. | $t_r\cdot t_s$ gồm những gì, và "a3" nghĩa là $A=a$, $B=3$: không rút ra được (`s01-09`). Bài toán kết nối không có $M$, không có mô hình chi phí, nên khác hẳn `s01-06`. |
| $n_r\,b_s+b_r$ (`s01-10`) | (1) quét lại $s$ cho mỗi $t_r$; (2) đọc $r$ một lần. Thay số khớp cột "Truyền". | Trang không ghi đây là **lần truyền** và là **xấu nhất**. Sinh viên dễ tưởng đây là toàn bộ chi phí. Công thức định vị $n_r+b_r$ không có (`s01-10`). |
| Hệ số khoảng 932 (hình `s01-08`) | Bằng 41 000 chia 44. | Không. |

**Tóm lại:** so với lần trước, sinh viên đã kể được bài toán sắp xếp có ví dụ, đã biết $\theta$ của ví dụ kết nối, và kể được nửa lần truyền của vòng lặp lồng. Còn ba chỗ chưa kể được:
- *vì sao cần* (`s01-05`);
- nửa định vị của vòng lặp lồng (`s01-10`);
- *bài học của mạch* (`s01-11`).

---

## 2. Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Sửa $\theta$ cho khớp hình | `s01-09` | **Đã làm** ("Ví dụ. Kết nối tự nhiên: $r.A=s.A$") | Tốt, lỗi đã hết. |
| Nhãn "a3: A = a, B = 3", định nghĩa $t_r\cdot t_s$ | `s01-09` | Chưa làm | Sinh viên không biết chữ cái nào là $A$ (mục 4). |
| Đổi việc của sinh viên ("vì sao f7, q6, cL không ghép") | `s01-09` | Chưa làm | Hình đã vẽ sẵn năm đường nối, nên việc "tìm năm bản ghi ghép" không còn gì để làm. |
| Ý tưởng lên tiêu đề dạng câu | `s01-10` | **Đã làm** | Nhưng tiêu đề có "(nested-loop join)", trái §3 của `storyboard-chung.md`. |
| Công thức có nhãn | `s01-10` | **Làm một nửa** | Có phần truyền (1)+(2). Thiếu phần định vị (3)+(4), thiếu chữ "lần truyền" và "xấu nhất". |
| Dòng giả thiết bộ nhớ | `s01-10` | **Đã làm** | Tốt: "khối $r$, khối $s$, khối ra". |
| Cột ms tách truyền + định vị | `s01-10` | Chưa làm | Chính cột này cho sinh viên *thấy* vì sao đổi vai làm định vị tăng. |
| Hàng nối dữ liệu nhỏ (25 lần truyền, 11 lần định vị) | `s01-10` | Chưa làm (tùy chọn) | — |
| Giữ hàng "tốt nhất, 58 ms" | `s01-10` | **Lùi**: chuyển xuống ghi chú diễn giả | Bản trước được khen ở mục "Điểm mạnh". Nay đầu ra của mạch trong bảng mạch ("so với 58 ms") không còn trang nào chở. |
| Phương án "1" thay "4"; "lá: ở bộ đệm" | `s01-07` | **Làm cách khác**: thêm "cao 4" và "lá: ở bộ đệm" vào hình | Chấp nhận. Phương án "4" giờ có nghĩa: một lần đi xuống cây. |
| Đổi tên "quét bảng" | `s01-08` | **Đã làm** trong bảng ("quét, chưa sắp") | Nhãn hình (trường Hình, bảng hình §5) vẫn là "quét". Bảng công thức §4 vẫn ghi "quét bảng". Cần thống nhất. |
| H3: trục tuyến tính | `s01-08` | **Đã làm** | Tốt. Hình giờ nói đúng thông điệp: định vị chiếm gần hết. |
| H2: mười hai bản ghi vào và ra | `s01-06` | **Đã làm, nhưng sai dữ liệu** | "Chia 4 khối" mâu thuẫn với quy ước mỗi khối một bản ghi (mục 4). Chưa có khung $M$ trùm 3 ô, chưa có nhãn "gồm vào, ra", "ra: chuyển thẳng". |
| Bỏ dòng "Mô hình", chuyển hai quy ước | `s01-06` | Chưa làm | Quy ước "dãy liền nhau" bị lặp với `s01-08`. Quy ước "không tính ghi cuối" vẫn thiếu. |
| Câu SQL, nối Bài 12, H1 | `s01-05` | Chưa làm | Đây là lý do chính khiến mục 1.1 chưa trọn. |
| Hàng "Bộ tối ưu", cột "(mạch)", viết đủ "vòng lặp lồng" | `s01-11` | **Làm một phần**: chỉ viết đủ "vòng lặp lồng" | Vai trò của thuật toán trong hệ thống thật vẫn chưa có. |
| Dòng "Kết luận", cầu sang mạch 2 và 4 | `s01-11` | Chưa làm | — |
| Bài tập 13.1 cuối mạch | — | Chưa làm | Điểm 9 mục 0 của `storyboard-chung.md` không đổi. |
| `s01-02`: thêm "bộ đệm", chuyển "tính $b_r$" sang `s01-05` | `s01-02` | Chưa làm | Nay "lá: ở bộ đệm" ở `s01-07` cần đúng dòng nhắc này. |
| Siêu dữ liệu: dữ kiện kế thừa, quyết định cũ | `s01-06`, `s01-03`, `s01-11` | **Làm một phần** | `s01-10` đã sửa thành "`s01-05`". `s01-06` vẫn ghi "$b_r=400$ … từ `s01-02`". `s01-03` vẫn ghi "bỏ 'kích thước, chỉ mục'" trong khi mặt trang còn hai chữ này. `s01-11` vẫn ghi đối tượng trung tâm là bảng `Hệ thống \| Sắp xếp ngoài \| Kết nối`. |

Tính chung: khoảng 8 đề xuất làm trọn hoặc làm theo cách khác chấp nhận được, 4 làm một phần, 1 lùi, và khoảng 9 chưa làm. Phần đã làm là hình và giả thiết. Phần chưa làm tập trung ở hai đầu mạch: `s01-05` (vì sao cần) và `s01-11` (đóng mạch).

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Sắp xếp | Kết nối | Lệch |
|---|---|---|---|
| 1. Bài toán | `s01-06` | `s01-09` | `s01-06`: "Đầu vào" thiếu thuộc tính $A$, thiếu quy ước "không tính lần ghi cuối". `s01-09`: **thiếu bộ nhớ $M$ và mô hình chi phí**, nên phát biểu bài toán kết nối không còn là bài toán "lớn hơn bộ nhớ". Ghi chú Đ 13.3 có đủ hai thứ này. |
| 2. Ví dụ | H2 ở `s01-06`; `s01-07`, `s01-08` | `s01-09` | Bên sắp xếp nay đã có ví dụ vào và ra, nhưng dữ liệu hình sai (4 khối). Bên kết nối thiếu tên cột $r(A,B)$, $s(A,C)$. |
| Cách thô (thuật toán phụ, vòng rút gọn: ý tưởng, mã giả, độ phức tạp) | qua chỉ mục (`s01-07`, `s01-08`): ví dụ chi phí, không cần mã giả | VÒNG-LẶP-LỒNG (`s01-10`) | Có ý tưởng (tiêu đề) và mã giả. **Độ phức tạp còn thiếu một nửa:** có công thức lần truyền, không có công thức lần định vị. Không ghi "xấu nhất". Mốc tốt nhất 58 ms đã bị bỏ. |
| Vị trí của cách thô | trước bước 3 | trước bước 3 | Lệch có chủ ý: tác giả xếp cách thô vào bước 2, và xếp nhất quán cho cả hai bài toán. Chấp nhận, vì cả hai vẫn đứng trước bước 4 (tính chất, ở mạch 2 và 4). |
| 3. Ứng dụng, vai trò trong hệ thống thật | `s01-11` | `s01-11` | (i) **Vai trò** chưa có: bảng nói hệ thống nào *có* thuật toán gì, không nói bộ tối ưu *chọn* thuật toán theo chi phí ước lượng (ghi chú §1.3, gạch đầu dòng đầu). (ii) Hàng PostgreSQL lệch cột: cột "Cần" ghi `ORDER BY`, cột "Thuật toán" lại liệt kê ba thuật toán kết nối. |
| 4–9 | mạch 2–3 | mạch 4–5 | Không lệch. |
| 10. Bài tập cuối mạch | — | — | **Vẫn thiếu.** Bài tập 13.1 nằm ngay cuối §1.3 của ghi chú. Nếu giữ quyết định "chỉ ở bảng Bài tập về nhà" thì phải ghi đây là lệch có chủ ý ở mục 12. |
| Kết mạch, cầu sang mạch sau (NT13) | — | — | **Vẫn thiếu** câu kết §1 của ghi chú ("Hai cách làm thô trả giá cho mỗi bản ghi…"). Liên kết 1 → 2 và 3 → 4 trong bảng mạch dựa vào chính câu này. |
| Hiện dần theo lượt bấm | — | — | Mạch 1 không có trang ▶, đúng quy ước chung. Không coi là lệch. |

---

## 4. Còn cần sửa (xếp theo ưu tiên)

### Ưu tiên 1: lỗi mới và chỗ lùi

**`s01-06`, sửa dữ liệu H2.**
- Đổi "mười hai bản ghi chia 4 khối" thành **12 ô, mỗi ô một khối**. Như vậy khớp mục 2 của `storyboard-chung.md` ("mỗi khối một bản ghi") và khớp bộ đếm "24 · 8" của `s02-05`. Nếu giữ 4 khối, $M=3$ giữ được 9 bản ghi, đoạn đầu dài 9 chứ không phải 3, và trang chạy tay mạch 2 sẽ mâu thuẫn với chính hình mở đầu.
- Hộp "M = 3 khối" đặt giữa hai cột, có mũi tên xuyên qua, dễ gợi ý "đưa cả bảng qua bộ nhớ một lần là sắp xong". Thay bằng khung viền đậm trùm ba ô đầu của cột vào, nhãn "M = 3: giữ 3/12" và "gồm vào, ra" (≤ 5 âm tiết mỗi nhãn).

**`s01-10`, công thức đủ hai nửa, đưa mốc 58 ms trở lại.** Trang đang ở khoảng 39/40, nên cần lấy chỗ trước:
- Bỏ dòng "$r$: quan hệ ngoài (outer relation); $s$: quan hệ trong (inner relation)." (khoảng 12 chữ). Thay bằng chú thích `▷` trong listing, vì chữ trong `<pre>` không tính vào số đếm:
  ```
  VÒNG-LẶP-LỒNG(r, s, θ)
    với mỗi khối của r, mỗi tᵣ trong khối:   ▷ r: quan hệ ngoài (outer)
      quét s từ khối đầu                     ▷ s: quan hệ trong (inner)
      với mỗi tₛ của s:
        nếu θ(tᵣ, tₛ): thêm tᵣ·tₛ vào khối ra
  ```
  Dòng dài nhất khoảng 68 ký tự, vừa một cột ở cỡ 24 px.
- Viết công thức hiển thị đủ hai nửa (không tính vào số đếm):
  $$\underbrace{n_r\,b_s}_{(1)}+\underbrace{b_r}_{(2)}\ \text{lần truyền};\qquad \underbrace{n_r}_{(3)}+\underbrace{b_r}_{(4)}\ \text{lần định vị}$$
  Chú giải: "(1) quét lại $s$ · (2) đọc $r$ · (3) mỗi lần quét · (4) quay về $r$".
- Cột ms ghi hai phần: "200 010 + 20 400", "100 040 + 41 600". Nhìn hai cột "Truyền" và "Định vị" cạnh phép cộng này, sinh viên *thấy* ngay số hạng (1) giảm còn số hạng (3) tăng khi đổi vai.
- Thêm lại hàng "tốt nhất: $s$ vừa bộ nhớ | 500 | 2 | 50 + 8". Ước tính trang khoảng 40. Nếu vượt, chuyển 58 ms vào dòng kết luận ở `s01-11`, đừng bỏ hẳn: bảng mạch ghi đây là đầu ra của mạch.
- Tiêu đề bỏ tiếng Anh: "Vòng lặp lồng: mỗi bản ghi ngoài quét lại cả quan hệ trong" (14 âm tiết). "Nested-loop join" chuyển vào chú thích `▷` ở dòng tiêu đề thủ tục.

**`s01-06`, bỏ tiếng Anh khỏi tiêu đề.** Đổi thành "Bài toán: sắp xếp ngoài bộ nhớ". Đưa "(external sorting)" vào dòng đầu thân trang, hoặc vào nhãn hình.

**`s01-01`, luận đề hứa quá.** Câu "chỉ cần đọc mỗi khối vài lần" không đúng với $M=3$: sắp xếp–trộn cần 8 lượt, tức mỗi khối qua đĩa $2p+1=17$ lần, còn kết nối theo khối quét bảng đăng ký học 100 lần. Đề xuất: "Sắp xếp và ghép hai bảng lớn hơn bộ nhớ nhanh khi đọc mỗi khối ít lần, liền nhau." (19 âm tiết). Câu này cũng chính là câu kết của mạch 1.

### Ưu tiên 2: đủ để sinh viên tự kể lại

**`s01-09`.**
- "Đầu vào" thêm bộ nhớ, cho song song với `s01-06`: "**Đầu vào:** $r$, $s$, $\theta$; bộ nhớ $M$ khối." Chi phí đo như sắp xếp, ý này chuyển vào ghi chú diễn giả.
- Để bù chữ, bỏ chữ "(natural join)". Đổi dòng "Ví dụ." thành "**Ví dụ.** $\theta$: $r.A=s.A$". Tên "kết nối tự nhiên" chuyển xuống ghi chú diễn giả, vì `s04-01` mới dùng đến.
- Hình: thêm tên cột "$r(A,B)$", "$s(A,C)$" ở đầu hai cột. Nhãn bản ghi ghép ở đầu đường viết đủ "(a, 3, A)". Hai thay đổi này cùng định nghĩa $t_r\cdot t_s$ bằng hình. Thêm nhãn "xét 35 cặp". Đây là cầu nối với listing `s01-10`, vì vòng lặp lồng xét đủ $7\times5$ cặp, và với lưới 7 × 5 ở `s04-02`.
- Việc của sinh viên: "giải thích vì sao f7, q6, cL không ghép; viết bản ghi ghép của d13".

**`s01-06`, mặt trang.**
- "**Đầu vào:** $r$ trên $b_r$ khối, thuộc tính $A$; bộ nhớ $M<b_r$ khối."
- "**Đầu ra:** $r$ theo $A$ không giảm."
- "**Mô hình:** $b\,t_T+S\,t_S$." Bỏ nửa sau "dãy khối liền nhau: một lần định vị", vì nó trùng với dòng "Trực quan." của `s01-08`.
- Quy ước "không tính lần ghi cuối" đưa vào nhãn hình H2: "ra: chuyển thẳng".

Ước tính trang còn khoảng 24/30.

**`s01-08`.** Thống nhất tên "quét, chưa sắp" trong bảng, nhãn hình (trường Hình và bảng hình §5) và bảng công thức §4.

**`s01-02`.**
- Thêm dòng "**Nhắc lại:** khối ở bộ đệm không tốn I/O". `s01-07` cần dòng này để "lá: ở bộ đệm" có nghĩa.
- Lấy chỗ bằng cách bỏ "VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO" và rút "TRỘN hai dãy đã sắp" thành "TRỘN". Mạch 2 sẽ nhắc tên thao tác khi dùng.
- Dòng ký hiệu gọi tên $f_r$: "$f_r$ bản ghi mỗi khối".
- Việc "tính $b_r$" chuyển sang `s01-05`.

### Ưu tiên 3: vì sao cần (đầu mạch) và đóng mạch (cuối mạch)

**`s01-05`.**
- Thêm hai truy vấn trong `code`: `SELECT * FROM takes ORDER BY ID` và `takes JOIN student USING (ID)`.
- Thêm câu nối Bài 12: "Bài 12: tìm một bản ghi 20,5 ms; ở đây phải đọc mọi bản ghi."
- Nếu dùng hình H1 thì bỏ bảng chữ để giữ trần 30.

**`s01-11`, rút bảng để có chỗ đóng mạch.** Còn ba hàng, cột cuối ghi mạch học:
- "PostgreSQL" | "`ORDER BY` vượt `work_mem`" | "sắp ngoài (2–3)";
- "PostgreSQL, MySQL" | "kết nối, theo chi phí" | "vòng lặp lồng, trộn, băm (4–5)".

Hàng "theo chi phí" chở vai trò của bộ tối ưu, tức là bước 3. Hàng Spark ("gửi bảng nhỏ": bài không dạy) và hàng MapReduce chuyển xuống ghi chú diễn giả.

Thêm dòng: "**Kết luận:** cách thô trả giá theo từng bản ghi; cần đọc khối liền nhau, ít lần." Ước tính trang khoảng 40, người dựng đo lại.

**Bài tập 13.1.** Trang không còn chỗ. Có hai cách:
- ghi lệch có chủ ý vào mục 12 và điểm 9 mục 0 ("mạch giới thiệu; 13.1 thay số vào công thức `s01-10`");
- hoặc đổi việc của sinh viên ở `s01-10` thành Câu hỏi tự kiểm tra 2: "đổi vai, vì sao truyền giảm mà định vị tăng?". Lời giải đọc thẳng từ (1) và (3) cùng cột ms tách hai phần.

### Ưu tiên 4: siêu dữ liệu

- `s01-06`: dữ kiện kế thừa "$b_r=400$" lấy từ `s01-05`, không phải `s01-02`.
- `s01-03`: xóa câu quyết định cũ "bỏ 'kích thước, chỉ mục'".
- `s01-11`: sửa đối tượng trung tâm cho khớp bảng trên mặt trang.
- Bảng mạch: nếu 58 ms không còn trên mặt trang thì sửa cột "Đầu ra".

---

## 5. Hình đề xuất (chỉ các hình còn thiếu hoặc cần sửa)

**H1. `bang-mau-bo-nho-slide.svg` (`s01-05`, thay bảng chữ).**
- *Thành phần:* ba dải ngang cùng tỉ lệ, mỗi khối một ô mảnh:
  - "đăng ký học: 400", nhãn phụ "10 000 · 25/khối";
  - "sinh viên: 100", nhãn phụ "5 000 · 50/khối";
  - "bộ nhớ: 3", viền đậm, gần như một chấm; cạnh đó khung nét đứt "hoặc 25".
- *Chú thích:* "0,75 %" cạnh dải bộ nhớ.
- *Tác dụng:* sinh viên *thấy* vì sao không thể nạp cả bảng vào bộ nhớ.

**H2 sửa. `sap-xep-vao-ra-slide.svg` (`s01-06`).**
- *Thành phần:*
  - hàng "vào": 12 ô, mỗi ô một khối: g24, a19, d31, c33, b14, e16, r16, d21, m3, p2, d7, a14;
  - khung viền đậm trùm ba ô đầu, nhãn "M = 3: giữ 3/12" và "gồm vào, ra";
  - hàng "ra": a14, a19, b14, c33, d7, d21, d31, e16, g24, m3, p2, r16, mũi tên "A không giảm", nhãn "ra: chuyển thẳng".
- *Tác dụng:* ví dụ vào và ra của bài toán, cùng dữ liệu với `s02-05`. Sinh viên thấy bộ nhớ không chứa nổi đầu vào, nên phải có nhiều bước.

**Sửa `ket-noi-hai-quan-he-slide.svg` (`s01-09`).**
- Thêm tên cột "$r(A,B)$", "$s(A,C)$".
- Nhãn ở đầu năm đường nối viết đủ "(a, 3, A)", "(b, 1, G)", "(d, 8, N)", "(d, 13, N)", "(m, 5, B)".
- Giữ ba bản ghi xám "không ghép".
- Thêm nhãn góc "xét 35 cặp".

**Sửa nhãn `sap-qua-chi-muc-thoi-gian-slide.svg` (`s01-08`).** Thanh dưới ghi "quét, chưa sắp: 44 ms". Tùy chọn thêm nhãn "mốc: mỗi khối 1 lần" để sinh viên hiểu vì sao đem so với một cách không sắp.

**H4 (`s01-10`): vẫn không khuyên thêm.** Trang listing kèm bảng sẽ vượt trần 30 nếu có hình, và `s04-03` đã có hình này. Hãy dồn chỗ cho công thức hai nửa và cột ms tách phần.

---

## 6. Điểm mạnh nên giữ

- `s01-07` cùng `s01-08` là cặp câu hỏi và lời giải trọn vẹn nhất của mạch. Ba phương án nay đều có nghĩa. Bảng điền $b$, $S$ với hai màu khớp hình hai thanh trên trục tuyến tính.
- `s01-06` đã có ví dụ vào và ra bằng hình. Bài toán sắp xếp và bài toán kết nối nay cùng khuôn: bài toán, rồi hình ví dụ.
- `s01-09`: $\theta$ khớp hình.
- `s01-10`: listing 5 dòng, giả thiết bộ nhớ 3 khối, công thức truyền có nhãn khớp cột bảng.
- `s01-05` vẫn là nguồn duy nhất của mọi số (100, 400, 5 000, 10 000, 3, 25).

---

Lý do chấm điểm:
- **Ý đồ của mạch** chưa đạt 9: mục 1.1 còn hai chỗ "không rút ra được" (`s01-05`, `s01-11`).
- **Hiểu trực quan thuật toán** tăng nhờ tiêu đề nêu ý tưởng, giả thiết và công thức truyền, nhưng nửa định vị chưa kể được.
- **Trực quan hóa** tăng nhờ H2 và trục tuyến tính, nhưng bị trừ vì H2 sai dữ liệu và `s01-05` chưa có hình.
- **Liên kết ví dụ–toán** chưa đạt 9: ý 3 còn hổng ở $n_r+b_r$, $t_r\cdot t_s$ và quy ước ghi cuối.
- **Mạch dẫn dắt** giữ nguyên vì chưa có câu kết, chưa có cầu sang mạch 2 và chưa có bài tập cuối mạch.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |

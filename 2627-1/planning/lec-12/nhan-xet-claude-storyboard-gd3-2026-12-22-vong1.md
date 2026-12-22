# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `008bc55` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 12, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Rà storyboard Bài 12, phần kế hoạch chung (`storyboard-chung.md`)

## 0. Phạm vi và giới hạn của bản rà

- Tệp được rà dừng ở tiêu đề mục 6 "Từng trang" và không có nội dung trang nào. Các mục 10, 12, 13, 14 mà tệp nhắc tới cũng không có. Vì vậy **không có trang nào có mục "Mặt trang"**. Thứ duy nhất chắc chắn lên mặt trang là:
  - hình dự kiến (mục 5);
  - chú giải, dòng thay số và dòng "Trực quan." của công thức trung tâm (mục 4);
  - tên các listing (mục 4).
- Mục **Kể lại như sinh viên** chỉ dùng ba nguồn đó. Bảng mạch và phần liên kết là lời của người lập kế hoạch, sinh viên không đọc thấy, nên không được dùng.
- Danh sách trang dưới đây tôi dựng lại từ các mã trang rải rác trong tệp. Dấu "?" là chỗ tệp không nói trang đó chứa gì.

| Mạch | Trang suy ra được |
|---|---|
| 1 (11) | `s01-01` bìa · `s01-02` khối, $t_T$, $t_S$ · `s01-03`…`s01-05` ? (tiên quyết, mục tiêu, nội dung) · `s01-04b` Tình huống 12.1 · `s01-06` bài toán 1, công thức chi phí · `s01-07` VD 12.4, câu hỏi mạch 1 · `s01-08` hai thanh 4,4 và 12,3 ms · `s01-09` bài toán 2, định danh · `s01-10` bảng ứng dụng |
| 2 (19) | `s02-01` định vị đắt · `s02-02` QUÉT, TÌM-NHỊ-PHÂN-KHỐI · `s02-03` ▶ · `s02-04` chỉ mục nhiều mức · `s02-05` khối tràn · `s02-06` cây $n=4$ · `s02-07` định nghĩa · `s02-08` TÌM… · `s02-09` ▶ · `s02-10`, `s02-11` CHÈN… · `s02-12` ▶ Lamport · `s02-13` cài đặt · `s02-14` MĐ 12.17, 12.22 · `s02-15` chi phí điểm · `s02-16` chi phí khoảng · `s02-17` cận chiều cao · `s02-18` BT 12.2 |
| 3 (12) | `s03-01` băm tĩnh · `s03-02` ▶ · `s03-03` ba lần chèn đầu · `s03-04` TRA-BẢNG, độ sâu · `s03-05` CHÈN-MỞ-RỘNG… · `s03-06`, `s03-07` ▶ · `s03-08` cài đặt · `s03-09` (I2) · `s03-10` chứng minh, chi phí · `s03-11` BT 12.3 |
| 4 (7) | `s04-01` ? (năm tính chất) · `s04-02` TRỘN · `s04-03` ▶ · `s04-04` cài đặt · `s04-05` bất biến, chi phí · `s04-06` BT 12.16 |
| 5 (8) | `s05-01` bitmap · `s05-02` VÀ, HOẶC, KHÔNG · `s05-03` ▶ · `s05-04` chỉ mục đảo · `s05-05` TRỘN-LẦN-LƯỢT · `s05-06` ▶ · `s05-07` BT 12.4 |
| 6 (7) | `s06-01` năm thanh thông lượng · `s06-02` ? · `s06-03` BT 12.8 · `s06-04` câu hỏi mạch 6 · `s06-05`, `s06-06` ? |

**Mạch 3 đã kín 12 trang mà chưa có chỗ cho hai nội dung bảng mạch hứa:** "52 ms cho truy vấn khoảng" (§3.4) và lý do cần băm mở rộng (§3.1 cuối, §3.2 đầu). Mục 4 nói rõ hơn ở dưới.

---

## 1. Kể lại như sinh viên

### 1.1 Ý đồ của bài

Từ hình `s01-04b`, `s01-07`, `s01-08`, `s02-01`, một sinh viên sẽ kể:

> "Cần tìm một bản ghi trong bảng `takes` trên đĩa. Quét cả bảng mất 44 ms, còn có một cách chỉ mất 8,2 ms. Trên đĩa, đọc ít khối chưa chắc đã nhanh: tìm nhị phân đọc 3 khối mà vẫn chậm gần gấp ba lần quét 4 khối, vì mỗi lần nhảy phải định vị, và một lần định vị tốn bằng 40 lần truyền. Bài đi từ quét và tìm nhị phân, qua chỉ mục nhiều mức, tới B+-Tree rồi băm."

Những phần sau đây **không rút ra được từ trang chiếu**:

- **Câu hỏi trung tâm.** Câu "cấu trúc nào cho phép tìm các bản ghi thỏa một điều kiện trong bảng 400 khối mà chỉ đọc vài khối" (ghi chú, đoạn mở đầu) không được giao cho trang nào. Bảng mạch chỉ ghi "đặt câu hỏi" ở mạch 1, `s01-07` là câu hỏi về quét và tìm nhị phân, không phải câu hỏi của cả bài.
- **Bài toán thứ hai** (`s01-09`). Trang này không có hình. Từ các hình `s04-05`, `s05-03`, `s05-06`, sinh viên thấy "giao, hợp các danh sách số, các hàng bit", nhưng không biết vì sao cần giao: mỗi chỉ mục trả một tập con trỏ, và phần giao cho biết chỉ cần đọc khối nào (VD 12.5: chỉ khối 3).
- **Cái đích 8,2 ms trên `s01-04b`.** Sinh viên chưa biết bộ đệm là gì: bảng thuật ngữ đặt "bộ đệm" lần đầu ở `s02-15`. Họ cũng không biết 100 truy vấn mỗi giây cho một ngân sách 1 000 ms.
- **Lộ trình của bài.** Không trang nào có bản đồ "bốn loại điều kiện → mạch nào" (hình `chapter-structure.svg` của ghi chú không có trong kế hoạch hình).

### 1.2 Từng phương pháp

**QUÉT** (`s01-07`, hình đường quét)
- Ý tưởng: đọc liền mọi khối từ đầu.
- Các bước: định vị một lần, rồi đọc khối 1, 2, 3, 4 và kiểm từng bản ghi.
- Đủ để kể lại. Vì sao QUÉT dừng sớm khi khóa chính đã khớp thì không rút ra được từ trang chiếu (`s02-02` chỉ có tên listing).

**TÌM-NHỊ-PHÂN-KHỐI** (`s02-03` ▶)
- Ý tưởng: đọc khối giữa, so $v$ với khóa nhỏ nhất và lớn nhất của khối, rồi bỏ một nửa.
- Các bước: hình có ngoặc $[lo,hi]$, khối giữa 2, 3, 4 viền đậm, `Kmin`/`Kmax`, "lo ← 3", "lo ← 4", "thấy 76766". Đủ để kể từng bước.
- Vì sao nó chậm: `s02-01` "một lần định vị = 40 lần truyền". Đủ.
- Khác quét ở chỗ đọc ít khối hơn nhưng mỗi khối một lần định vị: kể được nếu ghép `s01-08` với `s02-01`.

**Chỉ mục thưa, chỉ mục nhiều mức** (`s02-04`, `s02-05`)
- Kể được: ba mức 1, 100, 10 000 khối; tìm 58583 qua chỉ mục thưa 4 mục; chèn 32222 tạo khối tràn, tìm tốn thêm 1 khối.
- Không rút ra được từ trang chiếu (`s02-04`):
  - quy tắc chọn mục "khóa lớn nhất không vượt $v$";
  - lý do một khối chọn được 1 trong 100 nhánh thay cho 1 trong 2 nhánh.
- Câu chuyển ý "chỉ mục tĩnh nên hỏng dần khi chèn; cần chỉ mục tự cân bằng" không có trang mang (`s02-05` chuyển sang `s02-06`).

**B+-Tree: TÌM, TÌM-KHOẢNG** (`s02-06`, `s02-09` ▶)
- Ý tưởng: ở mỗi nút đi xuống cây con duy nhất có khoảng khóa chứa $v$.
- Các bước:
  - TÌM: từ gốc, so $v$ với các khóa của nút và theo nhánh đúng, xuống tới lá rồi tìm trong lá. Đường Katz ①②③ đủ để kể.
  - TÌM-KHOẢNG: xuống tới lá của $lb$ rồi đi sang phải dọc chuỗi lá, dừng ở khóa đầu tiên lớn hơn $ub$. Đường El Said a–d, bốn tên tô nền, "Mozart dừng" đủ để kể.
- Vì sao nhanh hơn tìm nhị phân: chỉ kể được một nửa, từ "mỗi mức một khối" (`s02-15`) và "nút trong chia ít nhất $\lceil n/2\rceil$ nhánh" (`s02-17`). Nhưng ý "một nút là một khối chứa khoảng 100 khóa, nên cây chỉ có vài mức" thì không rút ra được từ trang chiếu (`s02-06`, `s02-07`).
- Ý tưởng của B+-Tree nói thành một câu ("nút đầy từ một nửa tới đầy hẳn; nút quá đầy thì chia đôi; cây chỉ cao thêm khi gốc chia") không rút ra được từ trang chiếu: không trang nào được giao bước "ý tưởng".

**B+-Tree: CHÈN** (`s02-12` ▶)
- Kể được: lá tạm 4 khóa, tách thành hai lá, "chép Kim"; cha tạm 5 con, tách thành hai nút trong, "chuyển Gold"; gốc nhận Gold, 3 con, dừng.
- Không rút ra được từ trang chiếu:
  - vì sao lá thì *chép* còn nút trong thì *chuyển* (`s02-11`, `s02-12`);
  - vì sao cây luôn cân bằng (`s02-14`: bảng "Thủ tục | Chia | Giữ" chưa có nội dung);
  - cây ở lớp 0 lấy từ đâu: "cây sau Adams" có nút [Califieri | Einstein | Gold] nhưng lần chèn Adams không có trên trang nào (`s02-12`).

**Băm tĩnh** (`s03-02` ▶)
- Ý tưởng: tính số thùng từ khóa rồi đọc đúng thùng đó.
- Các bước: tám thùng; mười hai mã vào thùng của mình; thùng 5 đầy nên có thùng tràn; tìm 22222 tốn 1 khối, tìm 98345 tốn 2 khối. Đủ để kể.
- Không rút ra được từ trang chiếu:
  - hàm băm tính thế nào (tổng chữ số mod 8);
  - số thùng chọn ra sao ($d$, 480 thùng);
  - vì sao một thùng trung bình không đầy ($f_r/(1+d)$) (`s03-01`, `s03-02`).

**Băm mở rộng** (`s03-03`…`s03-07`)
- Ý tưởng: chọn thùng bằng $g$ bit đầu; thùng tràn thì dùng thêm một bit để chia nó.
- Các bước (kể được nhờ nhãn thủ tục trên từng lớp): tra $g$ bit đầu; thùng đầy và độ sâu cục bộ bằng độ sâu toàn cục thì nhân đôi bảng; tách thùng theo bit kế tiếp; thử lại. Katz tách mà không nhân đôi; Brandt nằm ở thùng tràn.
- Không rút ra được từ trang chiếu:
  - **vì sao cần băm mở rộng**: băm lại cả tệp tốn $2\cdot400$ lần truyền; `takes` tăng mười lần thì chuỗi tràn dài 9 khối (§3.1 cuối, §3.2 đầu). Không trang nào mang ý này (`s03-03`);
  - vì sao Brandt vào thùng tràn mà không tách tiếp (luật dừng: cùng giá trị băm 32 bit);
  - Califieri, Singh, Crick đã đi đâu giữa Katz và Brandt (`s03-07`, lớp 4).
- Giới hạn của băm với truy vấn khoảng (52 ms > 44 ms) không rút ra được từ trang chiếu: không có trang nào.

**TRỘN** (`s04-05`; `s04-03` ▶ không có hình)
- Ý tưởng: hai con trỏ đi song song trên hai danh sách đã xếp.
- Các bước: so hai phần tử đang chỉ; bằng nhau thì xuất (với giao) và tiến cả hai; khác nhau thì tiến con trỏ ở phía nhỏ hơn. Hình `s04-05` chỉ có một khung, ở lần so thứ tư.
- Cách con trỏ đi qua 6 hàng của vết phải đọc từ bảng. Không có hình chạy, nên thao tác "tiến phía nhỏ hơn" khó nhìn thấy.
- Vì sao giao giúp đọc ít khối hơn: không rút ra được từ trang chiếu (`s04-01`, `s01-09`).

**Chỉ mục bitmap: VÀ, HOẶC, KHÔNG** (`s05-03` ▶)
- Ý tưởng: mỗi giá trị của thuộc tính là một hàng bit, điều kiện thành phép bit theo cột.
- Các bước: OR hai hàng khoa; AND với hàng lương, ba ô; xóa bản ghi 4 làm bit 4 về 0; bù rồi AND với $E$, 8 ô. Đủ để kể.
- Vì sao nhanh: `s05-02` "mỗi phép trên từ máy xử lý $w$ vị trí", 313 phép. Đủ.
- Khác TRỘN: kể được (thay danh sách bằng hàng bit).

**Chỉ mục đảo** (`s05-04`)
- Hình `posting-merge-slide.svg` bị bỏ và không có hình thay. Ý tưởng, ví dụ data/clean/base, và **vì sao quay lại danh sách sau khi đã có bitmap** (từ hiếm: danh sách 64 000 bit so với bitmap $10^6$ bit) đều không rút ra được từ trang chiếu.

**TRỘN-LẦN-LƯỢT** (`s05-06` ▶)
- Kể được: trộn từng danh sách vào một danh sách đếm, mỗi lớp một hàng, cuối cùng tô các ô có số lần ≥ 2.
- Vì sao tốn: "mỗi định danh của $L(x_1)$ bị so $q-1$ lần". Kể được.
- Cách sửa điểm yếu này không có trong phần giảng (K-TRONG-Q nằm ở `s07-09`). Sinh viên kết thúc mạch 5 với một thuật toán đã biết là kém mà không biết hướng sửa.

### 1.3 Từng công thức

| Công thức (trang) | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $b\,t_T+S\,t_S$ (`s01-06`) | (1) số khối truyền nhân thời gian truyền; (2) số lần định vị nhân thời gian định vị; 44 và 1 640 ms; "định vị = 40 truyền" | Ở `s01-06` không có dòng thay số: dòng thay số nằm ở `s02-01`, sang mạch khác. Ghi chú viết "41 lần" (đọc ngẫu nhiên $t_S+t_T$), trang viết "40 lần" ($t_S/t_T$); sinh viên đọc cả hai sẽ thấy lệch |
| $\lfloor\log_2b_r\rfloor+1$ (`s02-03`) | 3 lần đọc, 12,3 ms; `takes` 9 lần, 36,9 ms | Không có dòng "Trực quan.": vì sao mỗi lần đọc bỏ được một nửa, "+1" là gì (lần đọc cuối khi đoạn còn 1 khối) |
| $(h_i+1)(t_S+t_T)$ (`s02-15`) | Mỗi mức một khối, thêm khối bản ghi; 16,4 / 20,5 / 8,2 ms | **$h_i=4$ của `takes` chỉ được suy ra ở `s02-17`, sau `s02-15`** |
| $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ (`s02-16`) | (1) đường xuống lá đầu, (2) lá giữa đầy từ một nửa và toàn khóa khớp, (3) lá cuối; $5\le6$ | Đủ |
| $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$ (`s02-17`) | Gốc 2 con, rồi mỗi mức nhân ít nhất $\lceil n/2\rceil$; hình ba cây ít khóa nhất | Chú giải dừng ở "…": bước "mỗi lá ít nhất $\lceil(n-1)/2\rceil$ khóa nên $N>\lceil n/2\rceil^{h_i-1}$". Thay số `takes` ($n=20$: $\le4$) không có, dù đó là số dùng ở `s02-15` |
| $2^{g-g_j}$ (`s03-09`) | $g-g_j$ bit sau tiền tố tự do; [Mozart] 1, 2, 4 | Đủ |
| $2t_S+(b_1+b_2)t_T$ (`s04-05`) | (1) mỗi danh sách một lần định vị, (2) truyền $b_1+b_2$ khối; 8,2 ms | **Dòng "Trực quan." ("mỗi lần so, ít nhất một con trỏ tiến") giải thích cận số phép so sánh, không giải thích công thức I/O đang hiển thị**; hai loại chi phí (so sánh trong bộ nhớ, đọc đĩa) bị trộn trên một dòng |
| $\lceil n_r/w\rceil$ (`s05-02`) | Mỗi phép xử lý $w$ bit; 313 | Đủ |
| $T(q+1)/2-T/q$ (`s05-06`) | $5\le10$; $\approx16{,}5\,T$; mỗi định danh đầu bị so $q-1$ lần | Vì sao lần trộn thứ $i$ tốn khoảng $iT/q$ (danh sách đếm dài dần), tức cái "tam giác" sau tổng |
| *thiếu:* $1+c$, $f_r/(1+d)$ (băm tĩnh) | — | Không có trong bảng công thức, dù là chi phí trung bình duy nhất của bài |
| *thiếu:* $m\le6$ (Nhận xét 12.21), $64m<n_r$ (Nhận xét 12.37) | — | Hai ngưỡng này chính là "giả thiết làm lựa chọn hỏng" mà mạch 6 cần, nhưng không có trang |

---

## 2. Nhận xét mạch truyện

### 2.1 Thứ tự các mạch

Thứ tự 1 → 2 → 3 (bài toán 1) → 4 → 5 (bài toán 2) → 6 hợp lý. Chuỗi số trên bảng `takes` là cái xương sống tốt: 44 → 36,9 → 20,5 → 8,2 → 4,1 ms, rồi 52 ms cho truy vấn khoảng, rồi 10 000 phép so sánh → 313 phép AND. Có ba chỗ sinh viên sẽ hụt:

1. **Bài toán 2 bị treo khoảng 76 phút** (giới thiệu ở `s01-09`, dùng lại ở mạch 4). Sau đó ba mạch dùng ba truy vấn khác nhau:
   - mạch 1: Finance và 80 000, $\{2,9\}\cap\{9,12\}$;
   - mạch 4: Comp. Sci. và lương từ 90 000, $[1,7,11]$, $[2,4,11]$;
   - mạch 5: Comp. Sci./Physics và lương từ 80 000.

   Không có hình nào nối ba truy vấn đó.
2. **Mạch 3 → 4 là đổi bài toán, không phải nảy ra từ một giới hạn.** Câu liên kết "băm và B+-Tree trả lời một điều kiện" đúng, nhưng sinh viên cần một trang cho thấy "đã xong nhóm 1, sang nhóm 2" (bản đồ bài, đề xuất Đ1).
3. **Mạch 5 kết thúc lửng.** TRỘN-LẦN-LƯỢT được giới thiệu cùng với điểm yếu của nó, còn cách sửa (K-TRONG-Q) chỉ có ở buổi bài tập. Đây là quyết định của điều phối viên. Nhưng phần giảng nên ít nhất có một câu ý tưởng và một hình nhỏ ở cuối `s05-06`, trỏ sang `s07-09`.

### 2.2 Câu hỏi và đầu ra từng mạch

| Mạch | Nhận xét |
|---|---|
| 1 | Đầu ra có số cụ thể, tốt. Nhưng câu hỏi ở `s01-07` là câu hỏi con; câu hỏi trung tâm không có trang. `s01-04b` (ứng dụng) đứng trước `s01-06` (bài toán), và lấy trước đáp số 8,2 ms của mạch 2 |
| 2 | Câu hỏi của mạch nằm ở `s02-12`, trang thứ 13 trên 19, và là một bước tính (TÁCH-LÁ), không phải câu hỏi dẫn đường ("làm sao để chỉ mục nhiều mức tự giữ cân bằng khi chèn?"). Bất kể quyết định E9, trang tiêu đề `s02-00` nên mang câu hỏi dẫn đường. Đầu ra đủ |
| 3 | Đầu ra "52 ms cho truy vấn khoảng" **không có trang**. Bài tập cuối mạch 12.3 hỏi về băm tĩnh trên nhiều dải khối, không kiểm thuật toán chính của mạch là băm mở rộng (bài về băm mở rộng nằm ở recitation `s07-05b`) |
| 4 | Câu hỏi ở `s04-03` tốt. Đầu ra "10 000 phép so sánh", tức điểm yếu mở mạch 5, chưa có trang rõ ràng |
| 5 | Câu hỏi ở `s05-03` tốt. Chỉ mục đảo chỉ có một trang, không hình, không ví dụ chạy |
| 6 | Hình `structure-choice-slide.svg` bị bỏ và không có hình thay. `s06-01` chỉ trả lời truy vấn điểm (Tình huống 12.1); câu hỏi trung tâm có bốn loại điều kiện. Tình huống 12.2 (8 646,9 ms qua chỉ mục, 44 ms quét), ví dụ rõ nhất cho "giả thiết hỏng", không được giao trang |

### 2.3 Liên kết giữa các mạch

- **1 → 2:** tốt (nghịch lý 12,3 > 4,4, rồi giải thích bằng tính chất "định vị đắt").
- **2 → 3:** nên nói cả hai số, 20,5 ms (5 khối) và 8,2 ms (2 khối khi có bộ đệm). Nếu không, sinh viên đã thấy 8,2 ms ở `s01-04b` sẽ hỏi "băm giảm từ 2 khối xuống 1 khối có đáng không?". Ghi chú VD 12.17 có so sánh này.
- **4 → 5:** liên kết định lượng tốt nhất của bài. Nên ghi trên mặt trang rằng một phép so sánh và một phép trên từ máy đều tính là một phép toán của bộ xử lý, để sinh viên chấp nhận phép so 10 000 với 313.
- **Thiếu hai liên kết bên trong mạch:**
  - băm tĩnh → băm mở rộng (`s03-02` → `s03-03`);
  - bitmap → chỉ mục đảo (`s05-03` → `s05-04`).

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | B+-Tree (chính) | Băm tĩnh (phụ) | Băm mở rộng (cải tiến, vòng đủ) | TRỘN (chính) | Bitmap, chỉ mục đảo, TRỘN-LẦN-LƯỢT (phụ) |
|---|---|---|---|---|---|
| Bài toán | `s01-06` ✓ | dùng chung | dùng chung | `s01-09` ✓ | dùng chung |
| Ví dụ | `s01-07`, `s01-08` ✓ | — | `s03-03` ✓ | `s01-09` ✓ | — |
| Ứng dụng | `s01-04b` **trước bài toán**; `s01-10` ✓ nhưng không được nhắc lại khi B+-Tree xuất hiện | — | **không có** (ghi chú §1.3: hệ thật dùng băm cho chỉ mục trong bộ nhớ) | `s01-10` ✓ | `s01-10`, không nhắc lại |
| Tính chất | `s02-01`…`s02-05`, **xen với listing và chạy tay của QUÉT, TÌM-NHỊ-PHÂN-KHỐI**; không trang nào gom đủ bốn tính chất | — | lý do "tệp lớn dần" **không có trang** | `s04-01` ✓ | — |
| Ý tưởng | **không trang nào được giao** | ngầm ở `s03-01` | ngầm qua ví dụ `s03-03` | **không trang nào được giao** (câu "hai con trỏ đi song song") | bitmap ✓; chỉ mục đảo ✗ |
| Mã giả → chạy tay ngay sau | `s02-08`→`s02-09` ✓; `s02-10`, `s02-11`→`s02-12` ✓ (hai trang listing rồi mới chạy tay); TÌM-LÁ được gọi lại ✓ | `s03-01`→`s03-02` (vượt mức vòng rút gọn, chấp nhận được) | `s03-05`→`s03-06`, `s03-07` ✓ | `s04-02`→`s04-03` ✓, **nhưng `s04-03` không có hình hiện dần** | **`s05-02` đặt chi phí trước chạy tay `s05-03`**; chỉ mục đảo không có mã giả riêng (dùng lại TRỘN, chấp nhận được) |
| Cài đặt | `s02-13` ✓ | — | `s03-08` ✓ | `s04-04` ✓ | — |
| Đánh giá: bất biến | `s02-14`, `s02-15` ✓ | `s03-02` ✓ | `s03-09`, `s03-10` ✓ | `s04-05` ✓ | không bắt buộc |
| Đánh giá: tốt nhất / xấu nhất / trung bình | **thiếu**: chèn không tách (1 lần ghi) so với tách mọi mức ($2h_i+1$ lần ghi) chỉ có "một dòng"; có bộ đệm và không có bộ đệm chưa được trình bày như hai trường hợp | **thiếu** trung bình $f_r/(1+d)$ và xấu nhất $\lceil n_r/f_r\rceil$ | **thiếu** xấu nhất (tách liên tiếp tới 32 bit, chuỗi tràn) | **thiếu** (chỉ có cận trên) | — |
| Đánh giá: bộ nhớ | **thiếu** (số nút trong ≤ 10 101, Nhận xét 12.20; độ đầy ≥ một nửa, liên quan BT 12.2) | thiếu $n_B$ | **thiếu** kích thước bảng $2^g$ mục | thiếu | bitmap ✓ ($(n_A+1)n_r$ bit) |
| Cải tiến | mạch 3 ✓ | — | — | mạch 5 ✓; **TRỘN-LẦN-LƯỢT → K-TRONG-Q bị đẩy sang recitation** | — |
| Bài tập cuối mạch | `s02-18` ✓ | — | `s03-11`, **lệch chủ đề** | `s04-06` ✓ | `s05-07` (về bitmap, đặt sau chỉ mục đảo) |

Các lệch khác:

- **VD 12.4 hiện ba lần** (`s01-07`, `s01-08`, `s02-03`) trên cùng dữ liệu 76766, trong khi B+-Tree thiếu chỗ cho ví dụ Adams.
- **Phụ thuộc ngược:** `s02-15` dùng $h_i=4$, giá trị được suy ra ở `s02-17`.
- **Không có phản ví dụ nào trong kế hoạch hình:**
  - đổi chỗ $P_2$, $P_3$ trong B+-Tree;
  - (I3) bị phá trong băm mở rộng;
  - bitmap một bit mỗi khối;
  - $L(\text{data})=[2,1]$.

  Ghi chú có đủ cả bốn; đây là cách nhanh nhất để sinh viên thấy vì sao từng điều kiện cần thiết.

---

## 4. Đề xuất, xếp theo mức ưu tiên

**Đ1. Bản đồ bài và câu hỏi dẫn đường** (`s01-05`, mọi `s0K-00`)
- Hình: ô trên cùng "chi phí đọc khối" ($b\,t_T+S\,t_S$). Hai nhóm:
  - **Tìm theo khóa:** "một giá trị: ID = 76766 → mạch 2, 3"; "một khoảng: El Said ≤ tên ≤ Kim → mạch 2".
  - **Nhiều điều kiện:** "thuộc tính ít giá trị: Finance và 80 000 → mạch 4, 5"; "từ khóa: data và clean → mạch 5".
- Ô cuối: "chọn cấu trúc → mạch 6". Lấy bố cục từ `chapter-structure.svg` của ghi chú.
- Mỗi trang tiêu đề mạch hiện lại bản đồ, tô ô đang học, kèm một câu hỏi và một số kế thừa. Ví dụ `s03-00`: "B+-Tree đọc 5 khối, 20,5 ms, cho một mã. Đọc 1 khối được không?".
- Câu hỏi trung tâm đặt ở `s01-05`, hoặc ở trang đầu sau bìa.

**Đ2. Thước "ngân sách một giây"** (`s01-04b` và `s06-01`)
- Cả hai trang dùng cùng một trục 0–4 400 ms và một vạch đứng "1 000 ms = 1 giây".
- `s01-04b` chỉ có thanh quét 4 400 ms (vượt vạch) và một thanh nét đứt "?".
- `s06-01` thêm các thanh 3 690, 2 050, 820, 410 ms và giữ nguyên vạch.
- Bỏ con số 8,2 ms khỏi `s01-04b`. Việc này sửa được ba chỗ: ứng dụng đứng trước bài toán, thuật ngữ "bộ đệm" xuất hiện sớm, và câu hỏi treo có câu trả lời ở cuối bài.

**Đ3. Thang chi phí một truy vấn trên `takes`, hình lặp lại qua các mạch**
- Trục 0–55 ms, mỗi thanh ghi số khối:
  - quét 44 ms (400 khối liền);
  - tìm nhị phân 36,9 ms (9 khối rải);
  - B+-Tree 20,5 ms (5 khối);
  - B+-Tree có bộ đệm 8,2 ms (2 khối);
  - băm 4,1 ms (1 khối);
  - băm cho truy vấn khoảng 52 ms (480 thùng liền, viền đứt).
- Thêm thanh dần ở `s02-03`, `s02-15`, `s03-02`, `s03-10`. Sinh viên luôn thấy mình đang đứng ở đâu so với quét.

**Đ4. Tách màu để nghịch lý tự giải thích** (`s01-08`)
- Mỗi thanh chia thành hai đoạn: định vị (`\tB`) và truyền (`\tA`).
  - 4,4 = 4 + 0,4;
  - 12,3 = 12 + 0,3.
- Đặt dòng thay số của `s01-06` ngay ở đây. Nếu cần, gộp `s01-07` và `s01-08` thành một trang (hình `instructor-blocks-search` đã có nhãn 4,4 và 12,3 ms) để lấy chỗ cho Đ6.

**Đ5. Bước "ý tưởng" cho B+-Tree** (`s02-05` → `s02-06`)
- Hình hai ô:
  - trái: chỉ mục nhiều mức tĩnh, chèn 32222 thì có khối tràn, "+1 khối mỗi lần tra";
  - phải: cùng chỗ đó trong B+-Tree, lá đầy thì chia đôi, cha nhận thêm một con, "không khối tràn".
- Kèm một câu mở bằng động từ: "Cho mỗi nút đầy từ một nửa tới đầy hẳn; nút quá đầy thì chia đôi; cây chỉ cao thêm khi gốc chia."
- Thêm phản ví dụ đổi chỗ $P_2$, $P_3$ làm fragment ở `s02-07`.

**Đ6. Ví dụ Adams và phân biệt *chép* với *chuyển*** (`s02-11`, `s02-12`)
- Thêm một lớp đầu cho `bplus-lamport-run`, hoặc dùng trang lấy được từ Đ4: chèn Adams, lá [Brandt, Califieri, Crick] tách, Califieri được chép lên, cha có 4 con, dừng.
- Hình nhỏ ở `s02-11`, hai ô:
  - "chép": lá [Gold, Katz, Kim, Lamport] thành [Gold, Katz] và [Kim, Lamport]; Kim có mặt cả ở lá và ở cha;
  - "chuyển": nút [Califieri | Einstein | Gold | Kim] (5 con) thành [Califieri | Einstein] và [Kim]; Gold lên trên và không còn ở mức dưới.
- Chú thích: "lá phải giữ mọi khóa cho chuỗi lá; nút trong chỉ dẫn đường".
- Việc này cũng giảm tải cho `s02-12`, trang mà mục 0 đã đánh dấu là có thể không vừa.

**Đ7. Sửa phụ thuộc ngược trong mạch 2**
- Đổi thứ tự thành `s02-14` → cận chiều cao (`s02-17` cũ, thêm thay số `takes`: $\lceil\log_{10}10\,000\rceil=4$) → chi phí điểm → chi phí khoảng.
- Ở trang chi phí, thêm bảng "tốt nhất / xấu nhất" cho chèn: không tách thì $h_i$ lần đọc và 1 lần ghi; tách tới gốc thì $2h_i+1$ lần ghi.
- Thêm một dòng bộ nhớ: số nút trong ≤ 10 101, nên vừa bộ đệm (Nhận xét 12.20).

**Đ8. Lấy chỗ trong mạch 3 cho hai nội dung còn thiếu**
- Gộp TRA-BẢNG (3 dòng) vào cột trái của `s03-05`: 3 + 11 = 14 dòng, đúng trần 14.
- Hình độ sâu của `s03-04` chuyển thành trạng thái thứ hai của `s03-03`.
- Trang trống dùng cho §3.4, hình hai ô:
  - trái: ba mã 10101, 12121, 15151 cùng thuộc khoảng [10 000, 20 000] nhưng mũi tên tỏa ra thùng 3, 7, 5;
  - phải: cùng ba mã nằm liền trên một lá B+-Tree.
  - Chú thích: "băm: đọc cả 480 thùng, 52 ms > 44 ms quét; B+-Tree: đi dọc chuỗi lá".
- Ở fragment cuối của `s03-02`, thêm hai dòng:
  - $f_r/(1+d)$: 480 thùng, trung bình 20,8 < 25 bản ghi mỗi thùng;
  - "`takes` tăng lên 100 000 bản ghi mà vẫn 480 thùng: chuỗi 9 khối".

  Hai dòng này là cầu nối sang băm mở rộng.
- Ở `s03-07` lớp 4, ghi rõ "sau Califieri, Singh, Crick".

**Đ9. Vòng tập hợp: tập → danh sách → hàng bit** (`s01-09`, `s04-01`, `s05-01`)
- Hình ở `s01-09`: bảng 12 bản ghi chia 4 khối; tô Finance (2, 9) và 80 000 (9, 12) bằng hai kiểu viền; phần giao {9} tô nền; khối 3 có nhãn "chỉ đọc 1 trong 4 khối".
- `s04-01` dùng lại hình này.
- `s05-01` mở bằng VD 12.21: cùng hai tập viết thành hai hàng 12 bit, AND cho ra bit 9.
- Sinh viên thấy một truy vấn đi qua ba cách biểu diễn.

**Đ10. Ví dụ chạy tay TRỘN có hình** (`s04-03`, `s04-05`)
- Chồng lớp `merge-run-0..5`: hai hàng $[1,7,11]$, $[2,4,11]$, hai mũi tên $i$, $j$; mỗi lớp tiến một mũi tên; hàng xuất ∩ và \ bên dưới.
- `s04-05` dùng lại lớp 4 làm hình bất biến.
- Tách hai dòng chi phí ở `s04-05`:
  - "≤ $|L_1|+|L_2|$ phép so sánh", kèm dòng "Trực quan." hiện có;
  - "$2t_S+(b_1+b_2)t_T$", kèm chú giải (1), (2).
- Thêm câu "10 000 phép so sánh khi mỗi điều kiện khớp 5 000 bản ghi" làm fragment cuối, mở đường sang mạch 5.

**Đ11. Chỉ mục đảo cần một hình** (`s05-04`)
- Hai ô:
  - trái: ba tài liệu "data clean", "data base", "clean base";
  - phải: ba danh sách data [1, 2], clean [1, 3], base [2, 3]; mũi tên "đảo" từ tài liệu → từ sang từ → tài liệu.
- Bên dưới: hai thanh cùng tỉ lệ, bitmap $10^6$ bit và danh sách 64 000 bit (một từ có trong $10^3$ tài liệu).
- Câu kết: "từ hiếm thì danh sách gọn hơn; quay lại TRỘN".

**Đ12. Cuối mạch 5** (`s05-06`)
- Hình bậc thang: $q$ cột cao $2T/q, 3T/q,\dots,qT/q$; tổng diện tích bằng $T(q+1)/2-T/q$; nhãn "danh sách đếm dài dần".
- Fragment cuối: "Ý tưởng sửa: giữ trong một cấu trúc heap một phần tử của mỗi danh sách; mỗi định danh qua heap một lần (`s07-09`)".

**Đ13. Ứng dụng nhắc lại tại chỗ**
- Thêm một dòng "Trong hệ thật:" ở trang đánh giá của từng cấu trúc:
  - B+-Tree trên khóa chính, tra ở mỗi lần chèn (`s02-15`);
  - băm dùng cho chỉ mục trong bộ nhớ (trang §3.4 của Đ8);
  - giao tập con trỏ khi xử lý phép chọn hội (`s04-05`);
  - bitmap trong phân tích dữ liệu (`s05-02`);
  - ít nhất $k$ trong $q$ trong máy tìm kiếm (`s05-06`).
- Trong `s01-10`, bảng 5 hàng nhắc tên cấu trúc trước khi sinh viên biết chúng, nên nên rút về vai trò của hai bài toán.

**Đ14. Mạch 6 cần hình quyết định** (`s06-02`)
- Cây quyết định:
  - "một khóa hay nhiều điều kiện?";
  - nhánh một khóa: "một giá trị hay khoảng?", dẫn tới B+-Tree hoặc băm;
  - nhánh nhiều điều kiện: "ít giá trị hay từ khóa?", dẫn tới bitmap hoặc chỉ mục đảo;
  - "khớp phần lớn bảng?", dẫn tới quét.
- Mỗi lá ghi chi phí và "hỏng khi …", gồm $m\le6$, $64m<n_r$, băm lệch.
- Tình huống 12.2 làm ví dụ cho một giả thiết hỏng: hai thanh 8 646,9 ms và 44 ms.

**Đ15. Sửa nhỏ**
- `s02-01`: ghi rõ "định vị = 40 lần truyền; một lần đọc ngẫu nhiên = 41 lần truyền" để khớp ghi chú.
- Bảng thuật ngữ: "Bitmap Index" viết thường như các mục khác.
- `s03-11`: thêm câu hỏi tự kiểm tra 2 của §3.4 (chèn Music) làm "Câu hỏi", để kiểm băm mở rộng.
- Bổ sung mục 6 "Từng trang" vào tệp. Không có mục này, vòng rà tiếp theo không kiểm được mặt trang.

Các ý tốt nhất/xấu nhất của TRỘN và bộ nhớ của băm mở rộng chưa có trong ghi chú. Theo P1, cần thêm vào ghi chú trước khi đưa lên trang.

---

## 5. Chấm điểm

Mục Kể lại như sinh viên chỉ làm được một phần: câu hỏi trung tâm, bài toán 2, ý tưởng B+-Tree, lý do cần băm mở rộng, giới hạn truy vấn khoảng và chỉ mục đảo đều không rút ra được từ trang chiếu. Ý 3 cũng chưa đầy đủ: thiếu dòng trực quan cho $\lfloor\log_2b_r\rfloor+1$, lệch dòng trực quan ở `s04-05`, thiếu công thức băm tĩnh. Vì vậy ba tiêu chí có điều kiện đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7 |

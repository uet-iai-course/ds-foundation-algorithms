# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Chia dải véc-tơ", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `e399cc5` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Chia dải véc-tơ", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 5 "Chia dải véc-tơ" (Bài 02), bản sau chỉnh sửa vòng 2

Tôi đã đọc `storyboard-mach.md`, nhận xét lần trước, phần chung (bảng mạch, mục 4, mục 5) và §4–§5 của ghi chú. Tôi đã tính lại mọi số của ví dụ $4\times4$ và đều đúng:

- các cặp sau Combine: $(1,5),(2,2)$; $(3,2),(4,3)$; $(1,4),(2,6)$; $(3,7),(4,8)$;
- các danh sách $L_1=[5,4]$, $L_2=[2,6]$, $L_3=[2,7]$, $L_4=[3,8]$, và $y=(9,8,9,11)$;
- bảng ở `s05-04`: $I=32/24/20$; $H$ không Combine là 16; $H$ có Combine là $4/8/16$; bộ nhớ $4/2/1$;
- $C=40$.

Trong báo cáo, mã trang viết gọn `s05-0k`, tức `lec02-s05-0k`.

---

## A. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và hình dự kiến của `s05-00` … `s05-04`, kể cả mô tả hình ở mục 5 của phần chung.)*

### A.1. Ý đồ của mạch

Ở mạch trước, mỗi tác vụ Map phải giữ cả véc-tơ $v$. Khi $v$ có một nghìn tỷ thành phần, mỗi thành phần 8 byte, $v$ chiếm 8 TB, trong khi bộ nhớ một máy chỉ 64 GB (hộp trên hình `s05-01`), nên cách cũ không chạy được. Mạch này cắt các cột của $A$ thành dải và cắt $v$ thành đoạn tương ứng, để mỗi tác vụ chỉ giữ một đoạn. Mạch đi qua bốn chặng: giới hạn bộ nhớ và ý tưởng, mã giả, chạy tay hai dải trên ma trận $4\times4$, rồi chi phí khi đổi số dải.

Những chỗ chưa kể lại được:

- **$\beta$ là gì.** Không rút ra được từ trang chiếu (`s05-01`). Công thức $8\,\mathrm{TB}/\beta\le64\,\mathrm{GB}$ dùng $\beta$, nhưng không dòng nào nói $\beta$ là *số dải*. Dòng "Dải (stripe) $\delta$: nhóm cột của $A$ cùng đoạn $v^{(\delta)}$" định nghĩa dải thứ $\delta$, không định nghĩa $\beta$. Định nghĩa này lại vòng quanh, vì "đoạn $v^{(\delta)}$" cũng chưa được định nghĩa. Lần trước đây là ưu tiên số 1, nay vẫn còn.
- **Dải gồm những cột nào, có liền nhau, có bằng nhau không.** Không rút ra được từ trang chiếu (`s05-01`). Sinh viên chỉ đoán được qua "$\beta$ chia hết $N$" và "giữ được $N/\beta$ số" ở `s05-02`.
- **Tác vụ $A_{11}$ là khối nào.** Câu "Tác vụ của $A_{11}$ chỉ dùng $v_1$, $v_2$" dựa vào hình, nhưng hình `chia-dai-slide.svg` chỉ vẽ «mỗi tác vụ nối với cả $v$». Hình không vẽ lưới, không viền khối $A_{11}$ và không tô riêng $v_3$, $v_4$. Sinh viên phải nhớ lại mạch 4 mới biết $A_{11}$ là hàng 1–2, cột 1–2.

### A.2. Thuật toán

**CHIA-DẢI (thủ tục con)**

- *Ý tưởng:* xếp mỗi bản ghi vào dải chứa cột của nó và cắt $v$ đúng ở các ranh giới đó.
- *Các bước:* với mỗi dải, gom các bản ghi có cột thuộc dải ấy và các thành phần $v$ cùng chỉ số, rồi trả từng cặp (dải, đoạn $v$).
- *Chỗ không kể được:* "cột $j$ thuộc dải số $\lceil j\beta/N\rceil$" không rút ra được từ trang chiếu (`s05-02`, `s05-03`). Biểu thức chỉ có trong listing. Không trang nào nói nó nghĩa là "cột $j$ thuộc dải số mấy", và không trang nào thay số. Lớp 1 của hình chạy tay ghi "cột 1–2 với $v^{(1)}$", nên sinh viên biết *kết quả* nhưng không kiểm được công thức.

**NHÂN-THEO-DẢI**

- *Ý tưởng trong một câu:* chia cột của $A$ thành dải, cắt $v$ cùng chỗ, để tác vụ Map của mỗi dải chỉ đọc và giữ đoạn $v$ của dải mình, còn mọi bước khác như nhân theo hàng.
- *Các bước, kể bằng lời:*
  1. Chia dải: cột 1–2 đi với $(1,2)$, cột 3–4 đi với $(3,4)$.
  2. Chia mỗi dải thành vài phần. Ở ví dụ, dải 1 thành $A_{11}$, $A_{21}$ và dải 2 thành $A_{12}$, $A_{22}$. Mỗi phần có 4 bản ghi và giữ 2 số.
  3. Mỗi phần chạy Map có Combine, nhân bản ghi với thành phần $v$ trong đoạn của dải mình rồi cộng theo hàng. Đây là dòng viền đậm «đọc $v^{(\delta)}$, không cả $v$».
  4. Phân phối theo hàng. Mỗi hàng nhận hai tổng bộ phận «từ hai dải», Reduce cộng lại.
  5. Điền hàng vắng bằng 0, được $y=(9,8,9,11)$.
- *Vì sao giải được vấn đề:* mỗi tác vụ chỉ giữ $N/\beta$ số. Đủ dải thì đoạn vừa 64 GB.
- *Vì sao vẫn đúng:* kể được. Dòng "Cột $j$ dùng $v_j$ của dải mình, nên cặp phát ra như nhân theo hàng" đã có lý do, và lớp 4 («từ hai dải») cho thấy mỗi $y_i$ là tổng của hai phần.
- *Khác nhân theo hàng ở đâu:* chỉ ở dòng 3, tức thứ mỗi tác vụ đọc. Các cặp phát ra giống hệt mạch 4.

Những chỗ còn chưa kể trọn:

- **Dòng 2 của listing.** "$X^{(\delta)}$ thành $m_\delta$ phần bằng CHIA-ĐẦU-VÀO" là lời, không phải lời gọi có gán. Dòng 3 dùng $\delta$ và $X_p$ ngoài vòng "với mỗi $\delta$". Dòng 4 dùng $Z_1,\ldots,Z_m$, nhưng không dòng nào nói các phần của mọi dải được đánh số chung $1..m$ (`s05-02`).
- **Mỗi tác vụ cầm đoạn nào.** Lớp 2 chỉ ghi «giữ 2 số», không ghi $(1,2)$ hay $(3,4)$ cạnh từng tác vụ (`s05-03`). Sinh viên phải tự ghép với màu của lớp 1. Điểm khác duy nhất của thuật toán vì thế vẫn chưa hiện thành số trên hình.
- **Vì sao Map phát $(1,4)$ ở $A_{12}$.** Kể được nếu lớp 1 còn nhìn thấy khi lớp 3 hiện. Mô tả `handrun-stack` không nói các lớp chồng lên hay thay nhau. Không lớp nào viết một phép tính mẫu cho thấy $v_3$, $v_4$ lấy từ đoạn $(3,4)$.

### A.3. Các công thức chính

| Công thức (trang) | Kể lại được | Chỗ không rút ra được |
|---|---|---|
| $v:10^{12}\cdot8\,\mathrm B=8\,\mathrm{TB}$ (`s05-01`) | $10^{12}$ thành phần (lead `s05-00`), mỗi thành phần 8 byte | — |
| $8\,\mathrm{TB}/\beta\le64\,\mathrm{GB}\iff\beta\ge125$ (`s05-01`) | vế phải là hộp «bộ nhớ 64 GB»; $8000/64=125$ | vế trái là "một đoạn $v$" chỉ khi biết $\beta$ là số dải. **Không rút ra được từ trang chiếu (`s05-01`)** |
| $\lceil j\beta/N\rceil=\delta$ (`s05-02`) | đoán từ kết quả ở lớp 1 | **Không rút ra được từ trang chiếu (`s05-02`, `s05-03`)**: không có nghĩa bằng lời, không có dòng thay số |
| $I=16+4\cdot2=24$ (`s05-03`, fragment 5) | 16 bản ghi (lớp 1 "đủ 16 số", lớp 2 «4 bản ghi»), 4 tác vụ, 2 số mỗi tác vụ («giữ 2 số»); so với 32 | — |
| $I=n+m\cdot N/\beta$ (`s05-04`) | chú giải (1) bản ghi, (2) tác vụ, (3) đoạn $v$; hàng $\beta=1$ cho 32, khớp mạch 4 | không đặt cạnh $n+mN$; sinh viên phải tự thấy "chỉ $N$ thành $N/\beta$" |
| Cột $H$ có Combine 4, 8, 16 (`s05-04`) | câu Trực quan "mỗi hàng cắt $\beta$ dải nên gửi ít nhất $\beta$ cặp": 4 hàng × $\beta$ | nhãn ô "hàng / khối / cột" không nói là *mỗi phần* là một hàng, một khối hay một cột |
| $C=2n+mN/\beta=32+8=40$ (`s05-04`) | $40=24+16$ nếu tự cộng hai ô của bảng | **Không rút ra được từ trang chiếu (`s05-04`)**: số $2n$ là $n$ của $I$ cộng $n$ của $H$ không Combine, nhưng trang không tách ra. $C=I+H$ không được nhắc lại (lần cuối ở `s01-07`) |

**Tóm lại:** so với vòng trước, sinh viên đã kể được lý do của quan sát, tính đúng, bốn bước chạy tay có số và cơ sở của cột $H$. Còn thiếu bốn điều: **định nghĩa $\beta$** (`s05-01`), **nghĩa của $\lceil j\beta/N\rceil$** (`s05-02`/`s05-03`), **đoạn $v$ cụ thể của từng tác vụ** (`s05-03`) và **cách $C$ tách thành $I+H$** (`s05-04`).

---

## B. Các đề xuất lần trước đã làm được đến đâu

| Đề xuất (trang) | Trạng thái | Nhận xét |
|---|---|---|
| Định nghĩa $\beta$ trước phép tính (`s05-01`) | **Chưa làm** | Thứ tự dòng đã đổi đúng: quan sát → lý do → dải → phép tính. Nhưng dòng dải vẫn là "Dải (stripe) $\delta$: nhóm cột…", không có "$\beta$ dải", "liền nhau", "cùng bề rộng". Đây là lỗ hổng lớn nhất còn lại. |
| Lý do "bản ghi cột $j$ chỉ nhân với $v_j$" (`s05-01`) | **Đã làm, tốt** | Đúng chỗ, ngắn. |
| Vẽ lại hình «trước/sau» có số (`s05-01`) | **Làm một nửa** | Đã có «đọc thừa», «giữ 2 số», hộp 64 GB. Còn thiếu: lưới $A$, khung $A_{11}$, ô $v_3$, $v_4$ tô xám, đường cắt giữa cột 2 và 3. Hình cũng trộn hai thang: «giữ 2 số» của ví dụ $4\times4$ đứng cạnh «8 TB» của quy mô thật. |
| Bỏ dòng $\lceil j\beta/N\rceil$ khỏi `s05-01` | **Đã làm** | Nhưng biểu thức này không được giải nghĩa ở chỗ nào khác (A.3). |
| Lời gọi có gán $G$, $Y$, $y$ (`s05-02`) | **Đã làm phần lớn** | Dòng 4–7 tốt. Dòng 2 vẫn là lời và phạm vi của $\delta$ ở dòng 3 chưa rõ (A.2). |
| Nhãn «đọc $v^{(\delta)}$, không cả $v$» (`s05-02`) | **Đã làm** | |
| Dòng tính đúng có lý do (`s05-02`) | **Đã làm** | Có thể nói chặt hơn: "$v_j$ nằm trong đoạn của dải chứa cột $j$". Hiện câu viết "cột $j$ dùng $v_j$ của dải mình". |
| "Giả thiết:" có chủ ngữ (`s05-02`) | **Đã làm** | |
| Số của $A$ ở lớp 1 (`s05-03`) | **Đã làm** | |
| Đoạn $v$ cạnh từng tác vụ (`s05-03`) | **Làm một nửa** | Chỉ có «giữ 2 số», không có $(1,2)$/$(3,4)$. |
| Nhãn «$\lceil3\cdot2/4\rceil=2$» ở lớp 1 (`s05-03`) | **Chưa làm** | |
| $L_1…L_4$ «từ hai dải» ở lớp 4 (`s05-03`) | **Đã làm** | Đây là hình của tính đúng. Tốt. |
| Lời giải so với 32 (`s05-03`) | **Đã làm** | |
| Cột "cách chia", hàng $\beta=1$ chia theo hàng (`s05-04`) | **Đã làm, tốt** | Ba hàng khớp ba lưới của `s04-06`. |
| Câu Trực quan theo số dải mỗi hàng cắt (`s05-04`) | **Đã làm một nửa** | Giải thích được cột $H$, nhưng không nói cái được (đọc và giữ ít $v$ hơn), nên sinh viên không thấy đây là một sự đánh đổi. |
| Dạng tổng quát của $C$ có giải sẵn bài về nhà không (`s05-04`) | **Xử lý theo nhánh thứ hai** | 02.3 nay ghi "(trên lớp)", có ngoại lệ ở mục 11–12. Nhưng mặt trang không đóng khung dòng này thành bài tập và không tách $2n$ (xem C, D). |
| Đơn vị cột "Bộ nhớ (số $v_j$)" (`s05-04`) | **Chưa làm** | Lỗi nhỏ. |
| Ghi chú diễn giả: thời gian $n$ phép nhân; $m=\beta$ cho $n+N$; 32 GB cho $\beta\ge250$ (`s05-04`) | **Không thấy trong storyboard** | Mục trang không tóm tắt ghi chú diễn giả. |

### B.1. Vấn đề mới sinh ra ở vòng này

1. **Câu hỏi của mạch bị lộ đáp án (`s05-03`).** Câu hỏi mới là "mỗi tác vụ giữ mấy số của $v$?". Nhãn «giữ 2 số» đã có trên hình `s05-01` (hai trang trước) và lại hiện ở lớp 2 của chính `s05-03`, trước fragment 5. Sinh viên đọc ra (B) mà không cần chạy tay, nên câu hỏi không còn kiểm được hiểu nhầm nào. Theo NT33, câu hỏi phải buộc sinh viên dùng phần chạy tay.
2. **Lệch với bảng mạch.** Bảng mạch (mục 1, cột "Câu hỏi của mạch") vẫn ghi "$\beta=2$: $I$ (`s05-03` ▶)". Câu hỏi hiện tại hỏi số thành phần $v$.
3. **Bảng 4.2 của phần chung đã cũ.** Dòng $I=n+m\cdot N/\beta$ còn ghi Trực quan "dải hẹp đọc ít $v$; phần một cột không gộp", trong khi câu mới là "mỗi hàng cắt $\beta$ dải…". Mục 4.1 ghi cột phải `s05-02` 12 dòng, storyboard mạch ghi 13.
4. **Listing bỏ nhãn bước `▷ …`.** Mục 0.4 của phần chung yêu cầu chú thích `▷` mang nhãn bước in nghiêng. Listing chỉ còn `▷ điền hàng vắng`, trong khi các lớp chạy tay mang tên *chia dải*, *chia đầu vào*… Mối nối lớp ↔ dòng listing phải dựa vào tên thủ tục. Hình `bon-reducer` của mạch 6 có số dòng listing ở góc mỗi lớp; hình `chia-dai-run` thì không.

---

## C. Kiểm trình tự NT-DSFA-14 (vòng rút gọn của cải tiến)

| Bước | Trang | Đánh giá |
|---|---|---|
| Ứng dụng (chỉ ở mạch 1) | — | Đạt. Không nhắc lại; $10^{12}$ (PageRank) để ghi chú diễn giả nhắc là đủ. |
| Giới hạn có số → ý tưởng | `s05-01` | Đạt về thứ tự dòng. **Lệch nội dung:** ý tưởng dùng $\beta$ mà không định nghĩa $\beta$. |
| Mã giả đủ bước, hàm con có tên, có gọi | `s05-02` | **Lệch nhẹ:** dòng 2 là lời, không phải lời gọi có gán; phạm vi của $\delta$ ở dòng 3 không rõ; mất nhãn bước `▷`. |
| Chạy tay ngay sau mã giả, hiện dần | `s05-03` | Đạt về vị trí, bốn lớp và fragment 5. **Lệch:** câu hỏi bị lộ (B.1); các lớp không ghi dòng listing. |
| Cài đặt | — | Chấp nhận với vòng rút gọn. Nên có ở ghi chú diễn giả `s05-02`: chỉ số dải tính bằng phép chia nguyên; CHIA-DẢI duyệt bản ghi một lần. |
| Đánh giá: tính đúng | dòng dưới listing `s05-02`, lớp 4 `s05-03` | Đạt, có lý do và có hình. |
| Đánh giá: bộ nhớ, $I$, $H$ | `s05-04` | Đạt. Bảng ba cách chia đóng vai tốt nhất/xấu nhất của $H$, nhưng không gắn nhãn như «tốt nhất», «xấu nhất» ở `s04-06`. |
| Đánh giá: thời gian | — | **Thiếu trên mặt trang và trong mô tả ghi chú diễn giả.** "$n$ phép nhân, như nhân theo hàng" chỉ cần một câu ở ghi chú diễn giả `s05-04`. |
| Bài tập cuối mạch | dòng $C$ ở `s05-04` | Ngoại lệ có ghi ở mục 11–12. **Lệch hình thức:** dòng mở bằng "$\beta=2$, không Combine:", không có tên "Bài tập 02.3", không nêu câu hỏi, không có "Lời giải:". Sinh viên không biết đó là một bài tập. Các mạch khác có nhãn "Lời giải:" trên mặt trang. |

Thứ tự trong `s05-04` cũng nên sửa. Câu "Trực quan." giải thích cột $H$ của bảng, nên đặt ngay dưới bảng; dòng bài tập $C$ để cuối.

---

## D. Đề xuất theo trang (giữ 5 trang)

### `s05-00` — trang tiêu đề
Giữ nguyên.

### `s05-01` — Chia $A$ và $v$ thành dải (sửa trước tiên)

**Hình `chia-dai-slide.svg`, vẽ lại thành ba phần.** Mọi nhãn ≤ 5 âm tiết. Cập nhật dòng tương ứng ở mục 5 của phần chung.

- **Nửa trái «trước»:**
  - lưới $4\times4$, ô vuông nhạt (không cần số);
  - **$v_1,v_2,v_3,v_4$ đặt trên đầu bốn cột**, như hình `khoa-hang-slide` của `s04-02`, để sinh viên đã quen;
  - khối $A_{11}$ viền đậm, mũi tên từ khối tới cả bốn ô $v$;
  - ô $v_3$, $v_4$ tô xám, gạch chéo, nhãn «đọc thừa»; cạnh khung có nhãn «chỉ dùng $v_1,v_2$».
- **Nửa phải «sau»:**
  - cùng lưới, có đường cắt dọc đậm giữa cột 2 và 3, hai dải tô hai màu, nhãn «dải 1», «dải 2»;
  - $v$ trên đầu cột cắt thành $(v_1,v_2)\,|\,(v_3,v_4)$, cùng màu với dải;
  - mỗi dải nối tới đúng đoạn của nó, nhãn «giữ 2 số».
- **Dải dưới, tách riêng cho quy mô thật:**
  - thanh dài «$v$: 8 TB» chia thành nhiều đoạn nhỏ, có nhãn «125 đoạn»;
  - một đoạn tách ra, đặt vừa vào hộp «bộ nhớ 64 GB».

  Như vậy số 125 có hình, và ví dụ $4\times4$ không trộn với thang TB.

**Cột phải, ước ≈ 25 trên trần 30:**

1. "Bản ghi cột $j$ chỉ nhân với $v_j$." Giữ nguyên.
2. "Chia cột của $A$ thành $\beta$ dải (stripe) liền nhau, cùng bề rộng; cắt $v$ cùng chỗ thành $\beta$ đoạn." Dòng này **thay** "Dải (stripe) $\delta$: nhóm cột…" và định nghĩa luôn $\beta$.
3. Công thức hiển thị như hiện tại, đặt sau dòng 2.

Để bù số đếm, câu "Tác vụ của $A_{11}$ chỉ dùng $v_1$, $v_2$" chuyển thành nhãn hình «chỉ dùng $v_1,v_2$». Quan sát vẫn đứng trước lý do, nhưng nằm trên hình.

### `s05-02` — listing

Cột phải viết lại để dòng 2–4 nằm trong vòng lặp theo dải (13 dòng, mỗi dòng ≤ 40 ký tự):

```
NHÂN-THEO-DẢI(X, v, β, m₁,…,m_β, r, h)
1  các (X⁽ᵟ⁾, v⁽ᵟ⁾) ← CHIA-DẢI(X, v, β)
2  với δ = 1,…,β:
3    các Xₚ ← CHIA-ĐẦU-VÀO(X⁽ᵟ⁾, m_δ)
4    với mỗi Xₚ đó, song song:
       Zₚ ← CHẠY-MAP-CÓ-COMBINE(Xₚ,
         MAP-TÍCH đọc v⁽ᵟ⁾, REDUCE-CỘNG)
5  G₀,…,G[r−1] ← PHÂN-PHỐI-VÀ-NHÓM(
       mọi Zₚ, h, r)
6  Y ← nối CHẠY-REDUCE(G[z], REDUCE-CỘNG)
7  y ← (0,…,0); với mỗi (i, x) của Y:
       yᵢ ← x                 ▷ điền hàng vắng
8  trả y
```

- Viền đậm dòng 4 với nhãn hiện có. Viết thống nhất $G[z]$ theo quy ước chỉ số trong `<pre>`.
- Cột trái CHIA-DẢI: thêm chú thích `▷ cột j thuộc dải số mấy` sau $\lceil j\beta/N\rceil$, nếu dòng còn chỗ. Nếu không, đặt nhãn nghĩa ở lớp 1 của `s05-03`, xem dưới.
- Dòng tính đúng: "**Tính đúng.** $v_j$ nằm trong đoạn của dải chứa cột $j$, nên mỗi bản ghi phát cặp như nhân theo hàng." Số đếm tăng khoảng 4; cần đo lại, trần 40.

### `s05-03` — chạy tay ▶

**1. Đổi câu hỏi về $I$** cho khớp bảng mạch. Hỏi $I$ thì sinh viên phải đọc các nhãn của lớp 2 rồi tính, không đọc thẳng ra đáp án.

- "**Câu hỏi:** bốn tác vụ đọc tổng cộng bao nhiêu số ($\tA I$)? (A) 32 (B) 24 (C) 20"
- Hiểu nhầm của phương án sai:
  - (A): tác vụ vẫn đọc cả $v$, như nhân theo hàng.
  - (C): nghĩ mỗi đoạn $v$ chỉ được đọc một lần cho cả dải ($16+4$), quên rằng hai tác vụ cùng dải đều đọc nó.

  Phương án (C) còn nối sang nhận xét "$m=\beta$ thì mỗi $v_j$ đọc đúng một lần" của Bài tập 02.3.
- Fragment 5: "**Lời giải:** (B)." và công thức hiển thị $\tA I=16+4\cdot2=24$. Bỏ câu "Nhân theo hàng đọc 32." vì phương án (A) đã mang số 32. Số đếm giữ ≈ 28–30.

**2. Bổ sung từng lớp, chỉ bằng nhãn hình:**

| Lớp | Thêm |
|---|---|
| 1 *chia dải* | Dưới cột 3 có nhãn «$\lceil3\cdot2/4\rceil=2$», để công thức của CHIA-DẢI có một lần thay số. Góc lớp ghi «dòng 1». |
| 2 *chia đầu vào* | Cạnh mỗi khung tác vụ, một ô nhỏ ghi **đúng đoạn nó đọc**: «đọc (1, 2)» cho $A_{11}$, $A_{21}$; «đọc (3, 4)» cho $A_{12}$, $A_{22}$. Giữ «4 bản ghi». Góc lớp ghi «dòng 2–3». |
| 3 *chạy Map* | Một phép tính mẫu trên $A_{12}$: «$0\cdot3+1\cdot4=4$». Phép tính này cho thấy $v_3$, $v_4$ lấy từ đoạn của dải 2 và ra cặp $(1,4)$. Góc lớp ghi «dòng 4». |
| 4 *phân phối*, *Reduce* | Giữ nguyên. Góc lớp ghi «dòng 5–7». |

Nói rõ trong mục 5 của phần chung: các lớp **chồng lên nhau**, lớp sau không che số của $A$ ở lớp 1. Phép tính ở lớp 3 cần nhìn thấy các số đó.

### `s05-04` — Chi phí

1. **Bảng.** Sửa nhãn cách chia và thêm một cột so sánh với nhân theo hàng:

   | $\beta$; mỗi phần là | $\tA I$ theo hàng | $\tA I$ chia dải | $\tB H$ không Combine | $\tB H$ có Combine | Bộ nhớ (số $v_j$) |
   |---|---|---|---|---|---|
   | 1; một hàng | 32 | 32 | 16 | 4 | 4 |
   | 2; khối $2\times2$ | 32 | 24 | 16 | 8 | 2 |
   | 4; một cột | 32 | 20 | 16 | 16 | 1 |

   Cột "$I$ theo hàng" là dãy 32 của ba lưới `s04-06`. Đặt cạnh nhau, sinh viên thấy ngay hai điều:
   - với **cùng một cách chia khối** (hàng 2), chỉ đổi thứ được đọc mà $I$ giảm từ 32 xuống 24, còn $H$ vẫn 8 như mạch 4;
   - phần $mN$ trở thành $mN/\beta$.

   Số trong ô không tính; ô tiêu đề tăng khoảng 3 từ.
2. **Câu Trực quan** đặt ngay dưới bảng: "**Trực quan.** Mỗi hàng cắt $\beta$ dải nên gửi ít nhất $\beta$ cặp." Giữ nguyên câu. Sự đánh đổi ($I$ và bộ nhớ giảm, $H$ có Combine tăng) để ghi chú diễn giả nói, vì trần 40 không đủ chỗ.
3. **Dòng bài tập**, đặt cuối trang:
   - "**Bài tập 02.3** (không Combine). **Lời giải:**"
   - công thức hiển thị `aligned`:
     $$C=\tA I+\tB H=\Big(n+\tfrac{mN}{\beta}\Big)+n=2n+\tfrac{mN}{\beta}$$
     $$=24+16=40.$$

   Dòng này nhắc lại $C=I+H$, tách $2n$ thành hai nguồn, và đóng khung đúng là bài tập có lời giải, khớp ngoại lệ ở mục 11–12.
4. **Ghi chú diễn giả:**
   - thời gian vẫn là $n$ phép nhân;
   - $\beta=1$ là nhân theo hàng;
   - khi $m=\beta$, $C=2n+N$, mỗi $v_j$ đọc đúng một lần;
   - máy 32 GB cần $\beta\ge250$;
   - ở ma trận web, mỗi hàng chỉ có 10–15 phần tử khác 0, rải trên nhiều dải, nên Combine gần như không gộp được.

### Sửa phần chung cho khớp
- Bảng mạch, mục 1, mạch 5: giữ "$\beta=2$: $I$", nếu theo đề xuất trên. Nếu không theo, phải sửa bảng mạch.
- Bảng 4.2, dòng $I=n+m\cdot N/\beta$: đổi cột Trực quan theo câu mới.
- Mục 4.1: số dòng cột phải của `s05-02`.
- Mục 5: dòng `chia-dai-slide.svg` (ba phần, $v$ trên đầu cột, 125 đoạn) và dòng `chia-dai-run-1…4` (đoạn cụ thể, phép tính mẫu, số dòng listing, các lớp chồng nhau).

---

## E. Ngân sách trang (NT-DSFA-16)

Không thêm trang. Mạch 5 giữ 5 trang, phần giảng giữ 72. Mọi bổ sung đều nằm ở nhãn hình (không tính vào số đếm), ô số của bảng, công thức hiển thị (không tính), hoặc thay cho dòng bị bỏ:

- `s05-01`: dòng $A_{11}$ chuyển thành nhãn hình; dòng định nghĩa dải được thay;
- `s05-03`: bỏ câu "Nhân theo hàng đọc 32.".

Ước tính: `s05-01` ≈ 25/30, `s05-02` ≈ 40/40 (cần đo), `s05-03` ≈ 28/30, `s05-04` ≈ 39/40. Cần đo lại bằng `chk-sb-dem.py`.

## F. Ưu tiên sửa

1. **`s05-01`:** định nghĩa $\beta$ là số dải liền nhau, cùng bề rộng; vẽ lại hình với $v_j$ trên đầu cột, $A_{11}$, «đọc thừa», và dải «125 đoạn» tách riêng.
2. **`s05-03`:** đổi câu hỏi về $I$ với (A) 32, (B) 24, (C) 20 để không lộ đáp án; ghi «đọc (1, 2)» / «đọc (3, 4)» cạnh từng tác vụ; thêm nhãn «$\lceil3\cdot2/4\rceil=2$» và phép tính mẫu; ghi số dòng listing ở mỗi lớp.
3. **`s05-04`:** đóng khung "Bài tập 02.3 … Lời giải:" với $C=I+H$ tách $2n$; thêm cột "$I$ theo hàng"; đặt câu Trực quan ngay dưới bảng.
4. **`s05-02`:** đưa dòng 2–4 vào vòng "với $\delta$", viết CHIA-ĐẦU-VÀO thành lời gọi có gán; viết dòng tính đúng theo "$v_j$ nằm trong đoạn của dải chứa cột $j$".
5. **Phần chung:** đồng bộ bảng mạch, các bảng 4.1 và 4.2, và mục 5.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |

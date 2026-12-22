# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong bốn tệp: storyboard mạch 2, nhận xét trước, phần chung và §1.2–§2.4 của ghi chú. Dưới đây là báo cáo.

# Rà storyboard mạch 2, bản sửa v3: Tìm bản ghi theo khóa trên đĩa và B+-Tree (Bài 12)

**Đổi mã trang:** nhận xét trước dùng mã của bản v2. Bản v3 đã đánh lại mã: cận chiều cao là `s02-15` (v2 là `s02-17`), chi phí điểm là `s02-16` (v2 là `s02-15`), chi phí khoảng là `s02-17` (v2 là `s02-16`). Báo cáo này dùng mã v3.

---

## Kể lại như sinh viên

*Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của `s02-00` … `s02-18`.*

### 1. Ý đồ của phần này

Bảng nằm trên đĩa. Một lần đọc rời một khối tốn bằng 41 lần truyền liền, nên muốn tìm bản ghi theo khóa nhanh thì phải giảm số lần định vị, không chỉ giảm số khối (`s02-01`). Phần này rút ra bốn tính chất của đĩa và tệp: định vị đắt, tệp xếp theo khóa, khối chứa nhiều mục, tệp thay đổi. Cùng lúc, nó đo ba cách làm mốc: quét 44 ms, tìm nhị phân 36,9 ms, chỉ mục nhiều mức 3 lần đọc. Sau đó nó ghép bốn tính chất thành B+-Tree và đi đủ vòng: định nghĩa, tìm điểm, tìm khoảng, chèn có tách nút, cài đặt, tính đúng, cận chiều cao, chi phí, bài tập. Phần kết là 20,5 ms khi bộ đệm rỗng và 8,2 ms khi bộ đệm giữ ba mức trên.

**Không rút ra được từ trang chiếu:**
- **`s02-00`, `s02-01`: cần nhanh tới mức nào.** Mục tiêu 10 ms mỗi truy vấn không có tên ở trang nào của mạch 2. Nó chỉ xuất hiện dưới dạng "< 10" trong một ô bảng ở `s02-16`. Tôi phải nhớ lại mạch 1 mới biết 10 là gì.
- **`s02-16`: vì sao mạch chưa xong.** Dòng "**Kết luận:** còn 2 khối khi đệm ba mức trên; đọc 1 khối cần cấu trúc khác" đặt ngay dưới ô "8,2 ms < 10". Tôi đọc ra là mục tiêu đã đạt, nên không hiểu vì sao còn cần cấu trúc khác. Lý do thật nằm ở ghi chú (câu cuối §2.4): khi bộ đệm rỗng, cây vẫn đọc 5 khối, 20,5 ms, vượt 10 ms. Mặt trang không nói câu đó.

### 2. Từng phương pháp

**QUÉT (`s02-02`)**
- *Ý tưởng:* định vị một lần, đọc liền mọi khối.
- *Các bước:* định vị khối 1, đọc lần lượt từng khối, xuất bản ghi khớp, dừng sớm khi tìm theo khóa chính và đã gặp bản ghi.
- *Chi phí:* một định vị cộng $b_r$ lần truyền, 44 ms trên `takes`.
- Kể lại được. Trang không có câu ý tưởng riêng cho QUÉT, nhưng listing 7 dòng đủ rõ.

**TÌM-NHỊ-PHÂN-KHỐI (`s02-02`, `s02-03`)**
- *Ý tưởng:* đọc khối giữa, so $v$ với khóa nhỏ nhất và lớn nhất của khối, bỏ nửa không thể chứa $v$.
- *Các bước:* hình chồng lớp cho tôi chạy lại được. Ngoặc $[1,4]$ thành $[3,4]$ rồi $[4,4]$; khối bị bỏ chuyển xám, có nhãn "không chứa v"; vòng 3 có nhãn "thấy 76766".
- *Vì sao đúng:* dòng bất biến "nếu $v$ có, khối chứa $v$ thuộc $[lo,hi]$", cộng các khối xám trên hình.
- *Khác QUÉT:* đọc ít khối hơn nhưng mỗi khối tốn một lần định vị. Thua quét ở 4 khối (12,3 > 4,4), thắng ở 400 khối (36,9 < 44).
- Kể lại được đầy đủ.

**Chỉ mục thưa, chỉ mục dày, chỉ mục nhiều mức (`s02-04`)**
- *Ý tưởng:* mỗi khối đọc chọn một trong 100 nhánh, thay vì 2 nhánh như tìm nhị phân.
- *Định nghĩa và quy tắc chọn:* kể được. Định nghĩa dày và thưa có trên trang; quy tắc "khóa ≤ v lớn nhất" có trên khung phóng.
- **Không rút ra được từ trang chiếu (`s02-04`):** vì sao đúng 3 mức. Hình chỉ ghi "10 000 khối" ở tầng đáy, còn hai tầng trên không có số khối (100 và 1). Trang cũng không nói 10 000 khối đến từ $10^6$ bản ghi chia 100 mục mỗi khối. Tôi phải tự đoán phép chia 10 000 → 100 → 1.

**Khối tràn (`s02-05`)**
- Kể lại được: khối 2 đầy nên 32222 vào khối tràn. TÌM-NHỊ-PHÂN-KHỐI dừng ở khối 2 và trả "không có", tức trả sai. Đi theo con trỏ thì đúng nhưng tốn thêm 4,1 ms. Mục (22222, 2) của chỉ mục thưa cũng dẫn tới đường này, nên chỉ mục không tự sửa được. Chèn nhiều thì tệp phải sắp lại.

**B+-Tree: ý tưởng và định nghĩa (`s02-06`, `s02-07`)**
- Kể lại được bốn cặp tính chất và đặc điểm: mỗi nút một khối; lá nối theo khóa; nút có tới $n$ con; chừa nửa chỗ, đầy thì tách.
- **Không rút ra được từ trang chiếu (`s02-07`, `s02-06`):**
  - **Lá chứa gì.** Mặt trang `s02-07` không nói mỗi khóa ở lá đi kèm con trỏ bản ghi, tức lá là một chỉ mục dày. Vì thiếu câu đó, tôi không giải thích được hai điều. Thứ nhất, vì sao TÌM trả "$P_i$" là con trỏ bản ghi. Thứ hai, vì sao cây theo `name` ở `s02-06` dùng được trên tệp xếp theo `ID`, trong khi `s02-04` dạy rằng chỉ mục thưa đòi tệp xếp theo khóa.
  - **$h_i$ là gì.** Định nghĩa chiều cao đã chuyển xuống ghi chú diễn giả. Hình `s02-06` chỉ ghi "mức 3". Từ `s02-14` tới `s02-17`, mọi công thức dùng $h_i$. Ở $h_i+1$, tôi đoán $h_i$ là số nút trên đường đi chứ không phải số cạnh, nhưng trang không nói.

**CHỌN-CON, TÌM-LÁ, TÌM, TÌM-KHOẢNG (`s02-08`, `s02-09`)**
- Kể lại được đầy đủ.
- Ở mỗi nút trong, chọn con nằm sau khóa lớn nhất không vượt $v$, giống chỉ mục thưa. Tới lá thì tìm trong lá.
- Với một khoảng, xuống lá của $lb$, rồi đi dọc chuỗi lá cho tới khi gặp khóa lớn hơn $ub$.
- Nhãn ①②③ và a–d cho tôi chạy lại. Câu "nút trong như chỉ mục thưa" nối trực tiếp với `s02-04`; đây là cải tiến tốt của bản này.

**CHÈN và bốn thủ tục con (`s02-10` … `s02-12`)**
- Kể lại được đầy đủ.
  - Lá thừa một khóa thì tách đôi; khóa đầu của lá mới được chép lên cha và vẫn ở lại lá, vì lá giữ mọi khóa.
  - Cha thừa một con thì tách; $K_t$ chuyển lên, vì nút trong chỉ dẫn đường.
  - Chỉ khi gốc tách thì cây cao thêm.
- Ví dụ Lamport: chép Kim, chuyển Gold, gốc thành [Gold | Mozart], chiều cao vẫn 3.
- Lớp 0 tô phần đổi do Adams, nên tôi biết Califieri ở cha đến từ đâu.

**Cận chiều cao (`s02-15`)**
- Kể lại được. Cây thấp nhất có thể (ít khóa nhất cho một chiều cao) có gốc 2 con, mỗi mức trong nhân ít nhất $\lceil n/2\rceil$, mỗi lá ít nhất $\lceil(n-1)/2\rceil$ khóa. Hình cho 4, 8, 16 khóa với $h_i$ = 2, 3, 4.
- Chỗ nhỏ: bước từ $N>\lceil n/2\rceil^{h_i-1}$ sang $h_i\le\lceil\log\ldots\rceil$ phải tự lấy logarit. Tôi tự làm được.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ hở |
|---|---|---|
| $b\,t_T+S\,t_S$ (`s02-01`) | Số khối nhân giá một lần truyền, cộng số lần định vị nhân giá một lần định vị. Liền nhau thì $S=1$, rải rác thì $S=400$. | không |
| $(\lfloor\log_2b_r\rfloor+1)(t_S+t_T)$ (`s02-03`) | (1) số vòng, mỗi vòng bỏ nửa đoạn; (2) giá một lần đọc rời. Ra 12,3 ms > 4,4 và 36,9 ms < 44. | không |
| $14\cdot4{,}1$ so với $3\cdot4{,}1$ (`s02-04`) | Vế trái: tìm nhị phân trên 10 000 khối chỉ mục dày. Vế phải: một khối mỗi mức, ba mức. | **không rút ra được (`s02-04`):** vì sao 3 mức, vì hình thiếu số khối 100 và 1 |
| Ghi từ 1 tới $2h_i+1$; Lamport $5\le7$ (`s02-14`) | Cột "Lamport ghi" cho 2 + 2 + 1. Từ đó tôi suy ra mỗi mức tách ghi 2 nút, cộng 1 nút cuối. | kể được, nhưng phải tự suy; "đọc $h_i$" không có số Lamport (3) |
| $N\ge2\cdot\lceil n/2\rceil^{h_i-2}\cdot\lceil(n-1)/2\rceil$ (`s02-15`) | (1) gốc ít nhất 2 con; (2) mỗi mức trong nhân ít nhất $\lceil n/2\rceil$; (3) mỗi lá ít nhất nửa đầy. | Cây $h_i=2$ trên hình không có mức trong, nhưng ngoặc (2) vẫn được hứa cho mọi cây |
| $(h_i+1)(t_S+t_T)$ và bảng (`s02-16`) | $h_i$ nút trên đường đi cộng 1 khối bản ghi, mỗi lần đọc rời. | **không rút ra được (`s02-16`):** "421 nút" là nút gì, và vì sao hàng đó liên quan tới hàng "đệm ba mức trên"; vì sao $n=20$ khi `s02-04` nói một khối chứa 100 mục |
| $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ (`s02-17`) | (1) đường a xuống lá đầu; (2) các lá giữa, chỉ chứa khóa khớp và đầy từ nửa; (3) lá cuối. Ví dụ ra 3 + 1 + 1 = 5 ≤ 6. | không |
| $(4+m)\cdot4{,}1\le44$ (`s02-17`) | — | **không rút ra được (`s02-17`):** công thức đứng cùng dòng với ví dụ El Said ($h_i=3$), nên tôi đọc 4 thành "3 + 1". Trang không nói 4 là $h_i$ của `takes`, $m$ là số lần đọc rời qua chỉ mục không phân cụm, và 44 là giá của quét. |

**Tóm lại:** mọi thuật toán giờ đã kể lại được; đây là tiến bộ rõ so với v2. Còn bốn chỗ hở:
1. Mục tiêu và điểm dừng của mạch (`s02-00`, `s02-16`).
2. Lá kèm con trỏ bản ghi và định nghĩa $h_i$ (`s02-07`).
3. Số khối từng tầng của chỉ mục nhiều mức (`s02-04`).
4. Hai thành phần số ở các trang chi phí: 421 nút (`s02-16`) và $(4+m)$ (`s02-17`).

---

## Đề xuất lần trước đã làm đến đâu

| Đề xuất (nhận xét trước) | Trạng thái | Đánh giá |
|---|---|---|
| A1. Mục tiêu và giới hạn lên mặt trang (nay `s02-16`) | **Một phần, có chỗ lệch ý** | Số 36,9, 44 và 10 đã vào ô bảng, tốt. Nhưng câu "Kết luận:" lại nhấn vào trường hợp bộ đệm giữ ba mức trên (8,2 ms, đã đạt), nên sinh viên không thấy lý do đi tiếp. Số 10 không có chữ "mục tiêu". |
| A2. Bất biến của phép tìm có cách giữ | **Đã làm** | Câu "CHỌN-CON giữ nhờ tính chất khoảng" có trên trang. "Nằm dưới $C$" mơ hồ hơn "thuộc cây con gốc $C$". Tính đúng của TÌM-KHOẢNG vẫn không có. Phản ví dụ đổi $P_2$, $P_3$ chỉ ở ghi chú diễn giả, mà người rà không nhận ghi chú diễn giả. |
| A3. `s02-04`: cùng dạng cận, định nghĩa chỉ mục dày, nhãn nhiều mức | **Đã làm, tốt** | $\lfloor\log_2 10\,000\rfloor+1=14$ đúng và cùng dạng với `s02-03`. Định nghĩa dày và thưa theo Đ 12.10. Còn thiếu ý "lặp tới khi vừa một khối": hình không có số khối 100 và 1. |
| A4. `s02-14`: gắn nhãn số lần ghi | **Đã làm** | Cột "Lamport ghi" thay câu chữ, tốt. Lý do của $2h_i+1$ vẫn phải tự suy. |
| A5. `s02-15`: ba thừa số có nhãn | **Đã làm, tốt** | Có ngoặc (1)–(3), chú giải và ngoặc trên hình. Đây là trang chứng minh tốt nhất của mạch. |
| A6. `s02-11`: lý do của chép lên và chuyển lên | **Đã làm, tốt** | "lá giữ mọi khóa" và "nút trong chỉ dẫn đường". |
| A7. `s02-06`: "chừa nửa chỗ", nhãn $n\approx100$ | **Đã làm** | Dòng 2 vẫn là "lá nối theo khóa". "chọn 1 con" chỉ là nhãn hình, không gắn với tính chất nào. Chấp nhận được, vì dòng 3 "nút tới $n$ con" đã gánh ý đó. |
| B1. Đánh dấu "Tính chất k" | **Đã làm** | Tiêu đề `s02-01`, `s02-04`, `s02-05` mang nhãn; `s02-02` mở bằng "Tính chất 2.". Vị trí không đồng nhất (ba trang ở tiêu đề, một trang ở dòng đầu), nhưng đủ để `s02-06` gọi lại. |
| B2. `s02-05`: trả lại nửa động lực | **Đã làm** | "chèn nhiều thì tệp phải sắp lại". Giới hạn thứ hai (tìm theo khóa khác khóa xếp tệp) vẫn vắng; xem A3 dưới đây. |
| B3. `s02-12`: lớp 0, cây kết quả, hàng mới mỗi lượt, bố cục 60/40 | **Đã làm, tốt** | Hết xung đột với quy tắc "fragment chỉ thêm". Có cây nhỏ hai tầng ở lượt 6. |
| B4. `s02-03`: mốc 44 ms, bất biến "nếu $v$ có" | **Đã làm** | |
| B5. `s02-07`: cột $n=4$ | **Một phần** | Cột cho khoảng cho phép (2–3, 2–4), không cho giá trị thật của cây. Trang không có hình, nên sinh viên vẫn phải lật về `s02-06` để kiểm. |
| B6. `s02-08`: nối CHỌN-CON với chỉ mục thưa | **Đã làm, tốt** | |
| B7. `s02-10`: một dòng ứng dụng | **Chưa làm** | Giả thiết "$v$ chưa có" ở Đầu vào vẫn không có lý do. |
| B8. `s02-16`: nối hàng bộ nhớ với hàng bộ đệm; ghi $n=20$ là giả định | **Một phần** | "421 nút" đã vào ô; ô "$h_i\le4$: 5" đã gọn. Vẫn không nói 421 là nút trong, cũng không nói vì sao $n=20$. |
| C. Đánh lại mã trang; "uniquifier"; nhãn "a ≥ Einstein"; ô TẠO-GỐC-MỚI | **Đã làm** | Ô TẠO-GỐC-MỚI ghi "cùng mức"; vế "sâu thêm 1" ở ghi chú diễn giả. Chấp nhận được. |

**Tóm lại:** 15 trên 17 mục đã làm hết hay gần hết, phần lớn làm tốt. Hai mục quan trọng nhất cho sinh viên vẫn treo hoặc lệch ý: lối ra của mạch (A1, nay sai hướng ở câu Kết luận) và một dòng ứng dụng (B7).

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Chỗ lệch |
|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 | **Lệch nhẹ.** Mạch 2 không nhắc đầu vào và đầu ra của bài toán 1, cũng không nhắc mục tiêu 10 ms. Vai trò của B+-Tree trong hệ thật (chỉ mục tự tạo trên khóa chính, tra ở mỗi lần chèn để kiểm trùng; §1.3) không xuất hiện ở trang nào của mạch 2. |
| 4. Tính chất | `s02-01` … `s02-05` | (a) Listing, chạy tay và bất biến của hai cách cơ sở nằm trong bước 4. Đây là chỗ lệch đã khai ở mục 12, chấp nhận được. (b) Tính chất 2 không có trang riêng: nó là dòng đầu của trang listing `s02-02`. (c) Giới hạn thứ hai của NX 12.8, tìm theo khóa khác khóa xếp tệp, bị bỏ. Hệ quả: sinh viên không biết vì sao cây theo `name` dùng được, xem A3. |
| Thuật toán phụ, vòng rút gọn | `s02-02`, `s02-04` | QUÉT và TÌM-NHỊ-PHÂN-KHỐI đủ ý tưởng, mã giả và chi phí. QUÉT không có câu ý tưởng, nhưng chỗ này nhỏ. Chỉ mục nhiều mức không có mã giả; ghi chú cũng không có khối thuật toán cho nó. Câu "nút trong như chỉ mục thưa" ở `s02-08` bù được phần này. |
| 5. Ý tưởng | `s02-06`, `s02-07` | Đúng chỗ. Định nghĩa thiếu "lá kèm con trỏ bản ghi" và $h_i$. |
| 6. Mã giả và chạy tay | `s02-08`→`s02-09`; `s02-10`, `s02-11`→`s02-12` | Đạt: thủ tục có tên, CHÈN-VÀO-CHA gọi lại chính nó, chạy tay đứng ngay sau listing, hình hiện dần. `s02-03` lượt 1 vẫn gộp ba bước (*đọc khối giữa*, *so với khoảng khóa*, *thu hẹp đoạn*). Chấp nhận được, vì hai lượt sau lặp đúng mẫu đó. |
| 7. Cài đặt | `s02-13` | Đạt. |
| 8. Đánh giá | `s02-14` … `s02-17` | (a) Tính đúng của phép tìm, thuật toán đơn giản hơn và được phép chèn dùng lại, đứng sau tính đúng của phép chèn và sau cận chiều cao. Dòng đầu mạch ghi "theo thứ tự của ghi chú", nhưng ghi chú xếp MĐ 12.18 trước ĐL 12.19, và MĐ 12.22 (chi phí chèn) đứng cuối, không gộp vào `s02-14`. (b) Tính đúng của TÌM-KHOẢNG (MĐ 12.18(a), vế sau) không có trên mặt trang. (c) Tốt nhất và xấu nhất: có cho phép chèn và truy vấn điểm ("mọi trường hợp"); ghi chú không có trường hợp trung bình nên không cần thêm. (d) Bộ nhớ: có 421 nút, thiếu tên "nút trong". |
| 9. Cải tiến | `s02-16` (câu Kết luận) | Đặt câu mở sang mạch 3 là đúng hướng. Nhưng câu lấy trường hợp đã đạt mục tiêu làm lý do, nên lối sang mạch 3 không thuyết phục. Câu nằm ở trang thứ ba từ cuối; sau nó là `s02-17`, `s02-18`. |
| 10. Bài tập | `s02-18` | Đạt. |

---

## Vấn đề còn lại và đề xuất (xếp theo ưu tiên)

### A. Sửa trước: chỗ sinh viên chưa kể lại được

**1. `s02-16` (và `s02-00`): sửa lối ra của mạch và đặt tên mục tiêu.**
- Đổi câu kết thành: "**Kết luận:** đệm rỗng vẫn đọc 5 khối, 20,5 ms, chưa đạt 10 ms; đọc 1 khối cần cấu trúc khác." Ô "8,2 ms < 10" đã nói trường hợp có bộ đệm, nên câu kết không cần lặp lại nó.
- Ô "8,2 ms $<10$" đổi thành "8,2 ms < 10 (mục tiêu)"; ô "20,5 ms < 36,9 < 44" thêm "> 10".
- `s02-00`: dòng dẫn mở bằng mục tiêu, ví dụ: "Quét `takes` mất 44 ms, mục tiêu 10 ms; B+-Tree dựng từ bốn tính chất của đĩa và tệp." Câu này khoảng 20 từ, dưới trần 25. Có câu này, sinh viên vào mạch đã biết đích đến.
- Tùy chọn, trực quan hơn: ghi chú diễn giả `s02-16` gọi lại hình bốn làn `takes-lookup-lanes-slide.svg` của `s01-04b` (44, 36,9, 20,5, 8,2 ms, vạch 10 ms). Nếu đặt bản thu nhỏ của hình lên trang này, thì phải chuyển hàng bộ nhớ xuống ghi chú diễn giả để về trần 30.

**2. `s02-07` và hình `s02-06`: lá là chỉ mục dày; định nghĩa $h_i$.**
- Thêm nhãn trên một lá của hình `s02-06`: "khóa + con trỏ bản ghi" (5 âm tiết, không tính số đếm), kèm mũi tên nhỏ từ "Katz" ra một ô "bản ghi".
- Đổi nhãn "mức 3" thành "$h_i=3$" cạnh một ngoặc dọc phủ đường gốc–lá, ghi "3 nút".
- Lợi ích: `s02-07` không phải thêm chữ (trang đang ở trần 40), mà sinh viên trả lời được hai câu. Thứ nhất, "$P_i$ trả về là gì". Thứ hai, "vì sao cây theo `name` dùng được trên tệp xếp theo `ID`": lá có một mục cho mỗi khóa, khác chỉ mục thưa ở `s02-04`.
- Nếu cột "Tệp" ở `s02-17` giữ, câu "không phân cụm: thứ tự khác" sẽ có gốc từ đây.

**3. `s02-04`: số khối từng tầng.**
- Thêm nhãn "1 khối", "100 khối" cho hai tầng trên của `multilevel-index-slide.svg`.
- Dưới tầng đáy thêm "$10^6$ bản ghi", cạnh ngoặc thêm "100 mục / khối".
- Ba nhãn ngắn này đủ để sinh viên tự kể "10 000 chia 100 thành 100, chia 100 nữa thành 1, nên 3 mức". Đây cũng là bản hình của Đ 12.12.

**4. `s02-17`: tách dòng `takes` khỏi dòng ví dụ.** Dòng hiển thị hiện gộp hai ví dụ có hai giá trị $h_i$ khác nhau. Đề xuất:
- Dòng 1 giữ: $[\text{El Said},\text{Kim}]$: $3_a+1_c+1_d=5\le6$.
- Dòng 2 mới: $\texttt{takes},\ \text{không phân cụm}\colon\ (\underbrace{4}_{h_i}+\underbrace{m}_{\text{bản ghi rời}})\cdot4{,}1\le\underbrace{44}_{\text{quét}}\iff m\le6$.
- Bỏ dòng chữ "Ví dụ El Said–Kim: đếm 5 nút, cận 6 nút." vì nó lặp dòng hiển thị; số từ được giải phóng đủ cho ngoặc của dòng 2.
- Dòng 2 là cầu sang ô phải của `s06-01`, nên cần đọc được ngay tại đây.

**5. `s02-16`: nối hàng bộ nhớ với hàng bộ đệm.**
- Đổi nhãn hàng "bộ nhớ, $h_i=4$" thành "nút trong, $h_i=4$"; ô `takes` ghi "421: vừa bộ đệm".
- Ghi đầu cột "`takes`, $n=20$ (giả định)". Không ghi thì sinh viên sẽ hỏi vì sao không phải 100 như ở `s02-04`.

### B. Bổ sung để mạch dẫn dắt liền hơn và trực quan hơn

**1. `s02-09`: cho thấy bất biến của phép tìm ngay trên hình.** Ở lượt 1, tô nền nhạt cả cây con trái của gốc, nhãn "Katz, nếu có". Ở lượt 2, tô đậm hơn chỉ lá [Gold, Katz, Kim]. Cách này chỉ thêm lớp, nên không trái quy tắc fragment. Sinh viên thấy vùng chứa Katz thu dần, giống ngoặc $[lo,hi]$ ở `s02-03`. Tới `s02-16`, dòng "Bất biến:" chỉ còn gọi tên điều đã thấy. Nên sửa luôn chữ thành "$v$ có thì thuộc cây con gốc $C$".
   - Tùy chọn: thêm lượt 8 dùng phản ví dụ của ghi chú. Hình nhỏ cạnh nút [Einstein | Gold] đổi chỗ $P_2$, $P_3$; đường tìm Katz dừng ở lá [Einstein, El Said]; nhãn "hỏng khoảng: sai". Lượt này cho thấy vì sao CHỌN-CON cần tính chất khoảng. Hiện ý này chỉ có ở ghi chú diễn giả `s02-07`, mà ghi chú diễn giả không đến tay người rà.

**2. `s02-17`: một dòng tính đúng của TÌM-KHOẢNG.** "**Bất biến:** lá trước lá đầu chỉ có khóa < $lb$; chuỗi lá tăng, nên dừng ở khóa đầu tiên > $ub$ là đủ." Trước đó cần chốt trần của trang; xem C1.

**3. `s02-10`: dòng ứng dụng (B7 cũ).** "Hệ quản trị tạo B+-Tree trên khóa chính; mỗi lần chèn, tra trước để kiểm trùng." Câu này vừa là bước 3 của NT-DSFA-14 trong mạch, vừa giải thích giả thiết "$v$ chưa có". Để vừa trần 40, rút câu ý tưởng thành "Tách nút (node split): nút đầy thì tách đôi, đưa một khóa lên cha; chỉ gốc tách làm cây cao thêm."

**4. `s02-14`: nối bảng với lượt chạy tay.**
- Trong cột "Lamport ghi", ghi kèm số lượt của `s02-12`: "2 (③)", "2 (⑤)", "1 (⑥)". Ký hiệu trong ô không tính số đếm.
- Ô "Chia, $n=4$" của hàng CHÈN-VÀO-CHA đang chứa khoảng $[K_{j-1},K')$, không phải một phép chia. Nên để trống ô đó và chuyển hai khoảng sang cột "Giữ": "khoảng: $[K_{j-1},K')$, $[K',K_j)$".
- Dòng "Chi phí:" thêm "Lamport đọc 3".

**5. `s02-07`: cho kiểm điều kiện mà không lật trang.** Trong ô cột $n=4$, thêm giá trị thật của cây `s02-06` cạnh khoảng cho phép, ví dụ "2–3; cây: 3, 2, 3, 2, 2 ✓" và "2–4; cây: 3, 2 ✓". Số trong ô không tính số đếm.

**6. `s02-15`: cây $h_i=2$.** Cây này không có mức trong. Hình nên ghi "(2) = 1" dưới cây đó, hoặc chỉ vẽ ngoặc (2) trên cây $h_i$ = 3 và 4. Không làm vậy, sinh viên sẽ đi tìm một mức không tồn tại.
   - Tùy chọn: thêm vế cuối vào dòng chứng minh, "$\Rightarrow h_i-1<\log_{\lceil n/2\rceil}N$". Công thức hiển thị không tính số đếm.

**7. `s02-12`: giảm tải cây ở lớp 0.** Cây có sáu lá ba tên trong 60% bề ngang. Hai lá [Mozart, Singh], [Srinivasan, Wu] không đổi trong cả phép chèn. Vẽ chúng nhỏ và xám, nhãn "không đổi", để dành chỗ cho bốn lá bên trái ở cỡ chữ ≥ 16 px.

### C. Nhất quán trong storyboard

1. **Số đếm mâu thuẫn trong các trường "Số đếm":**
   - `s02-08`: "sau khoảng 39" nhưng "đếm lại v3 ra 42".
   - `s02-10`: "sau khoảng 39" nhưng "đếm lại v3 ra 41". Cả hai trang có trần 40.
   - `s02-17` ghi "trang không có bảng nên giữ trần 40", ngay trước "(bảng chi phí, trần 60)", trong khi trang có bảng `Chỉ mục | Tệp | Lấy bản ghi`.
   - Cần chốt một con số và một trần cho mỗi trang, để người dựng deck không phải đoán.
2. **Dòng đầu mạch** nói đánh giá đi "theo thứ tự của ghi chú". Thứ tự trên deck (12.17 + 12.22 → 12.19 → 12.18) khác ghi chú (12.17 → 12.18 → 12.19 → 12.22). Nên ghi đúng lý do: cận chiều cao đứng trước chi phí vì chi phí dùng $h_i\le4$.
3. **`s02-01` mục "Sản phẩm"** ghi tỉ số $1\,640/44\approx37$, trong khi tiêu đề nói "41 lần". Hai số đo hai thứ khác nhau: 37 là tỉ số thời gian, 41 là tỉ số giá một lần đọc rời so với một lần truyền. Mặt trang có đủ cả hai, nhưng ghi chú diễn giả nên nói rõ hai số khác nhau ở đâu.

---

## Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 9 |

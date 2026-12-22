# Nhận xét của Claude CLI (thay Codex): mạch 2 "Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `270c7c2` cộng thay đổi chưa commit; 20 trang (lec12-s02-00, lec12-s02-01, lec12-s02-02, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07, lec12-s02-08, lec12-s02-09, lec12-s02-10, lec12-s02-11, lec12-s02-12, lec12-s02-13, lec12-s02-14, lec12-s02-15, lec12-s02-16, lec12-s02-17, lec12-s02-17b, lec12-s02-18).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-gd3-2026-12-22-vong5.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tìm bản ghi theo khóa trên đĩa và B+-Tree" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 20 trang của phần này, đúng thứ tự trình chiếu (lec12-s02-00, lec12-s02-01, lec12-s02-02, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07, lec12-s02-08, lec12-s02-09, lec12-s02-10, lec12-s02-11, lec12-s02-12, lec12-s02-13, lec12-s02-14, lec12-s02-15, lec12-s02-16, lec12-s02-17, lec12-s02-17b, lec12-s02-18), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s02-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: Mạch 2 "Tìm bản ghi theo khóa trên đĩa và B+-Tree" (lec12-s02-00 … lec12-s02-18, 20 trang)

## Tóm tắt

Tôi so ảnh chụp và `mach.md` hiện tại với từng đề xuất trong `nhan-xet-truoc.md`. Gần như không đề xuất nào được thực hiện. Chỉ trang lec12-s02-17 có thay đổi, và thay đổi này vừa được vừa mất:

- **Được:** bảng nay có cột "Tệp" (phân cụm: "xếp theo khóa"; không phân cụm: "không xếp"), và $b$ được chú "b khối liền". Nhãn (2) thêm chữ "m khóa khớp".
- **Mất:** nhãn "không phân cụm, một lá" của bản trước đã bị bỏ. Đó là giả thiết duy nhất khiến dòng $(4+m)\cdot4{,}1\le44\iff m\le6$ khớp với công thức đọc tối đa ngay phía trên. Bỏ giả thiết đi thì hai dòng trên cùng một trang mâu thuẫn nhau (xem Góp ý 2). Mạch 6 (s06-01, s06-02) vẫn trích lại "không phân cụm, một lá: $m\le6$", nên sinh viên sẽ gặp một giả thiết mà mạch 2 không còn nêu.

Các trang còn lại (s02-00, 02, 03, 04, 06, 07, 10, 12, 13, 14, 15, 16, 17b) giống hệt bản mà nhận xét trước đã mô tả. Vì vậy các chỗ "không rút ra được từ trang chiếu" vẫn còn nguyên ở lec12-s02-04, lec12-s02-15, lec12-s02-16, lec12-s02-17 và lec12-s02-17b.

Khung của mạch vẫn tốt:
- bốn tính chất ghép thành B+-Tree;
- mã giả có hàm con đặt tên, CHÈN-VÀO-CHA gọi lại chính nó;
- ví dụ chạy tay hiện dần đặt ngay sau mã giả;
- chứng minh cận chiều cao có hình 4 → 8 → 16 khóa;
- trang cải tiến khép mạch ở 8,2 ms.

Các chỗ còn thiếu đều nhỏ, phần lớn sửa được bằng một dòng chữ hoặc một hình. Dưới đây tôi viết sẵn câu chữ có thể dán thẳng vào trang.

---

## Kể lại như sinh viên

*Tôi chỉ đọc ảnh và chữ trên 20 trang. Từ mạch 1, tôi đã biết:*
- *$t_S=4$ ms, $t_T=0{,}1$ ms; tìm nhị phân trên $s$ phần tử tốn tối đa $\lfloor\log_2 s\rfloor+1$ lần so (s01-02);*
- *`takes` có 10 000 bản ghi, 25 bản ghi một khối, 400 khối, xếp theo khóa chính;*
- *mục tiêu 10 ms mỗi truy vấn; bộ đệm giữ khối vừa đọc (s01-04b);*
- *bốn làn 44 / 36,9 / 20,5 / 8,2 ms, trong đó làn B+-Tree có nhãn "1: gốc … 4: lá, 5: bản ghi" (s01-04b);*
- *ví dụ 76766 trên bảng giảng viên 4 khối: quét 4,4 ms, nhị phân 12,3 ms (s01-08).*

### 1. Ý đồ của phần này

Bảng `takes` nằm trên đĩa và vẫn nhận thêm bản ghi. Ta cần tìm theo một khóa hoặc một khoảng khóa trong 10 ms. Tìm nhị phân mất 36,9 ms vì mỗi bước là một lần đọc rời 4,1 ms.

Phần này rút ra bốn tính chất: định vị đắt; tệp xếp theo khóa; một khối chứa nhiều mục; chèn làm lệch thứ tự. Bốn tính chất ghép thành B+-Tree. Sau đó lần lượt có: tìm điểm và tìm khoảng; chèn có tách nút; tính đúng; cận chiều cao; chi phí. Cuối cùng là giữ nút trong ở bộ đệm, còn 2 lần đọc, 8,2 ms.

Tôi kể lại được trọn hướng đi. Chỗ hẫng duy nhất ở mức ý đồ: lec12-s02-03 không nói 36,9 ms vẫn trên 10 ms, nên lý do chuyển sang tính chất 3 chỉ đoán được qua tiêu đề lec12-s02-04.

### 2. Các phương pháp

**QUÉT (lec12-s02-02)**
- *Ý tưởng:* trang không có câu ý tưởng riêng. Câu "Một lần so loại cả một phía" thuộc về tìm nhị phân. Tôi tự suy ra: định vị một lần, rồi đọc liền mọi khối.
- *Từng bước:* định vị tới khối 1; đọc lần lượt từng khối, xuất bản ghi thỏa; tìm theo khóa chính thì dừng khi đã thấy.
- *Vì sao giải được:* chỉ một lần định vị (tính chất 1).
- *Khác gì:* là mốc 44 ms (xấu nhất). Trường hợp trung bình (khóa chính, khoảng $b_r/2$ khối) không có trên trang.

**TÌM-NHỊ-PHÂN-KHỐI (lec12-s02-02, lec12-s02-03)**
- *Ý tưởng:* đọc khối giữa, so $v$ với khoảng khóa của khối đó, bỏ nửa không chứa $v$.
- *Từng bước:* giữ đoạn khối [lo, hi]. Mỗi vòng định vị và đọc khối giữa. $v$ nằm trong khoảng của khối thì tìm trong khối rồi xong. $v$ nhỏ hơn khóa nhỏ nhất thì kéo hi xuống, ngược lại đẩy lo lên.
- *Ví dụ 76766:* ba ngoặc co dần và ba vòng ①②③ cho tôi kể lại trọn. Bất biến hiện ở lượt bấm 4.
- *Khác QUÉT:* đọc ít khối hơn, nhưng khối nào cũng tốn một lần định vị. Với 4 khối thì thua, với 400 khối thì thắng.

**Chỉ mục thưa, chỉ mục nhiều mức (lec12-s02-04)**
- *Ý tưởng:* mỗi lần đọc một khối chỉ mục, ta chọn một trong 100 nhánh thay vì một trong 2.
- *Từng bước:* trong khối chỉ mục, lấy mục có khóa lớn nhất ≤ $v$, rồi đi xuống khối nó trỏ tới. Ví dụ 58583 đi theo (45565, 3) tới khối 3.
- *Vì sao giải được:* 3 lần đọc thay cho 14.
- **Không rút ra được từ trang chiếu (lec12-s02-04):**
  - vì sao mức đáy của hình trái là chỉ mục **dày**, trong khi hình phải là chỉ mục thưa;
  - vì sao đổi sang tệp $10^6$ bản ghi thay cho `takes`, và với `takes` thì tốn bao nhiêu;
  - vì sao trang này ghi "12,3 ms, chưa kể khối dữ liệu", trong khi s02-09 và s02-16 đều cộng khối bản ghi.

**Khối tràn (lec12-s02-05)**
- Kể lại được trọn: khối 2 đầy nên 32222 sang khối tràn ở cuối tệp; tìm nhị phân báo "không có" ở khối 2, phải theo con trỏ, mất thêm 4,1 ms.
- **Không rút ra được từ trang chiếu (lec12-s02-05):** "sắp lại" tệp tốn bao nhiêu. Thiếu con số này thì sau này tôi không so được với giá của tách nút.

**B+-Tree: TÌM-LÁ, CHỌN-CON, TÌM (lec12-s02-06 … lec12-s02-09)**
- *Ý tưởng:* mỗi nút là một khối, có tới $n$ con. Nút trong hoạt động như chỉ mục thưa. Lá giữ mọi khóa và nối với nhau. Nút đầy thì tách đôi. Bốn huy hiệu ①–④ nối từng quyết định với từng tính chất; trang này rất tốt.
- *Từng bước:* từ gốc, ở mỗi nút trong chọn con có khoảng chứa $v$, đọc con đó, ghi nó vào "đường". Tới lá thì tìm khóa bằng $v$ và trả con trỏ bản ghi.
- *Ví dụ Katz:* < Mozart, rồi ≥ Gold, rồi trả P₂; 4 lần đọc, 16,4 ms.
- *Khác chỉ mục nhiều mức:* tách nút thay cho khối tràn; lá nối nhau nên tìm khoảng được.
- *Mờ:* "bậc $n$" chỉ hiểu ngầm qua "nút tới $n$ con" (lec12-s02-06, lec12-s02-07). Vì sao định nghĩa đòi $n\ge3$ thì không rút ra được từ trang chiếu (lec12-s02-07).

**TÌM-KHOẢNG (lec12-s02-08, lec12-s02-09)**
- *Ý tưởng:* đi xuống lá chứa lb, rồi đi ngang dọc chuỗi lá.
- *Từng bước:* quét khóa của lá theo thứ tự tăng, xuất khóa ≥ lb, dừng ở khóa đầu tiên > ub; hết lá thì sang lá kế.
- *Ví dụ [El Said, Kim]:* kể lại được theo các bước a–d.
- *Khác TÌM:* chỉ đi từ gốc xuống một lần; sau đó đi ngang.

**CHÈN, CHÈN-VÀO-CHA, TÁCH-LÁ, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI (lec12-s02-10 … lec12-s02-12)**
- *Ý tưởng:* đặt khóa vào lá. Nút nào thừa một mục thì tách đôi và đưa một khóa lên cha, lặp lại dọc đường đi lên.
- *Từng bước:*
  - tìm lá và nhớ đường đi;
  - lá còn chỗ thì ghi rồi dừng;
  - lá thừa thì tách: khóa đầu lá mới được **chép** lên cha;
  - cha thừa con trỏ thì tách tại $K_t$, $K_t$ **chuyển** lên;
  - nút vừa tách là gốc thì tạo gốc mới.
- *Hình hai sơ đồ (lec12-s02-11):* thấy ngay khác biệt giữa chép và chuyển.
- *Ví dụ Lamport:* kể lại được từng hàng; đáp án Gold.
- **Chỗ hẫng (lec12-s02-12):** số 7 trong "ghi 5 nút ≤ 7" chỉ hiểu được sau khi đọc lec12-s02-14.

**ĐỌC-NÚT, đệm nút trong (lec12-s02-17b)**
- *Ý tưởng:* nút trong ít, vừa bộ đệm, nên chỉ còn phải đọc lá và khối bản ghi.
- *Từng bước:* nút đã ở bộ đệm thì trả ngay; chưa có thì đọc từ đĩa, và giữ lại nếu là nút trong.
- *Vì sao giải được:* hai làn cùng tỉ lệ cho thấy 5 ô còn 2 ô, nằm trái vạch 10 ms.
- *Khác bản trước:* thuật toán tìm không đổi; chỉ đổi chỗ lấy nút.
- **Không rút ra được từ trang chiếu (lec12-s02-16, lec12-s02-17b):**
  - **vì sao $n=20$** ("giả định"), trong khi lec12-s02-06 ghi "thực tế n ≈ 100" và lec12-s02-04 dùng 100 mục mỗi khối;
  - **10 và 100 trong "1 + 10 + 100" ở đâu ra.** Với $n=20$, tôi sẽ nhân số con tối đa và được 1 + 20 + 400;
  - vì sao chỉ giữ nút trong, mà không giữ lá hay cả bảng;
  - truy vấn đầu tiên, khi đệm còn rỗng, tốn bao nhiêu;
  - khi CHÈN tách một nút trong thì bản trong bộ đệm được xử lý thế nào.

### 3. Các công thức chính

| Trang | Công thức | Kể lại bằng lời | Thiếu |
|---|---|---|---|
| s02-01 | $400\cdot0{,}1+1\cdot4=44$; $400\cdot0{,}1+400\cdot4=1\,640$; $t_S+t_T=41\,t_T$ | Truyền 400 khối mất 40 ms, cộng 1 hoặc 400 lần định vị 4 ms. Màu của số khớp màu của thanh. | Đủ. |
| s02-02 | $t_S+b_r t_T$ | Một lần định vị, cộng truyền mọi khối. | Thiếu trường hợp trung bình. |
| s02-03 | $(\lfloor\log_2b_r\rfloor+1)(t_S+t_T)$ | (1) số vòng chia đôi nhân (2) giá một lần đọc rời. | 4,4 không được chú là "quét 4 khối"; không có câu "36,9 > 10". |
| s02-04 | $\lceil\log_{100}10^6\rceil=3$; $14\cdot4{,}1=57{,}4>12{,}3$ | Mỗi mức chia 100 nhánh, nên 3 mức; nhị phân trên 10 000 khối chỉ mục dày cần 14 lần đọc. | Vì sao mức đáy dày; con số cho `takes`: **không rút ra được (lec12-s02-04)**. |
| s02-07 | $\lceil(n-1)/2\rceil..n-1$ khóa; $\lceil n/2\rceil..n$ con | Nút khác gốc đầy ít nhất một nửa; cột "$n=4$" kiểm trên cây thật. | Vì sao $n\ge3$: **không rút ra được (lec12-s02-07)**. |
| s02-09 | $4\cdot4{,}1=16{,}4$; $m=4$ | 3 nút cộng 1 khối bản ghi; 4 tên khớp. | Đủ. |
| s02-12 | $t=\lceil5/2\rceil=3$; $5=2+2+1\le7$ | Nút tạm 5 con giữ lại 3 con; ghi 2 lá, 2 nút trong, 1 gốc. | Số 7 chỉ hiểu được sau s02-14. |
| s02-14 | $\lfloor n/2\rfloor\ge\lceil(n-1)/2\rceil$; $\lfloor(n+1)/2\rfloor\ge\lceil n/2\rceil$; ghi 1 tới $2h_i+1$ | Nửa nhỏ hơn sau khi tách vẫn đạt độ đầy tối thiểu; mỗi mức tách ghi 2 nút, gốc mới ghi 1. | Không có số lần đọc khi chèn, không ra ms. |
| s02-15 | $N\ge2\cdot\lceil n/2\rceil^{h_i-2}\cdot\lceil(n-1)/2\rceil>\lceil n/2\rceil^{h_i-1}$ | (1) gốc ít nhất 2 con; (2) mỗi mức nút trong nhân ít nhất ⌈n/2⌉; (3) mỗi lá ít nhất ⌈(n−1)/2⌉ khóa. Hình 4 → 8 → 16 khớp từng thừa số; có bước lấy log. | Dòng "$n=3$: … ⇒ $n\ge4$" chỉ cho thấy bất đẳng thức chặt hỏng, không cho thấy định lý **sai** với $n=3$. Không nói công thức chỉ dùng khi $h_i\ge2$. |
| s02-16 | $(h_i+1)(t_S+t_T)$; $\le1+10+100$ | Mỗi mức đọc một nút, cộng một khối bản ghi. | $n=20$ và hai số 10, 100: **không rút ra được (lec12-s02-16)**. |
| s02-17 | $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ | (1) gốc tới lá đầu; (2) các lá giữa; (3) lá cuối. Ví dụ 3 + 1 + 1 = 5 ≤ 6. | Vì sao (2) chia cho ⌈(n−1)/2⌉ (mỗi lá giữa toàn khóa khớp, đầy ít nhất nửa): **không rút ra được (lec12-s02-17)**. |
| s02-17 | $(4+m)\cdot4{,}1\le44\iff m\le6$ | 4 nút từ gốc tới lá, cộng $m$ lần đọc rời bản ghi, so với quét 44 ms. | Vì sao chỉ có 4 nút, trong khi công thức ngay trên cho 5 nút ($4+\lfloor m/10\rfloor+1$); chỉ mục trên thuộc tính nào; $m\ge7$ thì làm gì: **không rút ra được (lec12-s02-17)**. |
| s02-17b | 2 khối thay 5 (8,2 so với 20,5 ms) | Đệm 3 mức trên thì chỉ đọc lá và bản ghi. | Không có công thức $2(t_S+t_T)$, không có bộ nhớ, không có truy vấn đầu tiên. |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất trước (ưu tiên) | Trang | Hiện trạng | Đánh giá |
|---|---|---|---|
| (1) Lý do $n=20$; cách đếm 1 + 10 + 100 | s02-16 | Vẫn "(giả định)" và "≤ 1 + 10 + 100" trơn | **Chưa.** |
| (1) Trang cải tiến: công thức, lần đầu, bộ nhớ, CHÈN, hiện dần | s02-17b | Không đổi | **Chưa.** |
| (2) Định nghĩa $b$ | s02-17 | Thêm "b khối liền" | **Một phần.** Chưa nói $b$ là số khối chứa $m$ bản ghi khớp. |
| (2) Câu đầy đủ cho "không phân cụm" | s02-17 | Thay "một lá" bằng cột Tệp "không xếp" | **Một phần, kèm lỗi mới:** mất giả thiết "một lá", nên dòng $(4+m)$ không còn khớp với công thức trên. |
| (2) "$m\ge7$ thì quét"; hình chuỗi lá | s02-17 | Không có | **Chưa.** |
| (3) Lý do mức đáy dày; "16,4 ms"; dòng cho `takes` | s02-04 | Không đổi | **Chưa.** |
| (4) "≤ 2·3 + 1"; chạy tay Adams | s02-12 | Không đổi (chỉ có nhãn "Adams: tách lá" ở lượt đầu) | **Chưa.** |
| (4) Hình "thẻ thừa đi lên"; tính đúng TÌM-KHOẢNG; chi phí chèn ra ms; trung bình; bộ nhớ | s02-14 | Không đổi | **Chưa.** |
| (5) Phản ví dụ $n=3$; hiện dần | s02-15 | Không đổi | **Chưa.** |
| (6) Hình giải phẫu nút | s02-07 | Nửa trên vẫn trống | **Chưa.** |
| (6) Mã mẫu, cột "dễ sai" | s02-13 | Vẫn 5 dòng | **Chưa.** |
| (7) Câu chuyển ý; "4,4 (quét 4 khối)" | s02-03 | Không đổi | **Chưa.** |
| (7) Ý tưởng QUÉT; trường hợp trung bình | s02-02 | Không đổi | **Chưa.** |
| (7) Dòng ứng dụng; giải thích hai số $n$ | s02-06 | Không đổi | **Chưa.** |
| (7) Bất biến hiện dần trên hình | s02-09 | Không đổi | **Chưa.** |
| (7) "lá thừa ($n$ khóa)" | s02-10 | Vẫn "lá đầy" | **Chưa.** |
| (7) Tiêu đề phụ nhắc 8,2 ms | s02-00 | Vẫn "tiến tới 10 ms" | **Chưa.** |

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Vị trí | Lệch |
|---|---|---|
| Bài toán | s01-06; s02-00 nhắc 36,9 ms → 10 ms | Nhẹ: s02-00 không nêu ba yêu cầu (một khóa, khoảng, chèn), và không báo trước đích 8,2 ms. |
| Ví dụ | s01-07/08, dùng lại ở s02-03 | Ổn. |
| Ứng dụng thực tế | chỉ có ở s01-10 | **Lệch:** mạch 2 không có câu nào về vai trò của B+-Tree trong hệ CSDL (chỉ mục mặc định cho khóa chính, truy vấn BETWEEN và ORDER BY). |
| Tính chất (có chứng minh) | s02-01 … s02-05 | Đúng chỗ, có số liệu. Lệch nhỏ: s02-04 đổi sang tệp $10^6$ bản ghi mà không quay lại `takes`; s02-03 thiếu câu chuyển sang tính chất 3; s02-05 không ra giá "sắp lại". |
| Thuật toán phụ, vòng rút gọn | QUÉT, TÌM-NHỊ-PHÂN-KHỐI (s02-02/03); chỉ mục nhiều mức (s02-04) | QUÉT thiếu câu ý tưởng. Chỉ mục nhiều mức có ý tưởng và độ phức tạp nhưng không có mã giả; CHỌN-CON ở s02-08 bao hàm nó nhưng đến muộn. Chấp nhận được nếu s02-08 nói "CHỌN-CON chính là bước tra ở s02-04". |
| Ý tưởng | s02-06 | Tốt (bốn huy hiệu). |
| Định nghĩa | s02-07 | Đúng chỗ, nhưng chỉ có chữ và chưa định nghĩa rõ "bậc". |
| Mã giả, ví dụ ngay sau, hiện dần | TÌM s02-08 → s02-09; CHÈN s02-10/11 → s02-12 | **Đúng.** Hàm con có tên; CHÈN-VÀO-CHA gọi lại chính nó. |
| Cài đặt | s02-13 | Đúng chỗ nhưng mỏng: không có mã, không có điểm dễ sai. Mạch 3 (s03-08) và mạch 4 (s04-04) đều có mã, nên mạch chính của bài lại là mạch duy nhất không có mã. |
| Đánh giá | s02-14 … s02-17 | **Lệch:** (a) không có tính đúng TÌM-KHOẢNG; (b) chèn chỉ có số lần ghi, không có số lần đọc, không ra ms; (c) không có bộ nhớ (độ đầy ≥ 50 %), trong khi bài tập s02-18 lại hỏi đúng về độ đầy; (d) không có trường hợp trung bình cho chèn; (e) s02-17 có mâu thuẫn $(4+m)$ so với công thức ngay trên. |
| Cải tiến | s02-17b | Đúng chỗ, có ý tưởng, mã giả và số đo. Thiếu "độ phức tạp" dạng công thức, bộ nhớ, và lần đầu khi đệm rỗng. |
| Hiện dần theo lượt bấm | s02-03, s02-09, s02-12 | Lệch: s02-04, s02-15, s02-17, s02-17b hiện cùng lúc. s02-15 (cây 4 → 8 → 16) và s02-17b (hai làn) là hai trang rất hợp để hiện dần. |
| Bài tập cuối mạch | s02-18 | Đúng chỗ. Nên thêm một dòng nhắc TÁCH-LÁ (s02-11) và độ đầy (s02-14). |

---

## Góp ý theo trang

Vòng trước có nhiều đề xuất lớn mà chưa đề xuất nào được làm. Vì vậy tôi xếp lại theo **chi phí sửa thấp nhất mà gỡ được nhiều chỗ "không rút ra được" nhất**, và viết sẵn câu chữ.

### 1. lec12-s02-16: hai dòng gỡ chỗ hổng lớn nhất (ưu tiên cao nhất, sửa bằng chữ)

Trang có khoảng trống một phần ba phía trên. Thêm hai dòng:

- **Lý do $n=20$:** "`takes`: khóa ghép (ID, course_id, sec_id, semester, year) dài, mỗi mục kèm con trỏ ⇒ khoảng 20 mục mỗi khối. Khóa ngắn như ID thì $n\approx100$ (s02-06)."
- **Cách ra 1 + 10 + 100, đếm từ dưới lên:** "lá ≥ ⌈19/2⌉ = 10 khóa ⇒ ≤ 1 000 lá; nút trong ≥ ⌈20/2⌉ = 10 con ⇒ mức 3 ≤ 100, mức 2 ≤ 10, gốc 1. Số nút bị chặn bởi số lá, không phải bởi $n$: nhân 1 + 20 + 400 là sai chiều."

**Hình đề xuất (đặt vào khoảng trống, hoặc ở s02-17b):** một "kim tự tháp" bốn tầng nằm ngang.
- Số nút mỗi tầng: gốc 1 · mức 2 ≤ 10 · mức 3 ≤ 100 · lá ≤ 1 000; dưới cùng là "tệp 400 khối".
- Giữa các tầng ghi "÷ 10 (≥ ⌈n/2⌉ con)".
- Ba tầng trên nằm trong khung tím nét đứt "bộ đệm ≤ 111 khối", cùng màu với khung ở s02-17b.
- Bên phải mỗi tầng ghi tỉ lệ truy vấn đi qua một nút của tầng đó: gốc 100 %, mỗi nút mức 2 khoảng 10 %, mức 3 khoảng 1 %, mỗi lá khoảng 0,1 %.

Hình này trả lời luôn câu "vì sao chỉ giữ nút trong": một khối nút trong được dùng lại nhiều hơn một lá hàng trăm lần.

### 2. lec12-s02-17: sửa mâu thuẫn mới và nói rõ giả thiết

Công thức ngay trên trang cho số nút đọc tối đa là $h_i+\lfloor m/10\rfloor+1=4+0+1=5$ khi $m\le9$. Thế nhưng dòng `takes` lại chỉ dùng 4 nút. Nếu áp công thức đúng như trang ghi thì $(5+m)\cdot4{,}1\le44\iff m\le5$, không phải 6. Có hai cách sửa, chọn một:

- **Giữ $m\le6$ (khớp mạch 6):** ghi giả thiết ngay dưới dòng: "giả sử $m$ khóa khớp và khóa dừng cùng nằm trong lá đầu (một lá): $h_i=4$ nút + $m$ khối bản ghi". Như vậy "một lá" trở lại, và s06-01, s06-02 có chỗ dựa.
- **Hoặc viết trường hợp xấu nhất:** "(5 + m)·4,1 ≤ 44 ⟺ m ≤ 5; một lá: m ≤ 6", rồi sửa s06-02 theo.

Thêm các phần sau:
- **Thuộc tính của chỉ mục không phân cụm:** "ví dụ chỉ mục trên grade: $m$ bản ghi nằm rải rác, mỗi bản ghi một lần đọc rời". Thêm luôn "$m\ge7$ thì quét rẻ hơn", vì s06-01 và s06-02 dùng lại đúng ý này.
- **$b$ đầy đủ:** "$b$: số khối liền chứa $m$ bản ghi khớp; `takes`, 8 bản ghi một sinh viên: $b=1$".
- **Chú thích cho (2):** "mỗi lá giữa toàn khóa khớp, ít nhất ⌈(n−1)/2⌉ khóa".

**Hình chuỗi lá (hiện dần bốn lượt):**
1. đường từ gốc tới lá đầu, gắn nhãn (1);
2. các lá giữa tô đậm, gắn nhãn (2), ghi "≥ ⌈(n−1)/2⌉ khóa khớp mỗi lá";
3. lá cuối gắn nhãn (3), có khóa > ub bị gạch;
4. bên dưới là hai cách lấy bản ghi:
   - phân cụm: một mũi tên tới dải $b$ khối liền (một ô định vị xanh, $b$ lát cam);
   - không phân cụm: $m$ mũi tên tới $m$ khối rời ($m$ ô 4,1 ms).

### 3. lec12-s02-17b: đủ vòng rút gọn (ý tưởng, mã giả, độ phức tạp)

- Công thức: "có đệm: $2(t_S+t_T)=8{,}2$ ms, không phụ thuộc $h_i$; khóa vắng: 1 lần đọc".
- Lần đầu: "truy vấn đầu: 5 khối; đệm ấm dần; từ đó 2 khối". Có thể thêm làn thứ ba, mờ, nhãn "lần đầu".
- Bộ nhớ: "≤ 111 khối".
- Với CHÈN: "tách nút trong thì sửa bản trong bộ đệm rồi ghi xuống đĩa".
- Với khoảng không phân cụm: "(1 + m)·4,1 ≤ 44 ⟺ m ≤ 9 (so với m ≤ 6 khi đệm rỗng)".
- Hiện dần bốn lượt: mã ĐỌC-NÚT → hàng 5 ô → làn đệm rỗng → làn đệm 3 mức cùng vạch 10 ms và kết luận.

### 4. lec12-s02-04: nối với `takes`, cùng cách đếm

- Thêm lý do mức đáy dày: "tệp không xếp theo khóa này ⇒ mỗi bản ghi cần một mục". Nếu không muốn giải thích thì đổi mức đáy thành chỉ mục thưa trên tệp đã xếp.
- Đổi nhãn "12,3 ms, chưa kể khối dữ liệu" thành "3 mức + 1 khối dữ liệu = 16,4 ms", cho cùng cách đếm với s02-09 và s02-16.
- Thêm một dòng cho `takes`: "400 khối ⇒ chỉ mục thưa 4 khối + 1 gốc ⇒ 2 mức + 1 khối = 12,3 ms, nhưng hỏng khi chèn (s02-05)". Như vậy sinh viên hiểu ngay vì sao B+-Tree (20,5 ms) chậm hơn chỉ mục tĩnh: nó trả giá để chèn tại chỗ, rồi lấy lại bằng bộ đệm ở s02-17b.

### 5. lec12-s02-14 và lec12-s02-12: hoàn tất phần đánh giá chèn

- **s02-12:** đổi "ghi 5 nút ≤ 7" thành "ghi 5 nút ≤ 2·3 + 1 = 7 (khi cả gốc cũng tách, s02-14)".
- **s02-14:** dùng khoảng trống phía trên cho hình "thẻ thừa đi lên". Một cột ba mức ($h_i=3$):
  - lá "4 > 3" tách 2 | 2, ghi 2;
  - nút trong "5 > 4" tách 3 | 2, ghi 2;
  - gốc tách, ghi 2; gốc mới ghi 1;
  - tổng 7 = $2h_i+1$.

  Đặt cạnh trường hợp Lamport, dừng ở gốc: 2 + 2 + 1 = 5.
- Thêm ba dòng vào bảng:
  - *TÌM-KHOẢNG:* "mọi khóa ở lá, lá nối tăng ⇒ đi ngang từ lá của lb không bỏ sót; dừng ở khóa đầu > ub".
  - *Chi phí chèn (`takes`, $h_i=4$):* "đọc 4 nút; ghi 1 tới 9 nút; tốt nhất (4 + 1)·4,1 = 20,5 ms, xấu nhất (4 + 9)·4,1 = 53,3 ms; trung bình: sau mỗi lần tách, mỗi nửa còn khoảng n/2 chỗ trống, nên phần lớn lần chèn chỉ ghi 1 lá". So với "sắp lại tệp ≈ đọc và ghi 400 khối ≈ 88 ms", số này cũng nên ghi vào kết luận s02-05.
  - *Bộ nhớ:* "mỗi nút khác gốc đầy ≥ 50 % ⇒ ≤ 1 000 lá cho 10 000 khóa". Dòng này cũng chuẩn bị trực tiếp cho bài tập 12.2 ở s02-18.

### 6. lec12-s02-15: phản ví dụ $n=3$ và hiện dần

- Thay dòng $n=3$ bằng phản ví dụ có kết luận: "$n=3$: gốc 2 con, mỗi lá 1 khóa ⇒ $N=2$, $h_i=2>\lceil\log_22\rceil=1$: định lý sai, nên cần $n\ge4$". Thêm "$h_i=1$ (gốc là lá): hiển nhiên; công thức dưới dùng cho $h_i\ge2$". Như vậy sinh viên hiểu vì sao s02-07 cho $n\ge3$ mà định lý lại đòi $n\ge4$.
- Hiện dần: cây 4 → 8 → 16 khóa; rồi (1), (2), (3) lần lượt sáng lên trên cây $h_i=4$; rồi bất đẳng thức; bước log; số kiểm.

### 7. lec12-s02-07 và lec12-s02-13: dùng nửa trang đang trống

- **s02-07, hình giải phẫu nút ($n=4$):**
  - nút trong `P₁ | K₁ | P₂ | K₂ | P₃ | K₃ | P₄`, dưới mỗi $P_j$ ghi khoảng $[K_{j-1},K_j)$, hai đầu ghi $K_0=-\infty$, $K_p=+\infty$;
  - lá `K₁→bản ghi | K₂→bản ghi | K₃→bản ghi | Pₙ→lá kế`;
  - chú thích "bậc $n$ = số con trỏ tối đa của một nút". Mạch 7 (s07-01) đã dùng đúng câu này.
- **s02-13:** thêm 8–10 dòng mã `tach_la` hoặc `chen_vao_cha` theo khuôn s03-08 và s04-04, kèm cột "dễ sai":
  - nút tạm có $n$ khóa hoặc $n+1$ con trỏ, chỉ tồn tại trong bộ nhớ;
  - quên nối con trỏ lá kế khi tách;
  - chỉ số trong mã giả tính từ 1, trong Python tính từ 0;
  - khóa trùng thì ghép định danh bản ghi vào khóa;
  - có đệm thì sửa cả bản trong bộ đệm.

### 8. Sửa nhẹ, mỗi chỗ một dòng

- **lec12-s02-03:** thêm câu chuyển ý sau công thức: "36,9 > 10 ms: mỗi lần đọc mới loại một nửa; muốn ít lần đọc hơn, mỗi lần đọc phải loại nhiều hơn → tính chất 3". Ghi "4,4 (quét 4 khối, s01-08)".
- **lec12-s02-02:** thêm câu ý tưởng cho QUÉT ("một lần định vị, đọc liền mọi khối") và trường hợp trung bình khi tìm theo khóa chính ($\approx b_r/2$ khối).
- **lec12-s02-06:** thêm dòng ứng dụng: "chỉ mục mặc định của hệ CSDL cho khóa chính; phục vụ cả truy vấn điểm và khoảng (El Said tới Kim, s01-10)". Đổi "thực tế n ≈ 100" thành "n = 4 để vẽ; thực tế n ≈ 100 (khóa ngắn), 20 (khóa ghép của takes)".
- **lec12-s02-09:** biến khung "nếu có, Katz ở đây" thành bất biến hiện dần. Khung nét đứt thu nhỏ qua ba lượt: cả cây → cây con trái → lá Gold, Katz, Kim.
- **lec12-s02-10:** đổi "lá đầy thì tách đôi" thành "lá thừa ($n$ khóa) thì tách đôi", cho khớp với "chỉ nút đang xét thừa một mục" ở s02-14.
- **lec12-s02-00:** đổi tiêu đề phụ thành "… B+-Tree ghép bốn tính chất; giữ nút trong ở bộ đệm thì còn 8,2 ms", để mở và khép mạch bằng cùng một con số.
- **lec12-s02-18:** thêm "Gợi ý: TÁCH-LÁ (s02-11) giữ ⌈n/2⌉ khóa đầu; khóa mới luôn vào lá cuối".

---

## Ưu tiên sửa

1. lec12-s02-16: hai dòng "lý do $n=20$" và "đếm 1 + 10 + 100 từ dưới lên". Chỉ là chữ, nhưng gỡ được cả s02-15, s02-16 và s02-17b.
2. lec12-s02-17: khôi phục giả thiết "một lá" (hoặc sửa thành $m\le5$), nêu thuộc tính không phân cụm, thêm "$m\ge7$ thì quét"; sau đó thêm hình chuỗi lá.
3. lec12-s02-17b: công thức $2(t_S+t_T)$, lần đầu, bộ nhớ, CHÈN; hiện dần.
4. lec12-s02-04: nối với `takes`, cộng khối dữ liệu.
5. lec12-s02-14 và lec12-s02-12: chi phí chèn ra ms, bộ nhớ, tính đúng TÌM-KHOẢNG, "≤ 2·3 + 1".
6. lec12-s02-15: phản ví dụ $n=3$, hiện dần.
7. lec12-s02-07, lec12-s02-13: hình nút, mã mẫu.
8. Các sửa nhẹ ở mục 8, nhất là dòng ứng dụng (s02-06) và câu chuyển ý (s02-03).

## Chấm điểm

Mục Kể lại như sinh viên vẫn còn chỗ "không rút ra được từ trang chiếu" ở lec12-s02-04, lec12-s02-07, lec12-s02-16, lec12-s02-17 và lec12-s02-17b, nên ba tiêu chí có điều kiện chưa thể từ 9 trở lên. Vòng này gần như không đổi so với vòng trước. Thay đổi duy nhất ở lec12-s02-17 làm mất giả thiết "một lá", tạo mâu thuẫn giữa công thức và số kiểm ngay trên cùng trang, nên tiêu chí "Liên kết ví dụ–toán" giảm nửa điểm. Các tiêu chí khác giữ như vòng trước.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9,0 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |

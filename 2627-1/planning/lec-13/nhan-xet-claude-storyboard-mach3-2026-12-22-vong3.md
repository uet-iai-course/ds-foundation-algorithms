# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Khối đệm cho mỗi đoạn và chọn thay thế", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Khối đệm cho mỗi đoạn và chọn thay thế", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 3, Bài 13 (bản sau chỉnh sửa): Khối đệm cho mỗi đoạn và chọn thay thế

Trong báo cáo, `s03-xx` là viết tắt của `lec13-s03-xx`. P1–P11 là số hiệu đề xuất trong `nhan-xet-truoc.md`.

**Tóm tắt.** Bản này sửa đúng phần lớn các chỗ nhỏ:
- `s03-01`: nhãn "$b_b$" và "K: 24 → 4".
- `s03-02`: bỏ màu; dòng thay số có $p$ và $b=2\,000$; listing ghi rõ chỗ gọi ĐỌC-LÔ và dòng $K$ của SẮP-XẾP-NGOÀI.
- `s03-04`: đổi "vẫn" thành "cũng".
- `s03-05`: thêm câu đòn bẩy "Lô không bớt số đoạn; đoạn dài hơn $m$ thì bớt lượt."
- `s03-06`, `s03-07`: thêm dải ba ô H/E.
- `s03-08`: phát biểu bất biến; thêm hàng (c).
- `s03-09`: các trường đã khớp với mặt trang.

Năm lỗ hổng lớn vẫn còn:
1. Hình xe ủi tuyết không có chú giải nào nối hình với thuật toán (`s03-09`).
2. Sinh viên chưa biết vì sao $b_b=5$ thêm lượt mà vẫn nhanh nhất, còn $b_b=2$ thì chậm (`s03-04`).
3. Thừa số $(2p-1)$ không có nhãn (`s03-02`).
4. Ở `s03-08`, ô lý do của (b) không có lập luận, còn ô của (c) để trống.
5. Có một bước lùi: chi phí của CHỌN-THAY-THẾ bị chuyển xuống ghi chú diễn giả. Vòng rút gọn của cải tiến 2 vì vậy mất bước độ phức tạp trên mặt trang.

---

## Kể lại như sinh viên

*Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của `s03-00` … `s03-09`.*

### 1. Ý đồ của phần này

Ở mạch trước, sắp bảng đăng ký học với $M=25$ mất 1 848 ms, trong đó 1 728 ms là định vị (`s03-01`). Với $M=3$, TẠO-ĐOẠN cho 134 đoạn và cần 8 lượt (`s03-05`). Mạch này có hai cách sửa, đúng như câu dẫn ở `s03-00`:
- đọc theo lô khối liền nhau để bớt lần định vị, đưa thời gian xuống 1 288 ms với $b_b=5$;
- dùng chọn thay thế để đoạn dài hơn, nên ít đoạn hơn: đoạn trung bình dài $2M$, 67 đoạn, 7 lượt thay cho 8 (`s03-09`).

Tôi kể được đường đi này. Câu "Lô không bớt số đoạn" ở `s03-05` cho tôi biết vì sao cần cải tiến thứ hai. Còn hai chỗ hụt:
- **Vì sao đổi từ $M=25$ sang $M=3$?** Tôi đoán được là để xem trường hợp nhiều lượt. Nhưng trang không nói rằng với $M=3$ thì lô không dùng được ($\lfloor3/2\rfloor-1=0$). Không rút ra được từ trang chiếu (`s03-05`).
- **Hai cải tiến cùng tác động vào đâu?** Muốn biết, tôi phải tự ghép công thức $p=\lceil\log_K(b_r/M)\rceil$ ở `s03-02` với câu ở `s03-05`. Không trang nào đặt cạnh nhau hai ý "lô làm $K$ giảm" và "chọn thay thế làm số đoạn giảm" (`s03-05`).

### 2. Từng phương pháp

**a) Khối đệm $b_b$ (ĐỌC-LÔ, TRỘN-NHIỀU-ĐƯỜNG theo lô)**
- *Ý tưởng:* mỗi lần nạp đọc liền $b_b$ khối của một đoạn, nên một lần định vị phục vụ $b_b$ khối (`s03-01`).
- *Các bước* (`s03-02`):
  - ĐỌC-LÔ định vị một lần rồi đọc tối đa $b_b$ khối liền nhau.
  - TRỘN-NHIỀU-ĐƯỜNG gọi ĐỌC-LÔ cho mỗi đoạn lúc đầu, và gọi lại khi lô của một đoạn đã hết.
  - Khối ra gồm $b_b$ khối, đầy thì ghi liền một mạch.
  - SẮP-XẾP-NGOÀI giữ nguyên, chỉ đổi $K$.
  - Phần "…" thì tôi phải tự nhớ lại listing của mạch 2. Dòng "nếu lô của Lᵢ hết" không cho biết $L_i$ là đoạn nào. Muốn biết đó là đoạn của bản ghi vừa lấy, tôi phải nhớ phần bị "…" che. Với vòng rút gọn thì chấp nhận được, nhưng còn gượng.
- *Vì sao giải được vấn đề:* định vị chiếm 1 728 trong 1 848 ms, mà mỗi lô chỉ tốn một lần định vị.
- *Cái giá:* hình cho thấy "K: 24 → 4". Tôi suy được $K$ nhỏ thì $p$ có thể lớn, nhờ công thức $p$ ở `s03-02`. Nhưng không trang nào nói thẳng "lô lớn thì ít đường, có thể thêm lượt" ở bước ý tưởng (`s03-01`). Tôi chỉ chắc chắn khi tới `s03-04`.
- *Chỗ không giải thích được:* $b_b=2$ chậm vì thêm một lượt. $b_b=5$ cũng 2 lượt mà nhanh nhất. Biểu đồ cho tôi thấy phần định vị của $b_b=5$ thấp hơn, nhưng không cho quy tắc chung: khi nào thêm lượt vẫn có lợi. Không rút ra được từ trang chiếu (`s03-04`).
- *Khác cách trước:* trước đây mỗi đoạn có 1 khối đệm, bây giờ có $b_b$ khối.

**b) Chọn thay thế (CHỌN-THAY-THẾ)**
- *Ý tưởng:* heap giữ $m$ bản ghi, xuất bản ghi nhỏ nhất. Bản ghi đọc vào mà nhỏ hơn bản ghi vừa xuất thì để dành cho đoạn sau (`s03-05`). Vế "vì vậy đoạn có thể dài hơn $m$" phải ghép từ câu "đoạn dài hơn $m$ thì bớt lượt". Câu đó nói về hệ quả, không nói vì sao đoạn dài ra.
- *Các bước:* vun heap từ $m$ bản ghi đầu, rồi lặp lại:
  - lấy đỉnh, ghi vào đoạn, đọc bản ghi kế;
  - bản ghi không nhỏ hơn thì cho vào heap, nhỏ hơn thì cho vào $E$;
  - heap cạn thì đóng đoạn, vun heap từ $E$, mở đoạn mới.

  Listing và hai trang chạy tay đủ để tôi tự chạy lại. Câu "khóa là cặp (chữ cái, số)" giúp tôi so đúng e16 với d31. Dải ba ô H/E cho thấy heap và ngăn để dành dùng chung chỗ.
- *Vì sao giải được vấn đề:* đoạn 1 dài 6, gấp đôi $m=3$ (`s03-06`); 67 đoạn, 7 lượt (`s03-09`). Nhưng `s03-07` kết bằng "3 đoạn vẫn cần 2 lượt", nên ở trang đó tôi tưởng chọn thay thế không đem lại gì. Không trang nào nói 12 bản ghi là quá ít để thấy lợi (`s03-07`).
- *Khác TẠO-ĐOẠN về cách làm:* TẠO-ĐOẠN nạp đầy bộ nhớ, sắp rồi ghi cả mẻ. Chọn thay thế xuất một bản ghi, nạp một bản ghi, chạy liên tục. Không rút ra được từ trang chiếu (`s03-05`).
- *Chi phí:* chọn thay thế đọc, ghi bao nhiêu khối? Có đắt hơn TẠO-ĐOẠN không? Tốn bao nhiêu phép so? Không rút ra được từ trang chiếu (`s03-05` … `s03-09`). Bản trước có hàng này ở `s03-08`.
- *Tính đúng* (`s03-08`):
  - (a) Đọc được bất biến "H không nhỏ hơn bản ghi cuối" và hai bước giữ. Khi *mở đoạn mới*, bất biến được lập lại như thế nào thì không rút ra được.
  - (b) Tôi đọc được $\lvert H\rvert+\lvert E\rvert=m$, nhưng không biết vì sao điều đó cho đoạn dài ít nhất $m$. Không rút ra được từ trang chiếu (`s03-08`).
  - (c) Ô lý do để trống. Tôi tự suy được "đầu vào đã sắp thì không bao giờ để dành", nhưng trang không nói.
- *Ca tốt nhất, xấu nhất:* tốt nhất có phát biểu, chưa có lý do. Xấu nhất không có.

**c) Xe ủi tuyết (`s03-09`)**

Tôi thấy đường tròn, xe ủi, lớp tuyết hình nêm và ba nhãn "đoạn hiện tại", "để dành", "mỗi vòng: 2m". Tôi không biết:
- vòng tròn ứng với cái gì, tuyết rơi ứng với cái gì, xe đứng ở đâu;
- vì sao lớp tuyết hình nêm thì mỗi vòng dọn được $2m$.

"Việc của sinh viên" yêu cầu đúng điều này. Không rút ra được từ trang chiếu (`s03-09`).

### 3. Các công thức chính

| Công thức (trang) | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $K=\lfloor M/b_b\rfloor-1$ (`s03-01`) | Số lô vừa bộ nhớ, trừ một lô cho khối ra. $K$ là số đoạn trộn cùng lúc. Hình: 24 → 4. | Hệ quả "$K<D$ thì thêm lượt" (`s03-01`). |
| $p=\lceil\log_K(b_r/M)\rceil$ (`s03-02`) | $b_r/M$ là số đoạn ban đầu, mỗi lượt chia cho $K$. | — |
| MĐ 13.13: $S=2\lceil b_r/M\rceil+\lceil b_r/b_b\rceil(2p-1)$ (`s03-02`) | (1) định vị khi tạo đoạn, (2) số lô mỗi lượt, mỗi lô một lần định vị. | Vì sao (1) có hệ số 2 (đọc và ghi mỗi đoạn). Thừa số $(2p-1)$ đo gì: mỗi lô qua đĩa mấy lần (`s03-02`). |
| Dòng thay số $b=2\,000$; $200+1\,088$ (`s03-02`) | $1\,088=272\cdot4$; $200=2\,000\cdot0{,}1$, nếu nhớ $t_T$, $t_S$. | $2\,000$ từ đâu: công thức $b_r(2p+1)$ không có trên trang nào của mạch (`s03-02`). |
| Lời giải 2 768 ms (`s03-04`) | Thêm lượt nên chậm. | Thay vào MĐ 13.13 ra 632 lần định vị, tức 2 728 ms, chứ không phải 2 768. Nhãn "số đếm" không giải thích phần chênh, vì lô cuối của đoạn 25 khối ngắn hơn. Quy tắc khi nào thêm lượt vẫn lợi (`s03-04`). |
| $m=Mf_r$ (`s03-05`) | $M$ khối, mỗi khối $f_r$ bản ghi. | — |
| $\lvert H\rvert+\lvert E\rvert=m$ (`s03-08`) | Heap và ngăn để dành dùng chung $m$ chỗ (dải ba ô ở `s03-06`). | Chỉ đúng khi đầu vào còn bản ghi. Từ đó suy ra đoạn dài ít nhất $m$ như thế nào (`s03-08`). |
| $\lceil\log_23\rceil=2$ (`s03-07`) | Ba đoạn, trộn hai đường, hai lượt. | — |
| $2M$; 67 đoạn, 7 lượt; 6 000 so với 6 800 (`s03-09`) | $67\approx400/6$; $7=\lceil\log_267\rceil$ theo mẫu ở `s03-07`. | Hệ số 2. 6 000 và 6 800 từ đâu, vì thiếu $b_r(2p+1)$ (`s03-09`). |

**Kết luận phần kể lại.**
- Cách chạy của hai thuật toán: kể được.
- Ý đồ của mạch: kể được phần lớn.
- Chưa kể được:
  - quy tắc đánh đổi của lô (`s03-04`);
  - thừa số $(2p-1)$ và số 2 000 (`s03-02`);
  - chi phí của chọn thay thế;
  - lý do (b), (c) (`s03-08`);
  - hệ số 2 (`s03-09`).

---

## Đối chiếu với nhận xét lần trước

| Đề xuất | Trạng thái | Đánh giá |
|---|---|---|
| P1: bản đồ hai đòn bẩy | **Làm một phần** | Câu "Lô không bớt số đoạn; đoạn dài hơn $m$ thì bớt lượt" ở `s03-05` đúng hướng. Vẫn chưa có dòng nối hai cải tiến vào $p=\lceil\log_K D\rceil$. |
| P2: cái giá của lô ở `s03-01`; nhãn hình | **Làm một phần** | Nhãn "$b_b$" và "K: 24 → 4" đã sửa, tốt. Mặt trang vẫn chỉ có $K=4$. Chưa có "$K<D$ thì thêm lượt". |
| P3: nhãn mọi số hạng ở `s03-02` | **Làm một phần** | Thêm $p$ vào công thức và $b=2\,000$ vào dòng thay số; bỏ màu (đúng quy ước). $(2p-1)$ vẫn không nhãn. Câu "Trực quan." vẫn nửa ý. |
| P4: listing đầy đủ | **Làm một phần, chấp nhận được** | Từ "đổi hai chỗ" thành listing có đủ dòng đổi, có "…" và dòng SẮP-XẾP-NGOÀI. Phần "…" làm mất ngữ cảnh của $L_i$. Chưa có câu "$b_b=1$ cho lại thuật toán cũ". |
| P5: khớp số giữa biểu đồ và công thức; giải thích bằng tỉ số | **Làm một phần** | Sửa "vẫn" thành "cũng", tốt. Chưa có câu "lô cuối ngắn", vạch 1 848 ms hay hàng $(2p-1)/b_b$. Nghịch lý $b_b=2$ và $b_b=5$ còn nguyên. |
| P6: giới hạn trước listing chọn thay thế | **Làm khá** | Có câu đòn bẩy. Thiếu "$M=3$: lô không dùng được" và vế "nên đoạn dài hơn $m$" trong câu ý tưởng. |
| P7: kết luận ở `s03-06` | Đã làm (giữ) | Tốt. |
| P8: đóng bài toán ở `s03-09`; làm lại hình | **Làm một phần** | Mâu thuẫn trường "Quyết định" và "Sản phẩm" đã sửa. Hình xe ủi **vẫn chưa có chú giải ánh xạ**. Câu "Trực quan." lại bị dời xuống ghi chú diễn giả, nên hình phải tự mang trực giác mà hiện chưa mang được. |
| P9: cột lý do ở `s03-08` | **Làm một phần** | (a) có phát biểu bất biến, tốt. (b) vẫn chỉ có đẳng thức. (c) có hàng nhưng **ô trống**: một ô trống trên trang chiếu trông như lỗi. |
| P10: độ phức tạp của chọn thay thế | **Lùi** | Bản trước có hàng "chi phí"; bản này dời xuống ghi chú diễn giả. Vòng rút gọn mất bước "độ phức tạp" trên mặt trang. |
| P11: ca xấu nhất | Chưa làm (tùy chọn) | — |
| Chừa chỗ dự đoán ở fragment | Chưa làm | Xem đề xuất cách rẻ hơn ở `s03-06` bên dưới. |
| Ứng dụng thực tế (NX 13.17) | Chưa làm | Mạch 3 vẫn không nêu hệ thống thật nào. |
| Bài tập cuối mạch | Đã chốt: chỉ ở bảng về nhà | Đã ghi rõ ở trường "Quyết định" của `s03-09` và ở `storyboard-chung.md` mục 0, điểm 9. Câu dẫn đầu mạch còn ghi sai (xem bên dưới). |
| Hình đề xuất 2: dải $m$ ô chung cho H và E | **Đã làm** | Dải ba ô ở `s03-06`, `s03-07`. Còn thiếu trạng thái "ô trống" khi đầu vào hết (xem bên dưới). |
| Hình đề xuất 3: xe ủi hai tầng | Chưa làm | — |

---

## Mâu thuẫn còn lại trong storyboard

1. **Câu dẫn của mạch (dòng 3)** vẫn ghi "Bài tập 13.3 một dòng ở `s03-09`". Trường "Quyết định" của `s03-09` và `storyboard-chung.md` mục 0, điểm 9 ghi 13.3 chỉ ở bảng về nhà. Câu dẫn cũng ghi "tính đúng `s03-08`" mà không nói chi phí ở đâu.
2. **Dữ kiện kế thừa trỏ sai:** `s03-05` ghi "giới hạn $D$ (`s03-04`)", `s03-09` ghi "$M=3$, 8 lượt (`s03-04`)". Mặt trang `s03-04` không có $M=3$. Nên trỏ về `s03-05`, hoặc về trang chi phí của mạch 2.
3. **Mật độ listing ghi sai:**
   - `s03-02` ghi "cột phải 4 dòng", thực tế là 8 dòng. Bảng ở `storyboard-chung.md` mục 4 cũng ghi "(4)".
   - `s03-05` ghi "12 dòng", thực tế là 13 dòng (tính cả dòng SẮP-XẾP-NGOÀI). Cả hai vẫn ≤ 14.
4. **`s03-06`, mục "Mặt trang":** viết như thể cả hai câu cùng hiện ở lượt 6. Câu "Heap giữ $m=3$ bản ghi; khóa là cặp (chữ cái, số)" phải có sẵn từ đầu, vì sinh viên cần nó để so ngay từ lượt 1. Cần ghi rõ.
5. **Dải ba ô ở `s03-07`:** sau "hết đầu vào" (lớp 4–6), $\lvert H\rvert+\lvert E\rvert$ còn 2, 1, 0. Đặc tả chỉ có ô trắng "H" và ô xám "E", chưa có ô **trống**. Nếu vẽ ba ô luôn đầy là sai. Ô trống lại chính là minh họa cho điều kiện "khi đầu vào còn bản ghi" của MĐ 13.15(b).
6. **`s03-02`, giả thiết:** "đoạn chia hết cho $b_b$" nên viết "số khối mỗi đoạn chia hết cho $b_b$".

---

## Kiểm trình tự NT-DSFA-14

Cả hai cải tiến thuộc bước 9 và đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp. Bài toán, ví dụ, ứng dụng và tính chất kế thừa từ mạch 1–2.

| Bước | Cải tiến 1: lô $b_b$ | Cải tiến 2: chọn thay thế |
|---|---|---|
| Giới hạn mở cải tiến | `s03-01`: đạt. | `s03-05`: đạt một phần. Thiếu "$M=3$: lô không dùng được". |
| Ý tưởng | `s03-01`: **lệch một phần**, cái giá ($K$ giảm nên có thể thêm lượt) không có trên mặt trang. | `s03-05`: đạt. Chung trang với listing, chấp nhận cho vòng rút gọn. Thiếu vế "nên đoạn dài hơn $m$". |
| Mã giả có hàm con, gọi lại | `s03-02`: ĐỌC-LÔ có tên và hai chỗ gọi, đạt. Listing dạng hiệu với "…". | `s03-05`: đạt, gọi VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO. |
| Chạy tay ngay sau mã giả, hiện dần | Không có. Vòng rút gọn cho phép bỏ. | `s03-06`, `s03-07`: đạt, ngay sau listing, số khớp VD 13.8. Lệch nhỏ: chưa chừa khoảnh khắc dự đoán. |
| Cài đặt | Bỏ, đúng quyết định. | Bỏ, đúng quyết định. |
| Bất biến và cách giữ | Không cần. | `s03-08`: **lệch một phần**. Có bất biến và hai bước giữ, thiếu *mở đoạn mới*. (b) không có lý do. |
| Thời gian, bộ nhớ | `s03-02`: có số lần định vị. Số lần truyền chỉ là con số 2 000, không có công thức. | **Thiếu trên mặt trang** (bước lùi): $2b_r$ lần truyền như TẠO-ĐOẠN, $O(n_r\log m)$ phép so; bộ nhớ chỉ thấy qua dải ba ô. |
| Tốt nhất, xấu nhất, trung bình | Biểu đồ `s03-04`: đạt, nhưng thiếu quy tắc giải thích. | Trung bình $2M$ (`s03-09`): có phát biểu, không chứng minh (đã chốt), trực giác chưa đọc được. Tốt nhất: ô lý do trống. Xấu nhất: không có. |
| Ứng dụng thực tế | **Thiếu** (`tuplesort.c` đọc trước theo lô). | **Thiếu** (PostgreSQL 9.6–10, bỏ ở 11). |
| Bài tập cuối mạch | **Thiếu trên mặt trang.** | **Thiếu trên mặt trang.** 13.3 chỉ ở bảng về nhà, theo quyết định đã ghi. |

**Thứ tự trang** hợp lý: ý tưởng → mã giả và chi phí → câu hỏi → lời giải → giới hạn và ý tưởng 2 → listing → chạy tay → tính đúng → trung bình. Chỗ lệch nằm ở các bước bị bỏ: độ phức tạp của cải tiến 2, ứng dụng, bài tập. Thứ tự thì không lệch.

---

## Đề xuất theo trang

Công thức hiển thị không tính vào số đếm (mục 2), nên nhiều đề xuất dưới đây đặt số liệu vào công thức hiển thị để không vượt trần.

### Ưu tiên 1: sửa các chỗ "không rút ra được"

**`s03-01`: đưa cái giá vào công thức hiển thị.**
- Thay dòng công thức bằng:
  $$K=\Bigl\lfloor\frac{M}{b_b}\Bigr\rfloor-1:\quad b_b=1\Rightarrow K=24\ge D=16\ (1\text{ lượt});\qquad b_b=5\Rightarrow K=4<16\ (2\text{ lượt})$$
- Câu hỏi ở `s03-03` vì vậy sắc hơn. Sinh viên đã biết $b_b=5$ thêm lượt mà vẫn nhanh (`s03-02`), nên dễ đoán $b_b=2$ cũng nhanh, đúng hiểu nhầm cần làm lộ ra.
- Hình: thay sơ đồ nối dây bằng **hai dải 25 ô cùng tỉ lệ**, cùng kiểu với `bo-nho-bam-lai-slide.svg` ở `s05-15` để giữ nhất quán giữa các mạch.
  - Dải trên "$b_b=1$": 24 ô vào, 1 ô ra; nhãn "400 lô/lượt".
  - Dải dưới "$b_b=5$": 4 lô 5 ô và 1 lô ra; nhãn "80 lô/lượt".
  - Giữa hai dải: nhãn "K: 24 → 4".

**`s03-02`: nhãn đủ ba thành phần, nguồn của 2 000, câu trực quan đủ hai vế.**
- Chú giải: "(1) tạo đoạn · (2) số lô mỗi lượt · (3) số lần qua đĩa". Đặt ngoặc dưới (3) dưới $(2p-1)$.
- Dòng thay số:
  $$K=4,\ p=\lceil\log_4 16\rceil=2;\quad b=400(2\cdot2+1)=2\,000;\quad S=32+80\cdot3=272;\quad 2\,000\cdot0{,}1+272\cdot4=1\,288\text{ ms}$$
- "**Trực quan.** Mỗi lô một lần định vị; lô lớn thì ít đường, dễ thêm lượt." (thêm khoảng 8 chữ, tổng khoảng 31/40)
- Listing: thay "…" đầu vòng lặp bằng một dòng có nội dung: "… lấy nhỏ nhất từ $L_i$, chép vào khối ra". Thêm chú thích cuối dòng tiêu đề: "▷ $b_b=1$: như cũ". Cột phải lên khoảng 9 dòng, vẫn ≤ 14.

**`s03-04`: cho quy tắc đánh đổi bằng một tỉ số.**
- Lời giải: "**Lời giải:** tăng. $K=11<16$: thêm một lượt; mỗi lô qua đĩa 3 lần thay cho 1, mà lô chỉ gấp 2."
- Thay dòng $b_b=5$ bằng công thức hiển thị:
  $$\text{định vị mỗi lượt}\ \propto\ \frac{2p-1}{b_b}:\quad 1\ (b_b=1)\quad 1{,}5\ (b_b=2)\quad 0{,}75\ (4)\quad 0{,}6\ (5)\quad 0{,}83\ (6)\quad 0{,}88\ (8)$$
  Thứ tự này đúng bằng thứ tự số lần định vị trong ghi chú: 432, 642, 350, 272, 388, 412.
- Chỗ chữ tiết kiệm được dành cho một dòng nhỏ dưới hình: "Số đếm: lô cuối của đoạn 25 khối ngắn hơn $b_b$." Dòng này giải thích vì sao 2 768 khác 2 728.
- Hình: thêm vạch đứt ở 1 848 ms, nhãn "$b_b=1$". Khi có vạch, sinh viên thấy ngay $b_b=8$ có tỉ số < 1 mà vẫn trên vạch, vì thêm 2 400 lần truyền (+240 ms). Đây là chỗ cho thấy thời gian truyền cũng có tiếng nói.

**`s03-05`: cầu nối hai đòn bẩy, và câu ý tưởng có vế kết quả.**
- Thay dòng mở bằng công thức hiển thị:
  $$M=3:\ \Bigl\lfloor\tfrac{3}{2}\Bigr\rfloor-1=0\ \text{(không dùng lô)};\qquad p=\bigl\lceil\log_{\underbrace{K}_{\text{lô}}}\underbrace{D}_{\text{chọn thay thế}}\bigr\rceil=\lceil\log_2134\rceil=8$$
- Câu ý tưởng: "Xuất nhỏ nhất, đọc một bản ghi thế chỗ; nhỏ hơn bản ghi vừa xuất thì để dành, nên đoạn có thể dài hơn $m$." Câu này thay hai câu "Bản ghi nhỏ hơn…" và "Lô không bớt…", vì công thức hiển thị đã mang ý đòn bẩy. Tổng vẫn ≤ 40.

**`s03-07`: đưa chi phí trở lại mặt trang và nối sang `s03-09`.** Trang này mới 18/30 chữ, nên có chỗ.
- Thêm: "Đọc, ghi mỗi bản ghi một lần, như TẠO-ĐOẠN; heap: $O(n_r\log m)$ phép so." (khoảng 12 chữ)
- Đổi dòng so sánh thành công thức hiển thị:
  $$\text{TẠO-ĐOẠN: }4\text{ đoạn},\ \lceil\log_24\rceil=2;\qquad\text{chọn thay thế: }3\text{ đoạn},\ \lceil\log_23\rceil=2$$
  Thêm câu ngắn: "12 bản ghi quá ít để bớt lượt; 400 khối: trang sau."
- Như vậy vòng rút gọn có đủ độ phức tạp ngay sau chạy tay. `s03-08` không phải gánh thêm.

**`s03-08`: lý do cho (b), (c), và *mở đoạn mới* trong (a).** Giữ khoảng 40 chữ.
- (a) "**Bất biến:** mọi bản ghi trong $H$ ≥ cuối đoạn; *xuất* lấy nhỏ nhất, *nhận* khi $y\ge x$, đoạn mới rỗng."
- (b) "đầu đoạn $\lvert H\rvert=m$, cả $m$ xuất trong đoạn (dải ô, ví dụ trước)."
- (c) "không lần *để dành* nào."
- Bỏ chữ "$y.A$, $x.A$" để đủ chỗ.
- Lý do (b) dựa vào dải ba ô của `s03-06`. Sinh viên đã thấy ba ô trắng đầu đoạn 1 đều đi ra đoạn 1, nên bằng chứng nằm trên hình đã xem.

**`s03-09`: hình xe ủi phải tự mang trực giác** (mô tả ở mục Hình đề xuất 3). Ngoài ra:
- Đổi dòng $M=3$ thành công thức hiển thị:
  $$M=3:\ D\approx\Bigl\lceil\tfrac{400}{6}\Bigr\rceil=67,\ p=\lceil\log_267\rceil=7;\quad 400(2\cdot7+1)=6\,000\ \text{thay cho}\ 400\cdot17=6\,800$$
- Chỗ chữ tiết kiệm được dùng cho dòng ứng dụng: "PostgreSQL 9.6–10 dùng chọn thay thế cho đoạn đầu; bản 11 bỏ." Nếu tác giả muốn bước 10 có mặt trên trang, thêm một dòng chỉ đường: "Bài tập 13.3 (về nhà): chọn thay thế trên dữ liệu Bài tập 13.2."

### Ưu tiên 2

- **`s03-06`, `s03-07`: dự đoán mà không cần thêm fragment.** Ở mỗi hàng, vẽ đầu hàng đợi đầu vào, và viền nét đứt bản ghi $y$ sẽ được đọc kế tiếp. Trước khi bấm, sinh viên đã thấy $\min H$ và $y$ kế tiếp nên tự quyết được "nhận" hay "để dành". Ghi phép so cạnh mũi tên ở hai hàng dễ nhầm: "e16 ≥ d31 (e > d)", "d7 < d21".
- **`s03-06`, `s03-07`: gộp dải ba ô vào hàng trạng thái**, thay cho một dải riêng dưới mỗi lớp. Hiện mỗi hàng vừa liệt kê $H$, $E$ bằng chữ, vừa có dải ô; bảy hàng như vậy sẽ chật. Mỗi hàng chỉ cần bốn phần: [xuất $x$] · [$y$ → mũi tên] · [ba ô: bản ghi trong ô, viền liền "H", viền đứt nền chấm "E", ô trống] · [đoạn hiện tại dài dần].
- **`s03-03`: ứng dụng cho lô.** Trang này mới 26/40 chữ. Thêm "PostgreSQL (`tuplesort.c`) đọc trước theo lô cho mỗi đoạn đang trộn." Câu này cho biết câu hỏi về $b_b$ là chuyện có thật.
- **Sửa mọi mâu thuẫn** ở mục trên: câu dẫn của mạch, dữ kiện kế thừa, số dòng listing.

---

## Hình đề xuất

1. **`bo-nho-lo-slide.svg` (`s03-01`):** hai dải 25 ô cùng tỉ lệ.
   - Dải "$b_b=1$": 24 ô vào (mỗi ô nhãn một đoạn), 1 ô ra viền đậm.
   - Dải "$b_b=5$": 4 lô 5 ô ngăn bằng vạch đậm, 1 lô ra.
   - Bên phải mỗi dải: "K = 24", "K = 4"; dưới mỗi dải: "400 lô/lượt", "80 lô/lượt".
   - Mọi nhãn ≤ 5 âm tiết.
2. **`thoi-gian-theo-bb-slide.svg` (`s03-04`):**
   - giữ sáu cột chồng định vị/truyền, "p = …" và nhãn "số đếm";
   - thêm vạch đứt ngang ở 1 848, nhãn "$b_b=1$";
   - dưới trục thêm hàng "(2p−1)/b_b": 1 · 1,5 · 0,75 · 0,6 · 0,83 · 0,88;
   - nhãn đầu cột $b_b=2$: "K=11: thêm lượt"; cột $b_b=5$: "thấp nhất".
3. **`xe-ui-tuyet-slide.svg` (`s03-09`), hai tầng:**
   - *Tầng trên:* đường tròn và xe ủi, kèm chú giải bốn dòng: "vòng: trục khóa" · "xe: khóa vừa xuất" · "tuyết rơi: bản ghi mới" · "tuyết trên đường: m". Phần trước xe nhãn "đoạn hiện tại", phần sau xe nhãn "để dành".
   - *Tầng dưới:* cắt vòng tại xe, trải thành trục ngang "khóa".
     - Một tam giác: dày 0 ngay sau xe, dày nhất ngay trước xe; nhãn "trong bộ nhớ: m".
     - Phủ lên một hình chữ nhật viền đứt cùng đáy, cao bằng đỉnh tam giác; nhãn "dọn mỗi vòng: 2m".
     - Giữa hai hình đặt dấu "tam giác = ½".
   - Sinh viên tự đọc ra hệ số 2 bằng diện tích tam giác, đúng lập luận của NX 13.16, mà không cần chứng minh của Knuth. Có hình này thì "Việc của sinh viên" ở `s03-09` mới làm được.
4. **`chon-thay-the-run-a/b` (`s03-06`, `s03-07`):** hàng trạng thái dạng [x] · [y →] · [ba ô H/E/trống] · [đoạn dài dần], như mô tả ở Ưu tiên 2.
   - Lớp 0 của `run-a` là ba ô "H" và đoạn rỗng.
   - Lớp 6 của `run-a` là ba ô "E", nhãn "mở đoạn mới".
   - Từ lớp 4 của `run-b` có ô trống, nhãn "hết đầu vào".
   - Đặt ngoặc "3 ô đầu đoạn" trên ba bản ghi a19, c33, d31 của đoạn 1. Đây là bằng chứng hình ảnh cho `s03-08`(b).

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 7,5 |

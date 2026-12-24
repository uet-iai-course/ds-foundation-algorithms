# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Biểu diễn bằng tập: thuật toán tạo tập shingle", Bài 05 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-05/storyboard.md` tại `38d9d3b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Biểu diễn bằng tập: thuật toán tạo tập shingle", Bài 05: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 2, bản sau chỉnh sửa lần 3: «Biểu diễn bằng tập: thuật toán tạo tập shingle» (Bài 05)

*Mã trang viết gọn `s02-xx` thay cho `lec05-s02-xx`.*

## Tóm tắt

Bản này sửa đúng những chỗ nặng nhất mà lần nhận xét trước đã nêu:
- H5 (`s02-06`) dựng lại theo bố cục bậc thang, nên hết lỗi in chồng;
- `s02-01` có $\ell$ và dòng nói hai đầu mút $k=1$, $k=\ell$ hỏng ở đâu;
- `s02-02` có trường hợp biên và việc «vị trí 6»;
- `s02-03` có dòng giải thích hàng $k=1$;
- `s02-04` đủ «Chia giao cho hợp; $\ell\ge k$», Venn có hai mũi tên;
- `s02-08` có bất biến ở dạng công thức hiển thị, có $S=\varnothing$ và dòng «Danh sách hỏng ở *duy trì*»;
- `s02-09` có «trong $O(\ell k)$» và «một thùng: $O(w^2k)$».

Mình tính lại mọi số trên mặt trang và đều đúng:
- bảng `s02-03`;
- Venn `s02-04` (giao 3, hợp 7);
- vết `s02-06` (1, 2, 3, 4, 4, 5);
- bất biến trước lượt $j=5$;
- $449\,928=49\,992\cdot9$;
- lời giải `s02-10` ($4/5$, $3/7$; $4/5$, $1/4$).

Còn ba nhóm việc, xếp theo mức ưu tiên:

1. **`s02-09` vẫn viết quá gọn, sinh viên không tự kể lại được.**
   - «một thùng» không cho biết khi nào gặp $O(w^2k)$.
   - «kỳ vọng» không nói lấy theo cái gì.
   - «trong $O(\ell k)$» không nói đó là giới hạn của bài toán 1.
   - «Bộ nhớ $449\,928$ byte» thiếu chữ «tới» và cận $\le wk$.
2. **Mạch vẫn mở bằng một câu khẳng định (`s02-00`).** Câu hỏi trọng tâm và giới hạn «một lượt, $O(\ell k)$» không có trên mặt trang nào, nên `s02-09` không có mốc để đối chiếu.
3. **Một số chỗ hình chưa nối với tên bước và bất biến.**
   - H5 không mang nhãn *cắt cửa sổ* / *tra và chèn*.
   - Nhãn «đã quét» hiểu lệch: ô 6 đã được đọc nhưng không tô.
   - Lớp cuối lộ «danh sách: 6» trước dòng «Lời giải».
   - H4 không vẽ trường hợp biên.

Mọi đề xuất dưới đây giữ mạch 2 ở 11 trang. Chỉ thêm một tệp lớp cho H5.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục «Mặt trang» và hình dự kiến của `s02-00` … `s02-10`.)*

### 1.1 Ý đồ của phần này

«Phần này biến tài liệu thành tập các đoạn $k$ ký tự liên tiếp. Lấy $k=1$ thì mọi văn bản gần giống nhau; lấy $k=\ell$ thì một lần thay ký tự làm mất hết (`s02-01`). Đoạn $k$ ký tự nằm giữa hai cực đó. Một lần thay chỉ đổi tối đa $k$ cửa sổ (`s02-02`), nên Jaccard còn ít nhất $(\lvert A\rvert-k)/(\lvert A\rvert+k)$, tức khoảng $0{,}9996$ với tài liệu thật (`s02-03`, `s02-04`). Sau đó là thuật toán lập tập trong một lượt bằng bảng băm (`s02-05` … `s02-09`). Cái giá là tập lớn gấp chín tài liệu.»

Hai chỗ chưa kể được:
- **Câu hỏi của mạch:** không rút ra được từ trang chiếu (`s02-00`). Câu dẫn khẳng định sẵn kết quả. Câu hỏi trọng tâm «Biến tài liệu thành tập nào để một lần sửa chỉ làm Jaccard giảm ít?» chỉ có trong `storyboard-chung.md`.
- **Bài toán đòi gì về chi phí:** chỉ kể được «một lượt», nhờ câu dẫn `s02-00`. Ý «thời gian $O(\ell k)$ là giới hạn của bài toán 1» không rút ra được từ trang chiếu (`s02-09`).

### 1.2 Phương pháp và thuật toán

**(a) Biểu diễn bằng tập $k$-shingle (`s02-01`, `s02-02`)**
- *Ý tưởng:* lấy mọi đoạn $k$ ký tự liên tiếp làm phần tử, bỏ thứ tự và số lần lặp. Kể được.
- *Từng bước:* đặt cửa sổ dài $k$ ở mỗi vị trí $j$ từ 0 tới $\ell-k$, ghi chuỗi trong cửa sổ, gom thành tập. Kể được.
- *Vì sao giải được:* H4 cho thấy thay ký tự ở vị trí 3 làm đổi 2 cửa sổ khi $k=2$ và 3 cửa sổ khi $k=3$; các cửa sổ còn lại «giữ nguyên». Kể được.
- *Trường hợp biên:* câu «Gần hai đầu chuỗi, ít hơn $k$» chỉ kể lại được bằng lời. Hình không có ví dụ nào, nên sinh viên phải tự ghép với điều kiện $0\le j\le\ell-k$ ở `s02-01` (`s02-02`).
- *Khác phương pháp trước:* kể được phần lớn. $k=1$ thì «mọi văn bản gần giống», $k=\ell$ thì «mất hết». Nhưng trang không gọi tên hai đầu mút là «tập ký tự» và «cả chuỗi» như ở mạch 1, nên sinh viên phải tự nối.

**(b) Cận Jaccard và chứng minh (`s02-03`, `s02-04`)**
- *Ý tưởng:* tối đa $k$ chuỗi rời tập và tối đa $k$ chuỗi mới vào tập. Vì vậy giao mất tối đa $k$ phần tử và hợp thêm tối đa $k$. Kể được nhờ chú giải (1), (2) và Venn.
- *Vì sao cận có thể lỏng:* hàng $k=1$ có «`d` còn ở vị trí 6». Kể được.
- *Vì sao cận chặt ở $k=2$, $k=3$:* chỉ thấy trên bảng là SIM bằng cận. Trang không nói lý do: mọi cửa sổ đổi đều sinh chuỗi mới.
- *Hệ quả của $k$:* kể được nửa ý. Bảng cho thấy cận giảm khi $k$ tăng, nhưng không trang nào rút ra «$k$ lớn thì Jaccard nhạy hơn với sửa đổi».
- *Mắt xích trong chứng minh:* câu «Chỉ $\le k$ cửa sổ chứa $p$ đổi chuỗi» đủ cho trực giác. Ý «chuỗi chỉ ở $A$ phải đến từ cửa sổ đổi» vẫn không được nói ra (`s02-04`).

**(c) TẠO-TẬP-SHINGLE (`s02-05` … `s02-09`)**
- *Ý tưởng:* trượt cửa sổ một lượt; bảng băm báo $q$ đã có, nên không phải so với từng chuỗi đã giữ. Kể được.
- *Từng bước:* bảng rỗng. Với mỗi $j$, cắt $k$ ký tự; nếu chưa có thì chèn. Hết vòng thì trả bảng. H5 cho thấy lượt $j=4$ gặp lại `ab` của $j=0$. Kể được.
- *Vì sao đúng:*
  - bất biến: trước lượt $j$, $S$ là tập các cửa sổ $i<j$, mỗi chuỗi một bản;
  - nếu dùng danh sách thì hỏng ở *duy trì*, vì `ab` có hai bản.

  Kể được. Riêng trường hợp «$q$ đã có thì giữ nguyên $S$» thì sinh viên phải tự suy, vì câu *Duy trì* chỉ nói trường hợp chèn (`s02-08`).
- *Chi phí:*
  - kể được hai ý: số 1 đến từ *khởi tạo*; $wk$ là $w$ lần cắt, mỗi lần $k$ ký tự;
  - không rút ra được từ trang chiếu (`s02-09`): «một thùng» là gì và vì sao ra $w^2k$; «kỳ vọng» lấy theo hàm băm hay theo đầu vào; vì sao tốt nhất bằng kỳ vọng; vì sao đạt yêu cầu «$O(\ell k)$».
- *Khác cách lưu danh sách:* kể được nhờ câu hỏi `s02-06` và dòng cuối `s02-08`.

### 1.3 Các công thức chính

| Công thức | Trang | Kể được | Không rút ra được từ trang chiếu |
|---|---|---|---|
| $S_k(D)=\{D[j{:}j+k]:0\le j\le\ell-k\}$ | `s02-01` | $\ell$ là số ký tự; $j$ chạy qua mọi vị trí bắt đầu; cửa sổ dài $k$ | — |
| $\lvert S_k(D)\rvert\le w=\max(0,\ell-k+1)$ | `s02-01` | $w$ đếm vị trí bắt đầu; mỗi vị trí cho một chuỗi | vai của $\max(0,\cdot)$ chỉ rõ ở `s02-07`, `s02-08` (nhẹ) |
| $\mathrm{SIM}\ge(\lvert A\rvert-k)/(\lvert A\rvert+k)$ | `s02-03` | tử: giao còn ít nhất bao nhiêu; mẫu: hợp nhiều nhất bao nhiêu; quy mô thật $0{,}9996$ | khi nào cận chặt (chỉ thấy trên số) |
| giao $=\lvert A\rvert-\lvert A\setminus A'\rvert$, hợp $=\lvert A\rvert+\lvert A'\setminus A\rvert$ | `s02-04` | nhờ Venn: giao 3, hợp 7, $3/7$ | — |
| $S=\{D[i{:}i+k]:i<j\}$ | `s02-08` | phần đã xét của chuỗi | — |
| $\Theta(1+wk)$, $O(w^2k)$, $449\,928$ | `s02-09` | $1$, $wk$, $49\,992\cdot9$ | điều kiện của $w^2k$; kỳ vọng theo gì; $449\,928$ là cận trên $wk$; $O(\ell k)$ là giới hạn của bài toán 1 |

---

## 2. Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Trang | Mức | Nhận xét |
|---|---|---|---|
| Câu dẫn thành câu hỏi của mạch | `s02-00` | **chưa** | Chỉ đổi «sửa» thành «thay ký tự». |
| Định nghĩa $\ell$ | `s02-01` | tốt | «$D$ có $\ell$ ký tự»; vị trí từ 0 đã rõ qua $0\le j$. |
| Nối với mạch 1 | `s02-01` | khá | Đã nói hai đầu mút hỏng ở đâu, nhưng chưa gọi tên «ký tự», «cả chuỗi». |
| $\lvert S_k\rvert\le w$ thành công thức hiển thị | `s02-01` | tốt | |
| «Gần hai đầu, ít hơn $k$»; việc «vị trí 6» | `s02-02` | tốt về chữ | Hình chưa minh họa trường hợp biên (mục 5). |
| Dòng «$k=1$: `d` còn ở vị trí 6» | `s02-03` | tốt | Câu này dọn đường cho `s02-10`. |
| Mắt xích *Hai hiệu* | `s02-04` | một phần | Gọn hơn nhưng vẫn chưa nói «chuỗi chỉ ở $A$ đến từ cửa sổ đổi». |
| «Chia giao cho hợp; $\ell\ge k$» | `s02-04` | tốt | Phép chia cuối chưa hiện trong công thức. |
| Mũi tên «giao: bỏ / hợp: thêm» trên H23; việc «chèn `abcxdabd`» | `s02-04` | tốt | |
| «một lượt»; việc «6 và 0» | `s02-05` | tốt | |
| Câu hỏi có «nối vào cuối» | `s02-06` | một phần | «danh sách nối vào cuối» vẫn không nói *bỏ bước tra*. |
| H5 bậc thang, tô đúng ô $j$, bộ đếm theo hàng | `s02-06` | tốt | Hết in chồng. Còn ba chỗ nhỏ (mục 5). |
| Listing cạnh hình chạy tay | `s02-06` | chưa | Mục 4 đề xuất cách rẻ hơn: thêm nhãn bước vào H5. |
| Sắp hàng theo listing | `s02-07` | tốt | |
| Hàng «*trả tập* \| `set` không giữ thứ tự» | `s02-07` | chưa | Ưu tiên thấp. |
| Bất biến thành công thức hiển thị; $S=\varnothing$; «Danh sách hỏng ở *duy trì*» | `s02-08` | tốt | |
| *Duy trì* nói «đã có thì bỏ qua» | `s02-08` | chưa | |
| Ô «$O(k)$ kỳ vọng»; kỳ vọng theo hàm băm | `s02-09` | chưa | |
| Điều kiện xấu nhất | `s02-09` | một phần | Chỉ có hai chữ «một thùng». |
| Đối chiếu $O(\ell k)$ | `s02-09` | một phần | Có «trong $O(\ell k)$» nhưng không có mốc. |
| Bộ nhớ $\le wk$ | `s02-09` | chưa | Chỉ có con số, thiếu «tới». |
| Mục «Quyết định» khớp mặt trang | `s02-01`, `s02-09` | gần khớp | `s02-01` ghi «nối với mạch 1», nhưng mặt trang không nhắc mạch 1. |
| Giữ 11 trang | cả mạch | tốt | |

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Trạng thái | Chỗ lệch |
|---|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 | đúng quy ước | Ứng dụng không lặp lại. Lệch: mạch 2 không có mốc nhắc lại giới hạn của bài toán 1 («một lượt, $O(\ell k)$»), nên bước 8b không đối chiếu được. |
| 4. Tính chất có chứng minh | `s02-01` … `s02-04` | đạt | Đúng thứ tự định nghĩa → trực quan → mệnh đề → chứng minh. Lệch nhẹ: hở mắt xích ở *Hai hiệu*; bảng không rút hệ quả «$k$ lớn thì nhạy hơn». |
| 5. Ý tưởng | câu đầu `s02-05` | lệch nhẹ, chấp nhận được | Không có khối riêng, vì ngân sách trang. Mối nối với bước nhóm theo khóa của Bài 02 (§2.2) chỉ nên ở ghi chú diễn giả. |
| 6. Mã giả và chạy tay ngay sau, hiện dần | `s02-05`, `s02-06` | đạt | Các lớp H5 không gọi tên bước *cắt cửa sổ*, *tra và chèn*, *trả tập*, trong khi quy ước chung đòi «mỗi fragment … gọi theo nhãn bước». Lớp cuối lộ đáp số câu hỏi trước «Lời giải». |
| 7. Cài đặt, không mã | `s02-07` | đạt | Chỉ có tên `set`, `add`, `range`, không có đoạn mã. |
| 8a. Bất biến và cách giữ | `s02-08` | lệch nhẹ | *Duy trì* không nói nhánh «đã có». Không nêu «dừng sau $w$ lượt» (Mệnh đề 05.6(a)). |
| 8b. Thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | `s02-09` | đủ mục, thiếu nghĩa | Ba trường hợp có mặt nhưng điều kiện của xấu nhất và nghĩa của kỳ vọng không có. Bộ nhớ chỉ có số, thiếu cận. |
| 9. Cải tiến | mạch 3 | đúng phân chia | «gấp chín tài liệu» mở mạch 3. |
| 10. Bài tập cuối mạch | `s02-10` | đạt | Trường hợp biên, nối với `s02-02`, `s02-03`. |

Thuật toán chính đi đủ vòng. Không có thuật toán phụ, nên không cần vòng rút gọn.

---

## 4. Vấn đề và đề xuất theo trang

*(Số đếm là ước tính theo cách đếm của `deck_lint.py`; người viết deck đo lại.)*

### `s02-09`: chi phí (sửa trước nhất)
- **Vấn đề:** như mục 1.2(c). Trang có đủ ký hiệu nhưng không có nghĩa. Số đếm đang là 39 trên trần 40, nên không thể thêm nguyên câu.
- **Đề xuất:** chuyển ba độ phức tạp vào công thức hiển thị (không tính số đếm), chú giải ngắn, rồi đưa phần giải thích hàm băm sang `s02-07`.
  - Giữ dòng «**Mô hình:**» và bảng.
  - Công thức hiển thị: $\underbrace{\Theta(1+wk)}_{(1)}\le O(\ell k),\qquad\underbrace{O(w^2k)}_{(2)}$
  - `.formula-legend`: «(1) tốt nhất, kỳ vọng; (2) một thùng.» (8)
  - «Bộ nhớ $\le wk$: tới $449\,928$ byte, gấp chín tài liệu.» (10)
  - Tổng khoảng 39.
  - Mốc «$O(\ell k)$» lấy từ câu hỏi mới của `s02-00` (dưới).
  - Ý «tốt nhất bằng kỳ vọng vì mọi đầu vào cắt đủ $w$ cửa sổ» đặt ở ghi chú diễn giả. Cột «Số lần» toàn là $w$ đã cho sinh viên thấy điều đó.

### `s02-07`: cài đặt (nhận phần hàm băm từ `s02-09`)
- Ô của hàng *khởi tạo*: «`set` là bảng băm, kỳ vọng theo hàm băm» (khoảng +4).
- Ô của hàng *tra và chèn*: «`add` giữ một bản; một thùng thì so mọi chuỗi» (khoảng +7).
- Tổng từ 27 lên khoảng 38, dưới trần 40. Đây đúng là một điểm cài đặt: chất lượng hàm băm quyết định trường hợp xấu nhất. Nhờ vậy, «(2) một thùng» ở `s02-09` có chỗ dựa.
- Hàng «*trả tập* | `set` không giữ thứ tự» bỏ qua, vì không còn chỗ.

### `s02-00`: tiêu đề mạch
- **Vấn đề:** câu dẫn vẫn khẳng định sẵn kết quả. Không có mốc «$O(\ell k)$».
- **Đề xuất:** «Tập nào giữ Jaccard khi thay một ký tự, và có lập được trong một lượt, thời gian $O(\ell k)$ không?» Câu này gồm câu hỏi trọng tâm và giới hạn của bài toán 1. Trang tiêu đề không tính số đếm. `s02-03` trả lời vế đầu, `s02-09` trả lời vế sau.

### `s02-06`: chạy tay ▶
- **Câu hỏi** nói thẳng vai của bước tra: «**Câu hỏi:** lượt nào không chèn? Bỏ tra, nối mọi $q$ vào danh sách: mấy phần tử?» (từ 16 lên 17; trang lên khoảng 29, dưới trần 30).
- **H5:** ba chỉnh sửa ở mục 5:
  - thêm nhãn bước;
  - đổi «đã quét» thành «$i<j$: đã xét»;
  - chuyển hàng danh sách sang lớp thứ 7, hiện cùng «Lời giải».

### `s02-03`: mệnh đề
- **Vấn đề:**
  - Việc «thay số với $k=1,2,3$» đã có đáp số trên bảng, mà trang không có fragment.
  - Hệ quả «$k$ lớn thì nhạy hơn» chưa hiện ra.
- **Đề xuất:**
  - Thêm hàng «4 | 4 | $0$ | $0$» vào bảng. Ô bảng chỉ có số nên không tính số đếm. Với $k=4$, cả bốn cửa sổ của `abcdabd` đều chứa vị trí 3, nên Jaccard về 0. Hàng này cho thấy đúng dòng «$k=\ell$: một lần thay mất hết» của `s02-01`, và cận đạt chặt.
  - Tô cột $k$ bằng `\tC`, cùng màu với $k$ trong công thức (NT32).
  - Đổi việc của sinh viên thành câu tự kiểm tra 3, §2: «Thay hai ký tự: cận thành gì?» Đáp số $(\lvert A\rvert-2k)/(\lvert A\rvert+2k)$, lời giải ở ghi chú diễn giả.

### `s02-08`: tính đúng
- *Duy trì:* «Lượt $j$ chèn $q$ nếu chưa có, bỏ qua nếu đã có; sau lượt, $S$ gồm cửa sổ $i\le j$.» (khoảng +3)
- Bù chỗ ở *Khởi tạo*: «*Khởi tạo.* $S=\varnothing=\{D[i{:}i+k]:i<0\}$.» (khoảng −3). Trang giữ khoảng 48, dưới trần 50.

### `s02-04`: ý tưởng chứng minh
- Thêm dòng hai vào công thức hiển thị (không tính số đếm): $\Rightarrow\ \mathrm{SIM}(A,A')=\dfrac{\lvert A\cap A'\rvert}{\lvert A\cup A'\rvert}\ge\dfrac{\lvert A\rvert-k}{\lvert A\rvert+k}$. Bước *Cận Jaccard* sẽ đi tới đích ngay trên trang.
- Mắt xích *Hai hiệu* đưa vào nhãn hình: «từ cửa sổ đổi», đặt cạnh «chỉ ở $A$: $\le k$». Nhãn hình không tính số đếm.

### `s02-02`: một ký tự chỉ chạm $k$ cửa sổ
- Bổ sung H4 một dải nhỏ cho trường hợp biên ở đầu trái (mục 5). Câu «Gần hai đầu chuỗi, ít hơn $k$» sẽ có hình. Việc «vị trí 6» ở đầu phải vẫn để sinh viên tự làm.
- Nhỏ: tiêu đề «… chỉ chạm $k$ cửa sổ» nói quá, vì ở hai đầu ít hơn $k$. Nên đổi thành «Thay một ký tự đổi tối đa $k$ cửa sổ», vừa khớp mặt trang, vừa thống nhất từ «thay».

### `s02-01`: định nghĩa (ưu tiên thấp)
- Viết lại: «$k=1$ (ký tự): mọi văn bản gần giống; $k=\ell$ (cả chuỗi): một lần thay mất hết.» (+4)
- Bù chỗ: rút «tập bỏ thứ tự, số lần lặp» thành «tập bỏ thứ tự, lặp lại» (−2). Trang lên khoảng 40.
- Tên hai đầu mút trùng nhãn hàng «(A) ký tự», «(B) cả chuỗi» của H3 ở mạch 1, nên mục «Quyết định» mới khớp mặt trang.

### `s02-10`: bài tập
- Thêm cột «cửa sổ đổi» vào bảng lời giải, giá trị 1 và 1 (khoảng +3; từ 29 lên 32, dưới trần 40). Đặt cạnh cột «Cận», sinh viên so trực tiếp 1 với $k=2,3$. Đây là lần gặp thứ ba của ý «cận lỏng khi ít hơn $k$ cửa sổ đổi hoặc chuỗi mới đã có sẵn», sau `s02-02` và `s02-03`.

### `s02-05`: listing
- Giữ nguyên mặt trang (40/40). Mối nối với nhóm theo khóa của Bài 02 và với MOSS, bộ lọc `shingle` của Elasticsearch để ở ghi chú diễn giả, không lặp ứng dụng trên mặt trang.

---

## 5. Hình đề xuất

**H5 sửa, `cua-so-shingle-slide.svg` + `-run-1..7.svg` (`s02-06`):** giữ bố cục bậc thang, thêm ba chỗ.
- **Nhãn bước (lớp 0):** trên cột chuỗi $q$ của các hàng bậc thang, đầu cột in nghiêng «*cắt cửa sổ*». Trên cột nhãn «mới: chèn» / «đã có: bỏ qua», đầu cột «*tra và chèn*». Mỗi lượt bấm vì vậy gọi đúng tên dòng mã giả ở `s02-05`.
- **Nền ô đã xét:** đổi «đã quét» (lớp 1) thành «$i<j$: đã xét». Ô được tô là vị trí bắt đầu đã xét, không phải ký tự đã đọc. Nhãn mới cũng chính là vế phải của bất biến `s02-08`. Sau lớp 5 ($j=4$), năm ô 0..4 được tô và hộp $S$ chứa `ab`, `bc`, `cd`, `da`: đó là hình của việc «kiểm bất biến trước lượt $j=5$».
- **Lớp 6 ($j=5$):** thêm nhãn «*trả tập*» cạnh hộp $S$ đủ năm phần tử. Bỏ «danh sách: 6» khỏi lớp này.
- **Lớp 7 (mới):** cùng `data-fragment-index` với dòng «Lời giải». Một hàng sáu ô nằm ngang dưới bậc thang, nhãn đầu hàng «danh sách:», chứa `ab`, `bc`, `cd`, `da`, `ab`, `bd`. Ô `ab` thứ hai viền đứt, nhãn «bản thứ hai». Sinh viên trả lời vế hai của câu hỏi trước khi thấy đáp số, và hình này là thứ dòng «Danh sách hỏng ở *duy trì*» của `s02-08` nhắc lại.
- Mỗi nhãn ≤ 5 âm tiết. H5 thành 1 + 7 lớp, nên tổng tệp lớp của bài là 28.

**H4 bổ sung, `cua-so-mot-ky-tu-slide.svg` (`s02-02`):**
- Dưới khối «$k=2$» thêm một dải hẹp «$p=0$»: chuỗi `abcdabd`, ô 0 viền đậm.
- Một ngoặc liền dưới ô 0–1, nhãn «một cửa sổ».
- Một ngoặc nét đứt nằm ngoài thước, bắt đầu ở $-1$, nhãn «không có».
- Khẳng định trên trang: «Gần hai đầu chuỗi, ít hơn $k$». Đầu phải (vị trí 6) để trống cho việc của sinh viên.

**H23, `hai-hieu-venn-slide.svg` (`s02-04`):** dưới nhãn «chỉ ở $A$: $\le k$» thêm nhãn «từ cửa sổ đổi» (4 âm tiết); tương tự dưới «chỉ ở $A'$: $\le k$».

---

## 6. Ngân sách trang (NT-DSFA-16)

Không thêm trang, không bỏ trang. Mạch 2 giữ 11 trang, phần giảng giữ 72 trang.

| Trang | Trần | Hiện tại | Sau đề xuất (ước tính) |
|---|---|---|---|
| `s02-01` | 40 | 38 | khoảng 40 |
| `s02-03` | 40 | 38 | 38 (hàng bảng chỉ có số) |
| `s02-04` | 30 | 25 | 25 (công thức hiển thị, nhãn hình) |
| `s02-06` | 30 | 28 | khoảng 29 |
| `s02-07` | 40 | 27 | khoảng 38 |
| `s02-08` | 50 | 48 | khoảng 48 |
| `s02-09` | 40 | 39 | khoảng 39 |
| `s02-10` | 40 | 29 | khoảng 32 |

Hình: H5 thêm một tệp lớp (`-run-7.svg`); H4 và H23 chỉ thêm phần tử, không thêm tệp.

---

## 7. Chấm điểm

Mục Kể lại như sinh viên làm được gần đủ, chỉ còn các chỗ «không rút ra được từ trang chiếu»:
- câu hỏi của mạch (`s02-00`);
- ba ý ở `s02-09`: điều kiện xấu nhất, nghĩa của kỳ vọng, $O(\ell k)$ là giới hạn của bài toán 1.

Ngoài ra có vài chỗ sinh viên phải tự suy: trường hợp biên ở `s02-02`, nhánh «đã có» ở `s02-08`. Vì vậy «Ý đồ của mạch», «Hiểu trực quan thuật toán» và «Liên kết ví dụ–toán» chưa đạt mức 9, dù đều tiến so với lần trước.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 8,5 |

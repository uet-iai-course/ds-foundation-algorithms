# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu: hai bài toán về tài liệu gần trùng", Bài 05 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-05/storyboard.md` tại `38d9d3b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu: hai bài toán về tài liệu gần trùng", Bài 05: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 1, bản sau chỉnh sửa (vòng 3): "Mở đầu: hai bài toán về tài liệu gần trùng" (Bài 05)

Báo cáo xét 11 trang, từ `lec05-s01-01` đến `lec05-s01-11`. Phần dưới viết tắt là `s01-mm`. Mình đối chiếu với `nhan-xet-truoc.md`, `storyboard-chung.md` (mục 0, 1, 2, 3, 5) và `ghi-chu.md` (§1, "Kiến thức tiên quyết", Nhận xét 05.21). Mình đã tính lại mọi số trên mặt trang và hình:
- $4/5$, $3/7$, $1$, $0$ của H3;
- chữ ký $(1,0)$, $(3,2)$, $(0,0)$ với $f_1$, $f_2$;
- $\widehat s=1/2$ so với $\mathrm{SIM}=1/4$, và $\widehat s=0=\mathrm{SIM}$;
- 579 ngày và 1,48 ngày.

Tất cả đều đúng.

---

## Kể lại như sinh viên

*(Chỉ dựa trên mục "Mặt trang" và hình dự kiến.)*

### 1. Ý đồ của phần này

Một kho có $10^6$ tài liệu, mỗi tài liệu $50\,000$ ký tự, và cần đo mức giống nhau của mọi cặp. H1 (`s01-05`) hiện dần phép tính. Kho có $5\cdot10^{11}$ cặp. Nếu mỗi vị trí cho một phần tử thì mỗi tập có khoảng $50\,000$ phần tử, và thủ tục trộn tốn tới $10^5$ phép so một cặp. Cả kho tốn $5\cdot10^{16}$ phép so; với 1 ns mỗi phép so là 579 ngày.

Từ đó có hai việc phải làm. Bài toán 1 biến tài liệu thành tập để đo được Jaccard. Bài toán 2 thay tập bằng dãy ngắn để so nhanh. Mạch đi từ con số 579 ngày qua hai bài toán, mỗi bài toán có một ví dụ và một bảng ứng dụng. Mạch kết ở 256 phép so mỗi cặp, tức 1,48 ngày cho cả kho (`s01-10`).

Hai chỗ hổng của lần trước ở `s01-05` (chữ "mã" và nhãn mục đích của hai hộp bài toán) đã được lấp. Còn lại:

- **Không rút ra được từ trang chiếu (`s01-04`, `s01-05`): "tài liệu gần trùng" là gì và vì sao phải tìm.** Cụm từ này chỉ nằm trong tên mạch ở `s01-04`. Mặt trang `s01-05` chỉ hỏi "đo nhanh mức giống nhau", không có "gần trùng" và không có thuật ngữ tiếng Anh. Bảng thuật ngữ ở `storyboard-chung.md` mục 3 lại ghi lần đầu là ở `s01-05`. Ba dạng quen thuộc của ghi chú §1.1 (đạo văn, trang phản chiếu, bản tin đăng lại) không có trên trang nào. H2 đã bỏ, nên tới `s01-08` sinh viên mới đoán được qua "tìm đạo văn" và "gom trang giống nhau". Vì thế sinh viên nói được "vì sao cần *nhanh*", nhưng chưa nói được "vì sao cần *đo giống nhau*".
- **Không rút ra được từ trang chiếu (`s01-10`):** nửa phải H19 vẫn ghi "tập ~$50\,000$ **mã**". `s01-05` đã đổi nhãn này thành "mỗi vị trí: một phần tử", còn `s01-10` thì chưa. Hai trang liền mạch gọi cùng một thứ bằng hai tên, và "mã" chưa được giới thiệu (mạch 3 mới giới thiệu).

### 2. Các phương pháp xuất hiện

Mạch 1 không có thuật toán theo nghĩa có mã giả. Ba cách chọn phần tử và chữ ký đều ở mức phương pháp.

**(A) Tập ký tự (`s01-07`)**
- *Ý tưởng:* mỗi ký tự khác nhau là một phần tử.
- *Từng bước:* liệt kê ký tự, bỏ trùng, tính Jaccard. Cặp gần trùng được $4/5$; cặp `ab`, `ba` được $1$ (nhãn "khác mà bằng 1").
- *Vì sao hỏng:* cặp khác hẳn được điểm cao hơn cặp gần trùng. Hàng (A) ghi "gần trùng lớn hơn?": "không".
- **Kể lại đầy đủ.**

**(B) Cả chuỗi là một phần tử (`s01-07`)**
- Đổi một ký tự là Jaccard về 0, nên hai cặp đều được 0.
- **Kể lại đầy đủ.**

**(C) Đoạn hai ký tự (`s01-07`)**
- *Ý tưởng:* mọi đoạn hai ký tự liền nhau là một phần tử.
- *Từng bước:* trượt dọc chuỗi, lấy từng đoạn, bỏ trùng. `ab` ở vị trí 0 và 4 chỉ được giữ một lần (nhãn "`ab` ở 0 và 4", "tập giữ một"). Ký tự thứ tư chỉ phá hai đoạn ("2 đoạn bị phá"). Giao còn 3, hợp 7 (nhãn "hợp: 7"), Jaccard $3/7$. Cặp `ab`, `ba` được 0.
- *Khác (A), (B):* nằm giữa hai cực; một lần sửa chỉ làm hỏng cục bộ.
- **Kể lại được gần đủ.** Việc bỏ đoạn trùng và con số hợp 7 giờ đã thấy trên hình.
- Còn thiếu:
  - **Không rút ra được từ trang chiếu (`s01-06`, `s01-07`):** (A) và (B) hỏng *chiều nào* của đầu ra. Quyết định của `s01-06` ghi "đánh số hai chiều của đầu ra", nhưng mặt trang không còn (1), (2). Hình chỉ ghi "không", "không", nên sinh viên không gắn được "(A) hỏng chiều ít đoạn chung, (B) hỏng chiều nhiều đoạn chung". Dòng "Lời giải:" có nói, nhưng không theo số.
  - **Không rút ra được từ trang chiếu (`s01-06`):** "bất kể vị trí" nghĩa là gì. Nhãn "tập giữ một" cho thấy tập quên chỗ của `ab`. Nhưng ý của Định nghĩa 05.1 là "bất kể *thứ tự các đoạn*" (đổi chỗ câu vẫn giống), và ý này không có ví dụ nào.

**Chữ ký (`s01-09`, `s01-10`, `s01-11`)**
- *Ý tưởng:* thay mỗi tập bằng $n$ số, rồi so hai dãy theo từng tọa độ.
- *Từng bước:* chữ ký được cho sẵn (nhãn "cho sẵn (mạch 5)"); cách tính để dành cho mạch 4–5, đúng thiết kế. $S_1$ có $(1,0)$, $S_3$ có $(0,0)$. Chỉ tọa độ 2 trùng, nên $\widehat s=1/2$, trong khi Jaccard thật là $1/4$. Tập thì cố định, chữ ký thì ngẫu nhiên ("tập: cố định", "chữ ký: ngẫu nhiên"), nên chỉ *trung bình* của $\widehat s$ bằng Jaccard, và $n$ lớn thì lệch ít ("$n$ lớn: lệch ít").
- *Vì sao giải được vấn đề:* mỗi cặp chỉ tốn $n=256$ phép so, không phụ thuộc cỡ tập, nên cả kho còn 1,48 ngày.
- *Khác so trên tập:* số phép so cố định là $n$; phải đổi lấy kết quả gần đúng.
- **Kể lại được phần lớn.** Đây là bước tiến rõ nhất so với lần trước: nguồn ngẫu nhiên và vai trò của $n$ đã lên hình.
- Còn thiếu:
  - **Không rút ra được từ trang chiếu (`s01-10`): $n$ là 2 hay 256?** Mặt trang ghi "Giả thiết: $n=256$", còn hình vẽ chữ ký hai ô. Sinh viên lần đầu sẽ hỏi: "chữ ký có 256 số sao trên hình chỉ có 2?" Không nhãn nào tách "ví dụ" với "kho".
  - **Không rút ra được từ trang chiếu (`s01-09`):** vì sao đầu vào phải "đọc theo phần tử kèm tập chứa nó". Câu này đọc được theo nghĩa đen, nhưng không hình nào cho thấy dữ liệu lưu như vậy trông ra sao, cũng không nói nó để làm gì. Lần trước đã ghi chỗ này, nay vẫn còn nguyên.
  - Ý "$n$ nhỏ hơn nhiều cỡ tập", cốt lõi của chữ "ngắn", vẫn chỉ suy ra được từ cặp số 256 và $10^5$ (`s01-09`).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Đủ chưa |
|---|---|---|
| $\mathrm{SIM}=\lvert S\cap T\rvert/\lvert S\cup T\rvert$ (`s01-02`, H3) | Giao đếm phần tử chung, hợp đếm mọi phần tử khác nhau; tỷ số gần 1 khi hai tập gần như nhau. H3 tô giao 3 và ghi "hợp: 7". | Đủ |
| Trộn: $\lvert S\rvert+\lvert T\rvert$ phép so (`s01-02`, H1 lớp 2) | Mỗi vị trí cho một phần tử, nên hai tập khoảng $50\,000$ phần tử cho tới $10^5$ phép so. | Đủ ở `s01-05`; `s01-10` lại ghi "mã" |
| $5\cdot10^{11}\times10^5\times1$ ns = 579 ngày (H1 lớp 1–3) | Số cặp nhân số phép so một cặp nhân thời gian một phép so. | Đủ |
| $O(\ell k)$ (`s01-06`) | $\ell$ là số ký tự; $k$ là độ dài tối đa của một phần tử ("phần tử dài $\le k$"). | **Một nửa.** $k$ đã có nghĩa. Nhưng **không rút ra được từ trang chiếu (`s01-06`)** vì sao thời gian là $\ell$ *nhân* $k$: mặt trang thiếu "không quá $\ell$ phần tử" (Định nghĩa 05.1). |
| $\widehat s$ có kỳ vọng $\mathrm{SIM}$ (`s01-09`, H19) | $\widehat s$ là tỷ lệ tọa độ trùng. Chữ ký được chọn ngẫu nhiên, tập thì cố định, nên trung bình qua các lần chọn, $\widehat s$ bằng Jaccard. Một lần chọn có thể lệch ($1/2$ so với $1/4$), và $n$ lớn thì lệch ít. | Gần đủ. Thiếu chỗ đọc ra $1/4$ trên hình (giao $\{\mathrm d\}$, hợp $\{\mathrm a,\mathrm b,\mathrm d,\mathrm e\}$): sinh viên phải tự tính từ hai tập. Còn nhập nhằng $n=2$ hay $256$. |
| $O(nC)$; $n$ phép so một cặp (`s01-09`) | $n$ số cho mỗi tập trong $C$ tập; so hai chữ ký là so $n$ cặp số. | Đủ |
| $p(1-p)$, phương sai cộng khi độc lập (`s01-02`) | Đọc được. | **Không trang nào của mạch 1 dùng.** Sinh viên không biết nhắc lại nó để làm gì. |

**Tóm lại:** nửa bài toán 2 giờ đã kể lại được gần đủ nhờ H19. Nửa bài toán 1 lại *lùi* một chút so với vòng trước. Mặt trang `s01-06` mất đánh số (1), (2) và mất câu "tính từ riêng $D$", dù mục "Quyết định" ghi là đã làm.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Đã làm? | Mức | Còn thiếu |
|---|---|---|---|
| Ưu tiên 1. `s01-06`: định nghĩa $k$; "tính từ riêng $D$, dùng lại cho mọi cặp" | Một phần, **có lùi** | $k$ đã có nghĩa ("phần tử dài $\le k$"). | Mặt trang mất (1), (2) và không có "tính từ riêng $D$", trong khi mục "Quyết định" khẳng định có cả hai. Số đếm 29 trên trần 40, nên không có lý do mật độ để cắt. Vẫn thiếu "$\le\ell$ phần tử", vì vậy $O(\ell k)$ chưa giải thích được. |
| Ưu tiên 2. H19: nhãn ngẫu nhiên và $n$; "cho sẵn (mạch 5)"; ba lớp | Phần lớn | Tốt: đủ bốn nhãn, đủ ba lớp hình. `storyboard-chung.md` mục 0.5 và 0.11 đã cập nhật (27 tệp lớp, H19: 2). | (a) Dòng "Diễn giải:" không ghi là fragment. Nếu nó hiện sẵn thì đáp án $\widehat s=1/2$ đứng trên trang trước khi sinh viên đếm. (b) Lớp 1 hiện cùng lúc ô trùng và $\widehat s$, nên sinh viên không có lượt tự đếm. (c) Mục 2 của `storyboard-chung.md` ("Fragment ngoài trang ▶ … Không trang nào khác dùng fragment") chưa thêm `s01-10`, mâu thuẫn với mục 0.5. (d) Cột "Chức năng" của bảng mạch vẫn ghi "ví dụ kho một triệu tài liệu". (e) Bảng H19 ở mục 5 có nhãn "giá trị băm" trên ô chữ ký, nhưng mô tả hình ở `s01-10` không có. |
| Ưu tiên 3. `s01-09`: trả lại "mỗi tập một chữ ký", "$n$ nhỏ hơn nhiều cỡ tập" | Chưa | — | Mặt trang hầu như như cũ. Mục "Quyết định" vẫn là chữ của vòng 1 ("phương sai chuyển xuống ghi chú diễn giả"). |
| Ưu tiên 4. `s01-05`: bỏ "mã", thêm nhãn mục đích | Có | Tốt: "mỗi vị trí: một phần tử", "để đo Jaccard", "để so nhanh". | Nhãn "tập ~$50\,000$ mã" còn sót ở nửa phải H19 (`s01-10`). |
| Ưu tiên 5. H3: "hợp: 7", "`ab` ở 0 và 4", "tập giữ một", "gần trùng lớn hơn?" | Có | Rất tốt; đủ cả bốn nhãn. | "chuỗi dài: gần 1" là tùy chọn và chưa làm. Chưa gắn "không" với chiều bị hỏng (xem Ưu tiên 2 dưới đây). |
| Ưu tiên 6. `s01-08` "đầu vào bài toán 2"; `s01-11` thêm Nhận xét 05.21 vào "Nguồn" | Một nửa | `s01-08` đúng. | `s01-11` vẫn chỉ ghi "§1.2". Số "mặc định 128" nằm ở Nhận xét 05.21 (§4.4), §1.2 chỉ nói `num_perm`. |
| Ưu tiên 7. `s01-02` dòng phương sai; ghi miễn bước 10; câu nối ở `s02-00` | Chưa | — | Dòng phương sai còn nguyên. `storyboard-chung.md` mục 0.9 và bảng mạch chưa ghi mạch 1 miễn bước 10. `s02-00` nằm ngoài tệp nên không kiểm được. |

---

## Kiểm trình tự NT-DSFA-14

Mạch 1 gánh bước 1–3 của hai bài toán. Bước 4–10 nằm ở mạch 2–5, đúng như `storyboard-chung.md` mục 0.1 và 0.3.

| Bước | Bài toán 1 | Bài toán 2 | Chỗ lệch |
|---|---|---|---|
| Khung | `s01-05` | (chung) | Đạt. Thiếu "gần trùng là gì" (xem Kể lại, ý 1). |
| 1. Bài toán | `s01-06` | `s01-09` | **`s01-06`:** phát biểu yếu hơn Định nghĩa 05.1. Đầu ra không nói đó là điều kiện trên *cặp* tài liệu (đầu vào chỉ có một $D$), không đánh số hai chiều, và "vị trí" thay cho "thứ tự các đoạn". Mô hình thiếu "tính từ riêng $D$" và "$\le\ell$ phần tử". **`s01-09`:** thiếu "$n$ nhỏ hơn nhiều cỡ tập". |
| 2. Ví dụ | `s01-07` | `s01-10` | **`s01-07`:** ví dụ nêu luôn lời giải "tập 2-shingle", tức bước 5 của mạch 2, trước bước 4. Chấp nhận được vì ghi chú cũng làm vậy; chỉ cần ghi chú diễn giả nói "định nghĩa ở `s02-01`". **`s01-10`:** đúng bước, nhưng phần chữ chưa gắn với lượt bấm. |
| 3. Ứng dụng | `s01-08` | `s01-11` | Mỗi bài toán một bảng, đạt yêu cầu "nêu một lần". Lee và cộng sự, Elasticsearch có mặt ở cả hai bảng với hai vai trò khác nhau, nên không lặp. **`s01-08`:** "Việc của sinh viên: đọc … độ dài đoạn", nhưng hàng MOSS và Broder không ghi độ dài. **`s01-11`:** "mặc định 128" là chi tiết cài đặt (§4.4) kéo lên bước ứng dụng. Được, với điều kiện mạch 4 chỉ dẫn lại "$n=128$ của `s01-11`", không giới thiệu lại datasketch. |
| Xen kẽ hai bài toán | `s01-08` → `s01-09` | | Sau bước 3 của bài toán 1, trình tự nhảy sang bước 1 của bài toán 2, chưa qua bước 4 của bài toán 1. Bố cục hai bài toán cho phép điều này. Trên mặt trang, H1 lớp 4 đỡ được mối nối. Câu chuyển của ghi chú ("khi mọi tài liệu đã là tập, chi phí một cặp vẫn tăng theo kích thước tập") chưa có ở `s01-09`; nửa phải H19 bù được ở trang sau. |
| 10. Bài tập cuối mạch | — | — | Không có bài tập, và việc miễn chưa được ghi. Câu hỏi của mạch nằm giữa mạch (`s01-07`). |
| Hiện dần | `s01-05`, `s01-07` | `s01-10` | `s01-10` cần tách lượt "đếm" khỏi lượt "đáp án" (đề xuất Ưu tiên 3 dưới đây). |

---

## Đề xuất theo trang

Không đề xuất nào thêm trang: mạch 1 giữ 11 trang, phần giảng giữ 72 trang. Số đếm dưới đây là ước lượng; người viết deck đo lại bằng `deck_lint.py`.

### Ưu tiên 1: `s01-06`, khôi phục đúng phát biểu (sửa chỗ lùi)

Mặt trang đề xuất (trang chữ, trần 40):
- "**Đầu vào:** chuỗi $D$, $\ell$ ký tự."
- "**Đầu ra:** tập $S(D)$; cặp (1) nhiều đoạn chung, bất kể thứ tự: Jaccard lớn; (2) ít: nhỏ."
- "**Mô hình:** từ riêng $D$, lập một lần; $\le\ell$ phần tử dài $\le k$; $O(\ell k)$."

Số đếm khoảng 38–40. Nếu vượt trần, bỏ "lập một lần" và đặt ý đó thành nhãn "lập một lần" dưới hộp "? tập" ở H1 lớp 4.

Hiệu quả:
- Sinh viên kể được $O(\ell k)$ là "$\ell$ phần tử, mỗi phần tử $k$ ký tự".
- Có số (1), (2) để H3 gọi tới (Ưu tiên 2).
- "Thứ tự" khớp với Định nghĩa 05.1.

Sửa luôn mục "Quyết định" cho khớp mặt trang.

### Ưu tiên 2: H3 (`s01-07`), gắn "không" với chiều bị hỏng

Đổi ba nhãn cuối hàng:
- hàng (A): "không: hỏng (2)";
- hàng (B): "không: hỏng (1)";
- hàng (C): "có: đạt cả hai".

Mỗi nhãn ≤ 5 âm tiết. Cạnh "tập giữ một", thêm nhãn "tập không ghi vị trí" (5 âm tiết), để chiều (1) "bất kể thứ tự" có điểm tựa trên hình mà không cần dữ liệu mới. Khi đó dòng "Lời giải:" có thể rút gọn thành "(C), tập 2-shingle; (A) hỏng (2), (B) hỏng (1).", bớt khoảng 6 từ.

### Ưu tiên 3: H19 và mặt trang `s01-10`, tách ví dụ với kho và tách lượt đếm với đáp án

- **Tách $n$:**
  - nhãn "ví dụ: $n=2$" trên hai chữ ký;
  - dòng mặt trang đổi thành "**Giả thiết:** kho $n=256$, 1 ns mỗi phép so" (+1, thành 29).
- **Sửa nhãn sót:** "tập ~$50\,000$ mã" đổi thành "tập ~$50\,000$ phần tử".
- **Cho đọc ra $1/4$:** dưới cặp $S_1,S_3$ thêm hai nhãn "giao: d" và "hợp: a, b, d, e".
- **Cho thấy "lưu theo phần tử"** (lấp chỗ hổng của `s01-09`): trong lớp 0, dưới ba tập, thêm một dải nhỏ có nhãn "lưu theo phần tử" và năm thẻ "a: $S_1$", "b: $S_3$", "c: $S_2$", "d: $S_1,S_3$", "e: $S_3$". Đây đúng là dạng đầu vào của Định nghĩa 05.2, dùng lại ba tập sẵn có.
- **Bốn lớp thay ba:**
  - lớp 0: ba tập, dải theo phần tử, ba chữ ký;
  - lớp 1: chỉ viền đậm ô tọa độ trùng, nhãn "trùng" (sinh viên tự đếm);
  - lớp 2: $\widehat s$, $\mathrm{SIM}$, "giao/hợp", "$n$ lớn: lệch ít", *cùng fragment với dòng "Diễn giải:"*;
  - lớp 3: nửa phải (hai thanh, 579 ngày, 1,48 ngày) *cùng fragment với dòng "Giả thiết:" và "Một cặp:"*. Thêm nhãn "vẫn mọi cặp" cạnh "$5\cdot10^{11}$ cặp" để báo trước Bài 06.
- **Đồng bộ `storyboard-chung.md`:**
  - mục 0.11 và mục 5: H19 thành 3 tệp lớp, tổng 28;
  - mục 2: thêm `s01-10` vào danh sách fragment ngoài trang ▶;
  - bảng mạch: sửa cột "Chức năng";
  - bảng H19: bỏ nhãn "giá trị băm" hoặc ghi nó vào `s01-10`.

### Ưu tiên 4: `s01-05`, nói "gần trùng" là gì

- Mặt trang: "**Câu hỏi:** kho $10^6$ tài liệu $50\,000$ ký tự; đo nhanh mức giống nhau của mọi cặp để tìm tài liệu gần trùng (near-duplicate) bằng cách nào?" Số đếm từ 20 lên khoảng 26, dưới trần 30. Thuật ngữ tiếng Anh khi đó xuất hiện đúng trang mà bảng thuật ngữ ghi.
- H1 lớp 0: dưới ô kho thêm ba thẻ nhỏ "đạo văn", "trang phản chiếu", "bản tin đăng lại", lấy từ ghi chú §1.1. Mỗi thẻ ≤ 5 âm tiết. Đây là động cơ, chưa phải ứng dụng, nên không trùng với bảng `s01-08`.
- H1 lớp 4: dưới hộp "? dãy ngắn" thêm nhãn thứ hai "giữ Jaccard", để sinh viên thấy dãy ngắn không phải dãy tùy ý.

### Ưu tiên 5: `s01-09`, trả lại "$n$ nhỏ hơn nhiều"

Sửa dòng mô hình thành "**Mô hình:** $n\ll\lvert S\rvert$; một lượt; nhớ $O(nC)$; một cặp: $n$ phép so." Thêm token "$n\ll\lvert S\rvert$", đổi "bộ nhớ" thành "nhớ", nên số đếm giữ 40. Sửa mục "Quyết định" cho khớp.

"Việc của sinh viên" ở trang này trùng với `s01-10`; nên đổi thành "nêu ba ràng buộc: kỳ vọng, $n$ nhỏ, một lượt".

### Ưu tiên 6: `s01-08`, `s01-11`

- `s01-08`: đổi "Việc của sinh viên" thành "đọc đơn vị đoạn và vai trò của mỗi hệ thống", vì hàng MOSS và Broder không có độ dài.
- `s01-11`:
  - trường "Nguồn" thêm "Nhận xét 05.21 (`num_perm=128`)";
  - dòng Lee đổi thành "Lee và cộng sự 2022: chữ ký lọc cặp; Jaccard thật kiểm lại, giữ trên $0{,}8$." Câu này nối thẳng với "chỉ kỳ vọng của $\widehat s$ bằng $\mathrm{SIM}$" ở `s01-10`: vì chữ ký chỉ ước lượng nên hệ thống thật phải kiểm lại. Số đếm khoảng 39–40; nếu vượt, bỏ "2022".

### Ưu tiên 7: `s01-02` và kết mạch

- Bỏ dòng "Phương sai chỉ báo…" và chuyển nó sang trang đầu tiên của mạch 4 dùng tới nó (`s04-11`). Thay bằng "$\ell$ ký tự (MMDS: $n$)". Mục 3 của `storyboard-chung.md` khẳng định `s01-02` nêu quy ước này, nhưng mặt trang hiện chưa có. Sinh viên đọc MMDS theo dòng nguồn ở bìa sẽ cần nó.
- Ghi vào `storyboard-chung.md` mục 0.9 và bảng mạch: "mạch 1 (giới thiệu) miễn bước 10". Mở `s02-00` bằng Câu hỏi tự kiểm tra 1 của ghi chú ("$k=3$: `x` đổi mấy đoạn?") làm câu nối.

**Ngân sách trang:** mọi đề xuất là sửa chữ trong trang, nhãn hình hoặc lớp hình. Không thêm, gộp hay bỏ trang nào; phần giảng giữ 72 trang. Hình chồng lớp tăng từ 27 lên 28 tệp lớp.

---

## Chấm điểm

Điểm tăng ở bài toán 2, nhờ H19 có nhãn ngẫu nhiên và vai trò của $n$, và ở H3, nhờ có hợp 7 và nhãn bỏ trùng. Nhưng vẫn dưới 9 vì ba lý do:
- **Ý đồ của mạch, Hiểu trực quan thuật toán:** mục Kể lại còn các chỗ "không rút ra được từ trang chiếu": "gần trùng" ở `s01-04`, `s01-05`; chiều bị hỏng và "bất kể thứ tự" ở `s01-06`, `s01-07`; $n=2$ hay $256$ và "mã" ở `s01-10`; "lưu theo phần tử" ở `s01-09`.
- **Liên kết ví dụ–toán:** ý 3 chưa đủ cho $O(\ell k)$, và $p(1-p)$ không trang nào dùng.
- **Mạch dẫn dắt:** `s01-06` lùi so với vòng trước. Mục "Quyết định" của `s01-06`, `s01-09` và phần chung không khớp mặt trang.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |

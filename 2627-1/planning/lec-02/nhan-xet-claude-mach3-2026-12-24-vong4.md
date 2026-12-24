# Nhận xét của Claude CLI (thay Codex): mạch 3 "Hàm Combine và trạng thái gộp", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d2561ad` cộng thay đổi chưa commit; 10 trang (lec02-s03-00, lec02-s03-01, lec02-s03-02, lec02-s03-03, lec02-s03-04, lec02-s03-05, lec02-s03-06, lec02-s03-07, lec02-s03-08, lec02-s03-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-23-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Hàm Combine và trạng thái gộp" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec02-s03-00, lec02-s03-01, lec02-s03-02, lec02-s03-03, lec02-s03-04, lec02-s03-05, lec02-s03-06, lec02-s03-07, lec02-s03-08, lec02-s03-09), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Mình đã đọc xong 10 ảnh trang, `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`. Báo cáo đầy đủ ở dưới.

# Nhận xét bản sửa vòng 4: Mạch 3 "Hàm Combine và trạng thái gộp" (lec02-s03-00 → lec02-s03-09)

## Kể lại như sinh viên

*Mục này chỉ dựa vào ảnh và chữ trên 10 trang, cùng những gì đã học ở mạch 1–2.*

### 1. Ý đồ của phần này

Ở mạch 2, Map gửi một cặp (từ, 1) qua mạng mỗi lần gặp một từ, nên số cặp gửi $H$ bằng tổng số từ: "mèo chó mèo | chó chim" gửi 5 cặp. Phần này chèn hàm Combine ngay sau Map để cộng sẵn các cặp cùng khóa trong từng tác vụ. Ở ví dụ, số cặp gửi còn 4 mà đầu ra không đổi. Trang tính đúng chứng minh việc gộp trước không làm đổi kết quả khi phép gộp có tính kết hợp và giao hoán. Trang tiếp theo cho biết $H$ nằm giữa hai cận. Nửa sau dùng cùng ý này cho bài trung bình. Gửi trung bình cục bộ cho kết quả sai (6 chứ không phải 5), nên mỗi tác vụ gửi cặp (tổng, số phần tử) và để Reduce chia ở cuối.

Không rút ra được từ trang chiếu:
- **Vì sao Combine được gọi "0, 1 hay nhiều lần", và "lượt tràn ra đĩa" là gì** (lec02-s03-01, lec02-s03-02). Chưa trang nào nói tác vụ Map có bộ đệm. Sinh viên chép lại được câu này nhưng không hình dung được nó xảy ra thế nào.
- **Combine giúp gì cho thời gian pha và lệch tải** (lec02-s03-05). Mạch 2 vừa dạy hai khái niệm này ở lec02-s02-09 và s02-10, nhưng mạch này chỉ đo $H$.

### 2. Các phương pháp và thuật toán

**(a) Combine cho đếm từ: CHẠY-MAP-CÓ-COMBINE (lec02-s03-01 → s03-03)**
- **Ý tưởng:** trong mỗi tác vụ Map, cộng sẵn các cặp cùng từ rồi mới gửi.
- **Từng bước:**
  1. Chạy Map như cũ.
  2. Trong tác vụ đó, gom giá trị theo từng khóa.
  3. Với mỗi khóa, gọi COMBINE. Với đếm từ, COMBINE chính là REDUCE-CỘNG.
  4. Trả dãy cặp đã gộp.
  5. Phân phối, nhóm và Reduce chạy như mạch 2.
  - Ở ví dụ, reducer của mèo nhận [2] thay cho [1, 1]. Reducer của chó vẫn nhận [1, 1], vì chó nằm ở hai tác vụ.
- **Vì sao giải được vấn đề:** số cặp gửi qua mạng giảm (6 còn 2 ở s03-01, 5 còn 4 ở s03-03), còn tổng thì không đổi.
- **Khác mạch 2 ở đâu:** mỗi cặp (từ, tác vụ) gửi một cặp, thay cho mỗi lần từ xuất hiện gửi một cặp.
- **Đã kể lại được, khác vòng trước:** câu dẫn và hình ở s03-01 nay cùng dùng mèo/chó.
- **Không rút ra được từ trang chiếu:**
  - Hàm nào gọi CHẠY-MAP-CÓ-COMBINE (lec02-s03-02). Trang chỉ có chú thích "thay CHẠY-MAP ở bước chạy Map". Sinh viên phải tự ghép thứ tự nhờ bốn tiêu đề cột ở s03-03.
  - Ở s03-01, tác vụ có bốn lần mèo, trong khi văn bản $d_1$ = "mèo chó mèo" mà sinh viên đã quen chỉ có hai lần. Trang không nói đây là một tác vụ khác, dài hơn.

**(b) Tính đúng bằng bất biến (lec02-s03-04)**
- **Ý tưởng:** với mỗi khóa, phép ⊕ trên mọi giá trị đang chờ gửi không đổi khi Combine chạy.
- **Từng bước:**
  - Lúc đầu, các giá trị chờ gửi chính là những gì Map phát.
  - Combine thay một nhóm $M$ trong cùng tác vụ bằng $\bigoplus M$. Bổ đề cho biết tổng chung không đổi.
  - Nếu Combine không chạy lần nào thì các giá trị giữ nguyên.
  - Ở cuối, Reduce phát $\phi(\bigoplus L'_\kappa)=\phi(\bigoplus L_\kappa)$, đúng như khi không có Combine.
- **Đã kể lại được, khác vòng trước:** bước chốt ở cột Kết thúc, trường hợp 0 lần, và ý "trong tác vụ".
- **Không rút ra được từ trang chiếu:**
  - **Vì sao Bổ đề áp dụng được** ở cột Duy trì. Ô chỉ ghi "Bổ đề". Không có câu nào nói thay $M$ bằng $\bigoplus M$ chỉ là đổi cách nhóm, nên ⊕ của cả danh sách giữ nguyên.
  - **Trường hợp gọi nhiều lần:** không có. Trang chỉ nêu 0 lần.
  - Cụm "$L'_\kappa$: hoán vị của $L_\kappa$" khó hiểu: hoán vị của cái gì, vì sao lại là hoán vị? Sinh viên chỉ đoán được rằng các giá trị nằm rải ở nhiều tác vụ.
  - Ở dòng chó, "[1], [1]" có dấu phẩy để chỉ hai tác vụ, nhưng trang không chú thích điều đó.

**(c) Combine phát trung bình cục bộ, tức cách sai (lec02-s03-06, s03-07)**
- **Ý tưởng:** mỗi tác vụ lấy trung bình phần của mình, rồi Reduce lấy trung bình các trung bình.
- **Từng bước:** [2, 4] cho 3, [9] cho 9, rồi (3 + 9)/2 = 6 ≠ 5.
- **Vì sao sai:** kể lại được phần lớn nhờ nhãn mới "thay 2 số" và "thay 1 số". Số 3 đại diện hai số, số 9 chỉ đại diện một số, nhưng Reduce cân chúng như nhau.
- **Không rút ra được từ trang chiếu:**
  - Phép cân đúng (2·3 + 1·9)/3 = 5. Đây là bước cho thấy "gửi kèm số lượng là đủ".
  - Vì sao thẻ (6, 2) rộng hơn thẻ (9, 1): không có chú thích (s03-07).
  - Câu hỏi ở s03-06 lặp lại đúng phép tính tb(tb(2, 4), 9) = 6 của lec02-s02-01, cả đáp án nhiễu 4,25. Sinh viên trả lời bằng trí nhớ, và câu hỏi không dẫn tới ý "Reduce còn thiếu thông tin gì".

**(d) Trạng thái tổng–số lượng (lec02-s03-07 → s03-09)**
- **Ý tưởng:** gửi (tổng, số phần tử) thay cho trung bình, chỉ chia ở cuối.
- **Từng bước:**
  - Map biến mỗi số a thành (a, 1) dưới khóa chung.
  - Combine cộng riêng phần tổng và riêng phần số lượng, chưa chia: (6, 2) và (9, 1).
  - Reduce cộng tiếp thành (15, 3) rồi chia: 5.
- **Vì sao đúng:** ⊕ cộng từng thành phần nên có tính kết hợp và giao hoán, đủ giả thiết của s03-04. s03-09 thử cách chia [2] | [4, 9] và thử bỏ Combine, đều ra (15, 3).
- **Khác (c) ở đâu:** giữ lại số lượng c và dời phép chia về cuối.
- **Đã kể lại được, khác vòng trước:** vì sao ở bài này Combine khác Reduce, nhờ chú thích "REDUCE-TRUNG-BÌNH chia nên không làm Combine" ở s03-08.
- Vì sao Map phát (a, 1) chứ không phát a: kể lại được nhờ chú thích "Combine có thể không chạy".

### 3. Các công thức chính

- **lec02-s03-04**
  - Kể lại được:
    - ⊕ gộp hai giá trị (đếm từ là +).
    - $\bigoplus L$ gộp cả danh sách.
    - φ là bước cuối của Reduce (đếm từ giữ nguyên).
    - $M$ là nhóm trong một tác vụ, bị thay bằng $\bigoplus M$.
    - $L'_\kappa$ là các giá trị chờ gửi.
    - $\bigoplus L'_\kappa=\bigoplus L_\kappa$ nghĩa là gộp bớt không làm đổi tổng.
    - $\phi(\bigoplus L'_\kappa)=\phi(\bigoplus L_\kappa)$ nghĩa là Reduce ra như cũ.
  - Không rút ra được: các ô số không ghi giá trị ⊕. Sinh viên phải tự cộng mới thấy cột Khởi tạo "[1, 1]" và cột Duy trì "[2]" cùng có ⊕ = 2, tức là thấy bất biến hiện ra bằng số.
- **lec02-s03-05:** $\sum_p|\mathcal K(Z_p)|\le H\le|Z|$
  - (1) là số khóa khác nhau ở tác vụ p. Mỗi tác vụ phải gửi ít nhất một cặp cho mỗi khóa nó có, vì "không gộp qua hai tác vụ".
  - (2) là số cặp Map phát. Combine phát một cặp cho một nhóm, nên không bao giờ thêm cặp.
  - Hai số 4 và 5 khớp với s03-03. Tốt nhất là $m$, xấu nhất là $|Z|$.
  - **Không rút ra được:** $H$ rơi vào đâu giữa hai cận khi Combine chạy nhiều lần. Dòng "tác vụ 1 bỏ Combine" thực ra là trường hợp "gọi 0 lần", nhưng trang không nói vậy. Ca tốt nhất bằng $m$ ngầm giả định mọi tác vụ khác rỗng.
- **lec02-s03-06:** $\mu=(2+4+9)/3$; "không Combine $H=n$, Combine $\le m$". Kể lại được.
- **lec02-s03-07:** $(s,c)\oplus(s',c')=(s+s',c+c')$ cộng riêng tổng và riêng số lượng; $\phi=s/c$ chia ở cuối; $(3+9)/2=6\ne5$ là phản ví dụ. Kể lại được. Còn thiếu phép cân nêu ở 2(c).
- **lec02-s03-08**
  - "$n-1$ phép ⊕: $|X_p|-1$ ở tác vụ p, còn lại ở Reduce" và "mỗi trạng thái hai số": kể lại được.
  - s03-09 không ghi số phép ⊕ (1, 0, 1) để sinh viên đối chiếu, cũng không ghi $H$ = 3 → 2.
  - Tác vụ rỗng cho $|X_p|-1=-1$.

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Đã làm (trang) | Mức | Còn thiếu |
|---|---|---|---|
| Đ1. Gộp s03-06 vào s03-07; câu hỏi mới; trọng số | s03-07 thêm nhãn "thay 2 số", "thay 1 số" và hai tiêu đề nhánh "chia sớm", "gửi trạng thái". s03-08 thêm "REDUCE-TRUNG-BÌNH chia nên không làm Combine", đúng ý bấm 4 của Đ1 | Một phần (~35%) | Chưa gộp trang. Câu hỏi cũ, lặp lec02-s02-01. Chưa có phép cân (2·3 + 1·9)/3. Độ rộng thẻ chưa có chú thích. Dấu "." lạc dòng dưới $\phi(6,2)=3$ vẫn còn (thấy rõ trong ảnh). s03-07 chưa hiện dần. Nhánh trái chưa gọi tên "dùng REDUCE-TRUNG-BÌNH làm Combine" |
| Đ2. Khớp và neo s03-01 | Câu dẫn và hình cùng dùng mèo/chó: 4 (mèo, 1), 2 (chó, 1) → (mèo, 4), (chó, 2), "6 cặp còn 2" | Phần lớn (~70%) | Chưa có dòng Bổ đề "được phép gộp vì ⊕ kết hợp, giao hoán". Thẻ đã xếp sẵn theo cột khóa, nên bước "gom theo khóa" bị ẩn |
| Đ3. Hoàn tất bất biến s03-04 | Cột Kết thúc có $\phi(\bigoplus L'_\kappa)=\phi(\bigoplus L_\kappa)$. Đổi $G$ thành $M$. Thêm "trong tác vụ". Cột Duy trì có "0 lần: $L'_\kappa=L_\kappa$" | Phần lớn (~65%), làm tốt nhất vòng này | Duy trì chỉ ghi "Bổ đề", không nói vì sao áp dụng được. Thiếu "nhiều lần". Khởi tạo vẫn ghi "hoán vị". Chưa ghi ⊕ trong từng ô. Chưa hiện dần |
| Đ4. Đánh giá đủ ba mặt, hình trục số $H$ (s03-05) | Không | Chưa làm | Trang giữ nguyên |
| Đ5. Bài tập cuối mạch | Không | Chưa làm | Mạch vẫn kết thúc ở ví dụ chạy tay |
| Đ6. Nối dây Combine, lưu ý cài đặt (s03-02, s03-08) | Không | Chưa làm | Không có hàm gọi; hai vòng tách nhau; s03-08 vẫn cắm Combine bằng chú thích; $|X_p|-1$ chưa sửa |
| Đ7. Chạy tay lộ chi phí và bất biến (s03-03, s03-09) | Không | Chưa làm | s03-03: mũi tên vẫn cắt chéo, chưa có $C$; dòng cuối "H: 5 cặp còn 4; đầu ra như cũ" lặp đúng hai nhãn trong hình. s03-09: không cột bất biến, không $H$, không đếm phép ⊕ |

**Tổng quát:**
- Vòng này động tới 4 trên 7 đề xuất (Đ1, Đ2, Đ3 và một ý của Đ1 nằm ở s03-08). Các sửa đổi đều nhắm đúng chỗ "không rút ra được": lệch ví dụ, bước chốt, trọng số, Combine ≠ Reduce. Mỗi chỗ được sửa bằng một nhãn hoặc một dòng, và sửa tốt.
- Ba đề xuất cần thêm trang, thêm hình hoặc thêm lượt bấm (Đ4, Đ5, Đ7) và đề xuất về mã giả (Đ6) vẫn chưa làm. Đây là lý do điểm Mạch dẫn dắt và Từ lý thuyết đến thuật toán gần như không đổi.

---

## Nhận xét theo trang

| Trang | Điểm tốt | Vấn đề còn lại |
|---|---|---|
| lec02-s03-00 | Tiêu đề phụ báo trước cả hai nửa | — |
| lec02-s03-01 | Ví dụ mèo/chó nhất quán. Dải năm ô có "chèn sau Map". Nhãn "6 cặp còn 2" | Chưa nêu lý do được phép gộp (Bổ đề). "0, 1 hay nhiều lần" chưa có hình ảnh. Không nói tác vụ này khác $d_1$ |
| lec02-s03-02 | Có Đầu vào, Đầu ra. Câu "mã giả gọi một lần mỗi khóa" đặt cạnh câu Hadoop, cho thấy khác biệt | Thiếu hàm gọi. Hai vòng (dòng 2–3, dòng 4) tách nhau. "Tràn ra đĩa" chưa giải thích. Lưu ý cài đặt đứng trước ví dụ và chưa nêu hệ quả |
| lec02-s03-03 | Bốn lớp hiện dần. Nhãn dòng mã giả. "gộp mèo" / "không gộp". "4 cặp gửi" màu xanh lam của $H$ | Hai mũi tên cắt chéo cùng nét đậm. Dòng cuối lặp nhãn trong hình. Chưa có $C=I+H$: 10 → 9 |
| lec02-s03-04 | Bước chốt đã có. "Trong tác vụ", "0 lần". Hai dòng số | Duy trì quá gọn. Thiếu "nhiều lần". "Hoán vị" khó hiểu. Không ghi ⊕ từng ô. Không hiện dần |
| lec02-s03-05 | Hai cận rõ, có giả thiết. Câu "không gộp qua hai tác vụ" hay | Chỉ đo $H$; thiếu thời gian, bộ nhớ, ca trung bình. "Bỏ Combine" chưa gọi là "0 lần". Thiếu trường hợp nhiều lần. Không hiện dần |
| lec02-s03-06 | Bài toán có Đầu vào, Đầu ra, động cơ $H$ | Câu hỏi lặp lec02-s02-01. Trang thưa |
| lec02-s03-07 | Hình hai nhánh nay có nhãn trọng số "thay 2 số / thay 1 số", mạnh nhất mạch | Toàn bộ hiện cùng lúc. Dấu "." lạc dòng. Độ rộng thẻ không chú thích. Nhãn "thay 1 số" đặt sát vạch chia, dễ đọc nhầm sang nhánh phải. Thiếu phép cân |
| lec02-s03-08 | Chú thích "Combine có thể không chạy" và "REDUCE-TRUNG-BÌNH chia nên không làm Combine" | Lời gọi không có tham số Combine. $|X_p|-1$ âm khi tác vụ rỗng. "$H\le m$" thực ra là số tác vụ khác rỗng |
| lec02-s03-09 | Hiện từng dòng. Thử cách chia khác, thử bỏ Combine, quy về giả thiết | Không thấy bất biến (15, 3) chạy qua các dòng. Không ghi $H$. Không đếm phép ⊕ để đối chiếu s03-08 |

---

## Kiểm trình tự NT-DSFA-14

**Cách xếp loại:**
- Combine là **cải tiến** của đếm từ, đi vòng rút gọn: ý tưởng (s03-01), mã giả (s03-02), ví dụ chạy tay (s03-03), tính đúng (s03-04), lượng truyền (s03-05).
- Trang chứng minh là hợp lý, vì lec02-s01-03 đặt mục tiêu "chứng minh tính đúng của … hàm Combine".
- Trung bình là **thuật toán phụ**, cũng đi vòng rút gọn: bài toán (s03-06), ý tưởng (s03-07), mã giả và độ phức tạp (s03-08), ví dụ chạy tay (s03-09).
- Mạch không nêu lại ứng dụng, đúng quy tắc.

**Các chỗ lệch (còn nguyên từ vòng trước, trừ khi ghi khác):**
1. **Tính chất đến sau ý tưởng, mã giả và ví dụ.** Lý do được phép gộp trước là Bổ đề ở lec02-s02-01, nhưng s03-01 không nhắc tới. Bổ đề chỉ xuất hiện ở s03-04.
2. **Mã giả chưa có hàm gọi** (s03-02, s03-08). Trong bài đang có hai cách cắm Combine:
   - chú thích "▷ có Combine: …" ở s03-08 và lec02-s04-03;
   - gọi thẳng CHẠY-MAP-CÓ-COMBINE ở lec02-s05-02.
3. **Phần cài đặt chỉ có một câu, và đứng trước ví dụ** (s03-02). Câu đó cũng không nêu hệ quả cho người viết hàm: đầu ra Combine phải cùng dạng với đầu ra Map, và Combine không được giả định mình chạy đúng một lần. s03-08 có ý này, nhưng chỉ ngầm qua chú thích.
4. **Đánh giá Combine chỉ có $H$** (s03-05): thiếu thời gian, bộ nhớ, ca trung bình. Combine chính là lời giải cho lệch tải ở lec02-s02-10, nhưng mạch không nối hai điều này.
5. **Câu hỏi của thuật toán phụ không dẫn tới ý tưởng** (s03-06).
6. **Không có bài tập cuối mạch.** Mạch 2, 4, 6, 7 đều có.
7. **Hiện dần chưa đều.** s03-04, s03-05, s03-07, s03-08 hiện toàn bộ ngay. s03-07 gánh cùng lúc lời giải, phản ví dụ, ý tưởng và công thức.
8. Không tính là lệch: dòng độ phức tạp nằm giữa mã giả (s03-08) và ví dụ (s03-09). Vòng rút gọn cho phép thứ tự này.

---

## Đề xuất (ưu tiên giảm dần)

**Ngân sách trang.**
- Phần giảng đang ở đúng trần 72 trang, trong đó mạch 3 có 10 trang.
- Chỉ có **một trang mới**: trang bài tập (Đ5). Trang này được bù bằng cách **gộp lec02-s03-06 vào lec02-s03-07** (Đ4). Mạch giữ nguyên 10 trang.
- Mọi đề xuất khác là sửa trong trang.

### Đ1. Cho "0, 1, nhiều lần" một hình ảnh, kèm đánh giá ba mặt (lec02-s03-05)

Đây là chỗ "không rút ra được" lâu nhất, có từ nhận xét vòng trước. Đề xuất:

- **Thay dòng "tác vụ 1 bỏ Combine" bằng hình trục số $H$**, dùng lại tác vụ 6 cặp của s03-01, xếp theo thứ tự phát: mèo, chó, mèo | mèo, chó, mèo.
  - Vạch **2** = $|\mathcal K|$, nhãn "Combine một lần trên cả tác vụ: (mèo, 4), (chó, 2)" (cận dưới).
  - Vạch **4**, nhãn "bộ đệm 3 cặp, tràn 2 lần: (mèo, 2), (chó, 1) | (mèo, 2), (chó, 1)" (Combine nhiều lần).
  - Vạch **6** = $|Z|$, nhãn "Combine 0 lần" (cận trên).
  - Chú thích dưới trục: "bộ đệm Map đầy thì ghi ra đĩa (tràn); Combine chạy trên từng lượt tràn."
- Giữ ví dụ $d_1$, $d_2$ thành một dòng: "4 (Combine đủ), 5 (tác vụ 1 Combine 0 lần)".
- Sửa ca tốt nhất thành "$m$ (mọi tác vụ khác rỗng)".
- Thêm ba dòng, hiện theo lượt bấm:
  - **Thời gian:** "Map làm thêm $|Z_p|-|\mathcal K(Z_p)|$ phép cộng, song song trên m máy. Reducer của từ nhiều nhất nhận ≤ m giá trị thay cho $c(w^\ast)$: giảm lệch tải ở lec02-s02-10."
  - **Bộ nhớ:** "mỗi tác vụ giữ một tổng tạm cho mỗi khóa đang có trong bộ đệm."
  - **Trung bình:** "văn bản thật lặp từ phổ biến nên $H$ gần cận dưới (6 → 2 ở s03-01)."

### Đ2. Làm cột Duy trì kể được (lec02-s03-04)

- **Duy trì:** "thay $M$ (cùng tác vụ) bằng $\bigoplus M$ chỉ đổi cách nhóm; Bổ đề: ⊕ cả danh sách không đổi. 0 lần: không bước nào. Nhiều lần: nhiều bước, bước nào cũng giữ."
- **Khởi tạo:** thay "hoán vị của $L_\kappa$" bằng "chưa gộp: đúng các giá trị Map phát, rải ở các tác vụ".
- **Ghi ⊕ vào từng ô số**, để bất biến hiện ra bằng số:
  - mèo: "[1, 1] (⊕ = 2)" → "[2] (⊕ = 2)" → 2.
  - chó: "tác vụ 1: [1] · tác vụ 2: [1] (⊕ = 2)" → không đổi → 2. Ghi rõ tên tác vụ thay cho dấu phẩy.
- Hiện dần ba cột qua ba lượt bấm.

### Đ3. Neo Bổ đề và nối dây Combine (lec02-s03-01, s03-02, s03-08)

- **s03-01:** thêm một dòng dưới định nghĩa: "Được phép nhờ Bổ đề (lec02-s02-01): ⊕ kết hợp, giao hoán, nhóm theo cách nào tổng cũng như nhau." Dòng này sửa lệch trình tự số 1. Thêm nhãn nhỏ "tác vụ của một văn bản dài" trên khung tác vụ, để sinh viên không nhầm với $d_1$.
- **s03-02:**
  - Thêm dòng gọi: "CÔNG-VIỆC-CÓ-COMBINE(X, MAP, COMBINE, REDUCE, m, r, h): như CÔNG-VIỆC-MAPREDUCE (lec02-s02-03), dòng 3 gọi CHẠY-MAP-CÓ-COMBINE."
  - Gộp thành một vòng: "2 $Z'_p$ ← dãy rỗng; 3 với mỗi khóa κ của $Z_p$: 4 $M_\kappa$ ← các giá trị của κ trong $Z_p$; 5 nối COMBINE(κ, $M_\kappa$) vào $Z'_p$; 6 trả $Z'_p$".
- **Lưu ý cài đặt:** chuyển hai câu cuối của s03-02 xuống chân s03-03, sau ví dụ, gắn nhãn "Lưu ý cài đặt": "Hadoop gọi Combine trên mỗi lượt tràn bộ đệm (nhiều lần) hoặc bỏ qua (0 lần), nên đầu ra Combine phải cùng dạng với đầu ra Map và không được giả định mình chạy một lần; Spark `reduceByKey` tự gộp phía Map." Thay bằng câu này dòng "H: 5 cặp còn 4; đầu ra như cũ" hiện đang lặp nhãn trong hình.
- **s03-08:**
  - Lời gọi thành "CÔNG-VIỆC-CÓ-COMBINE(X, MAP-TRẠNG-THÁI, COMBINE-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH, m, r, h)".
  - Sửa thành "$|X_p|-1$ ở mỗi tác vụ khác rỗng" và "$H$ ≤ số tác vụ khác rỗng ≤ m".

### Đ4. Gộp lec02-s03-06 vào lec02-s03-07, đổi câu hỏi, hiện dần

Tiêu đề trang gộp: "Trung bình: Combine nên phát gì?"
- **Lượt 0** (nội dung s03-06 rút gọn):
  - Bài toán: $n\ge1$ số chung khóa, ví dụ [2, 4] | [9], μ = 5.
  - Động cơ: "Không Combine: $H$ = 3. Muốn mỗi tác vụ gửi một cặp: $H$ ≤ 2."
  - **Câu hỏi mới:** "Tác vụ 1 gửi 3, tác vụ 2 gửi 9. Reduce cần biết thêm gì để ra 5? (A) không cần gì (B) mỗi số thay cho mấy phần tử (C) số lớn nhất mỗi tác vụ."
- **Bấm 1:** nhánh trái, nhãn "dùng REDUCE-TRUNG-BÌNH làm Combine: chia sớm". (3 + 9)/2 = 6 ≠ 5.
- **Bấm 2:** "Lời giải: (B)". Hiện phép cân (2·3 + 1·9)/3 = 5 ngay dưới hai nhãn "thay 2 số", "thay 1 số". Dời nhãn "thay 1 số" sang trái thẻ 9, xa vạch chia.
- **Bấm 3:** nhánh phải (6, 2), (9, 1) → (15, 3) → 5, cùng công thức ⊕, φ ở cột phải.
  - Bỏ cách mã hóa c bằng độ rộng thẻ. Thay bằng chấm tròn dưới thẻ: (6, 2) có hai chấm, (9, 1) có một chấm, chú thích "số chấm = c".
  - Chuyển dòng "(2, 1) ⊕ (4, 1) = (6, 2)" vào hình, dưới thẻ (6, 2).
  - Xóa dấu "." lạc dòng.

### Đ5. Trang mới lec02-s03-10: Bài tập cuối mạch (dùng chỗ Đ4 giải phóng)

- **Câu hỏi:** "Điểm trung bình theo lớp. Map nhận (lớp, điểm). Tác vụ 1: (A, 8), (B, 6), (A, 6); tác vụ 2: (A, 7), (B, 9). Nêu Map, Combine, Reduce; chạy tay; tính $H$ khi không có và khi có Combine."
- **Lời giải, hiện dần:**
  - Map phát (lớp, (điểm, 1)).
  - Combine: tác vụ 1 ra (A, (14, 2)), (B, (6, 1)); tác vụ 2 ra (A, (7, 1)), (B, (9, 1)).
  - Reduce: A cộng thành (21, 3) rồi chia ra 7; B cộng thành (15, 2) rồi chia ra 7,5.
  - $H$: 5 → 4, bằng cận dưới $\sum_p|\mathcal K(Z_p)|=2+2$.
- **Vì sao bài này:** ghép cả hai nửa của mạch, khóa theo nhóm (đếm từ) và trạng thái gộp (trung bình), rồi dùng lại cận ở s03-05.
- Dòng cuối dẫn sang Bài tập 02.6 (lec02-s09-01).

### Đ6. Chạy tay làm lộ chi phí và bất biến (lec02-s03-03, s03-09)

- **s03-03:**
  - Mũi tên tới tác vụ Reduce 0 vẽ nét liền, tới tác vụ Reduce 1 vẽ nét đứt, để hai đường cắt nhau vẫn đọc được.
  - Ghi mờ "mạch 2: mèo [1, 1]" cạnh ô "mèo: [2]".
  - Ở bấm 4, ghi "$C=I+H$: 10 → 9 (lec02-s02-08)".
- **s03-09:**
  - Thêm cột "⊕ mọi giá trị chờ gửi": (15, 3) ở mọi dòng, từ sau dòng Map thứ hai. Đây là bất biến của s03-04 hiện ra bằng số.
  - Thêm cột "phép ⊕": 0, 0, 1, 0, 1, tổng 2 = n − 1, khớp s03-08.
  - Dòng Reduce ghi "$H$ = 2 (không Combine: 3)".

---

## Chấm điểm

**Phần đã tiến bộ:**
- s03-01 hết lệch ví dụ.
- s03-04 có bước chốt và trường hợp 0 lần.
- s03-07 có nhãn trọng số.
- s03-08 nói rõ vì sao Combine khác Reduce.
- Hai chỗ "không rút ra được" của vòng trước nay đã kể lại được: Combine ≠ Reduce và lệch ví dụ ở s03-01.

**Vì sao ba tiêu chí có điều kiện vẫn dưới 9:** mục Kể lại còn chỗ "không rút ra được" ở:
- lec02-s03-01 và s03-02: 0, 1, nhiều lần và lượt tràn;
- lec02-s03-04: vì sao Bổ đề áp dụng được, trường hợp nhiều lần;
- lec02-s03-05: $H$ khi Combine chạy nhiều lần, thời gian và lệch tải;
- lec02-s03-07: phép cân, mã hóa bằng độ rộng thẻ.

Ý 3 chưa đủ ở s03-04 (⊕ từng ô) và s03-05.

**Các tiêu chí còn lại:**
- Mạch dẫn dắt và Từ lý thuyết đến thuật toán chưa đổi: không có bài tập cuối mạch, không có hàm gọi, Bổ đề chưa neo ở đầu mạch.
- Trực quan hóa chưa đổi: các nhãn mới có ích, nhưng không có hình mới và bốn trang vẫn hiện toàn bộ ngay.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,0 |

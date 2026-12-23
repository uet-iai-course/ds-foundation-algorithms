# Nhận xét của Claude CLI (thay Codex): mạch 3 "Hàm Combine và trạng thái gộp", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d163b2b` cộng thay đổi chưa commit; 10 trang (lec02-s03-00, lec02-s03-01, lec02-s03-02, lec02-s03-03, lec02-s03-04, lec02-s03-05, lec02-s03-06, lec02-s03-07, lec02-s03-08, lec02-s03-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Tôi đã đọc 10 ảnh trang, `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`. Báo cáo ở dưới.

# Nhận xét bản sửa: Mạch 3 "Hàm Combine và trạng thái gộp" (lec02-s03-00 → lec02-s03-09)

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 10 trang của mạch này, cùng những gì đã học ở mạch 1–2.)*

### 1. Ý đồ của phần này

Ở mạch 2, mỗi lần gặp một từ thì Map gửi một cặp qua mạng. Với "mèo chó mèo | chó chim" là 5 cặp, và số cặp gửi chính là $H$ trong $C=I+H$. Phần này cho hàm Combine cộng trước các cặp cùng khóa ngay trong tác vụ Map: 5 cặp còn 4, đầu ra không đổi. Phần này chứng minh việc gộp trước là đúng khi phép gộp có tính kết hợp và giao hoán, rồi đo xem $H$ còn lại nằm giữa hai cận nào. Nửa sau cho thấy trung bình không gộp trước theo kiểu đó được: lấy trung bình của các trung bình ra 6 chứ không ra 5. Cách sửa là gửi cặp (tổng, số phần tử) và chỉ chia ở bước cuối.

Không rút ra được từ trang chiếu:
- **Vì sao bài trung bình cần Combine** (để $H$ giảm từ $n$ xuống $\le m$) (lec02-s03-06). Lý do này chỉ xuất hiện ở lec02-s03-08, sau khi bài đã giải xong. Trang lec02-s03-06 hỏi "tác vụ gửi trung bình cục bộ" nhưng không nói vì sao tác vụ phải gửi giá trị đã gộp.
- **Vì sao hệ thống gọi Combine "0, 1 hay nhiều lần"**, và mỗi trường hợp xảy ra khi nào (lec02-s03-01, lec02-s03-02). Trang chỉ nêu điều này như một sự thật.

### 2. Các phương pháp và thuật toán

**(a) Combine cho đếm từ: CHẠY-MAP-CÓ-COMBINE (lec02-s03-01 → s03-03)**
- **Ý tưởng:** trong mỗi tác vụ Map, cộng sẵn các cặp cùng từ rồi mới gửi.
- **Từng bước:**
  1. Chạy Map như cũ trên phần dữ liệu của tác vụ.
  2. Chỉ trong tác vụ đó, gom các giá trị theo từng từ.
  3. Với mỗi từ, gọi Combine. Ở đây Combine chính là hàm cộng của Reduce, nên mỗi từ cho một cặp (từ, tổng).
  4. Gửi dãy cặp đã gộp thay cho dãy cũ.
  5. Phân phối, nhóm và Reduce chạy như mạch 2. Chỉ khác là reducer của mèo nhận [2] chứ không nhận [1, 1].
- **Vì sao giải được vấn đề:** ít cặp đi qua mạng hơn, mà tổng không đổi.
- **Khác mạch 2 ở đâu:** trước đây gửi một cặp cho mỗi lần gặp từ; nay gửi một cặp cho mỗi từ trong mỗi tác vụ. "chó" có ở hai tác vụ nên vẫn đi hai cặp.
- **Không rút ra được từ trang chiếu:**
  - Hàm nào gọi CHẠY-MAP-CÓ-COMBINE (lec02-s03-02). Chú thích "thay CHẠY-MAP ở bước chạy Map" buộc sinh viên tự mở lại lec02-s02-03 và tự sửa dòng 3. Trang không có Đầu ra.
  - lec02-s03-08 lại gọi CÔNG-VIỆC-MAPREDUCE, một hàm không có tham số Combine, và cắm Combine vào bằng một chú thích.
  - Câu dẫn của lec02-s03-01 nói "(mèo, 1) hai lần", nhưng hình vẽ (the, 1) và (a, 1). Sinh viên không biết nên nhìn vào ví dụ nào.

**(b) Tính đúng bằng bất biến (lec02-s03-04)**
- **Ý tưởng:** phép ⊕ trên mọi giá trị còn chờ gửi của một khóa không đổi khi Combine chạy.
- **Từng bước:**
  - Lúc Map vừa phát, danh sách chờ gửi đúng bằng những gì Map phát.
  - Mỗi lần Combine thay một nhóm bằng tổng của nhóm đó, tổng chung vẫn giữ nguyên.
  - Cuối cùng Reduce áp bước cuối φ lên tổng ấy.
  - Ví dụ: mèo [1, 1] → [2] → 2. Chó [1], [1] không gộp được nhưng vẫn ra 2.
- **Không rút ra được từ trang chiếu:**
  - Vì sao "gộp nhóm nào: tổng giữ". Trang không nhắc Bổ đề ở lec02-s02-01.
  - Với đếm từ thì ⊕ và φ là gì (cộng và hàm đồng nhất). Sinh viên phải đoán từ cột số.
  - Reduce nhận cái gì. Cột Kết thúc nhảy thẳng tới $\phi(\bigoplus L_\kappa)$. Bước then chốt bị bỏ qua: "Reduce nhận $L'_\kappa$, phát $\phi(\bigoplus L'_\kappa)$, và theo bất biến thì bằng $\phi(\bigoplus L_\kappa)$".
  - Tên $L'_\kappa$ được định nghĩa là "chờ gửi **sau** Combine", nhưng ở cột Khởi tạo nó là danh sách khi Combine chưa chạy. Trang cũng không nói $L'_\kappa$ trải trên mọi tác vụ, trong khi dòng chó có hai danh sách.
  - Gọi 0 lần hay nhiều lần ứng với gì trong ba cột. Sinh viên phải tự suy.

**(c) Combine phát trung bình cục bộ, cách sai (lec02-s03-06, s03-07)**
- **Ý tưởng:** mỗi tác vụ tự lấy trung bình phần của mình, Reduce lấy trung bình các trung bình.
- **Từng bước:** [2, 4] cho 3, [9] cho 9, rồi (3 + 9)/2 = 6 ≠ 5.
- **Vì sao sai:** trang chỉ có nhãn "chia quá sớm, mất số lượng".
- **Không rút ra được từ trang chiếu:**
  - Cơ chế trọng số. Số 3 thay cho *hai* số, số 9 thay cho *một* số. Phép tính đúng là (2·3 + 1·9)/3 = 5.
  - Độ rộng thẻ mã hóa c, nhưng không có chú thích nào nói vậy (lec02-s03-07).
  - Trang không nối lại với lec02-s02-01, nơi trung bình đã được chỉ ra là không kết hợp, và nơi 6 và 4,25 đã được tính sẵn.

**(d) Trạng thái tổng–số lượng (lec02-s03-07 → s03-09)**
- **Ý tưởng:** gửi (tổng, số phần tử) thay cho trung bình, và chỉ chia ở cuối.
- **Từng bước:**
  - Map biến mỗi số thành (số, 1), tất cả dưới một khóa chung.
  - Combine ở mỗi tác vụ cộng riêng phần tổng và riêng phần số lượng: (6, 2) và (9, 1).
  - Reduce cộng tiếp thành (15, 3) rồi mới chia: 5.
- **Vì sao đúng:** cộng từng thành phần có tính kết hợp và giao hoán, nên đủ giả thiết của lec02-s03-04. lec02-s03-09 đổi cách chia và bỏ Combine, đều vẫn ra (15, 3).
- **Khác (c) ở đâu:** giữ lại số lượng, dời phép chia về cuối.
- Vì sao Map phát $(a_i, 1)$ chứ không phát $a_i$: rút ra được từ chú thích "Combine có thể không chạy" ở lec02-s03-08.
- **Không rút ra được từ trang chiếu:**
  - Vì sao không dùng luôn REDUCE-TRUNG-BÌNH làm Combine, như đếm từ đã dùng REDUCE-CỘNG. Quy tắc "Combine phát ⊕G, Reduce phát φ(⊕L)" chỉ nằm trong một gạch đầu dòng giả thiết ở lec02-s03-04 và không được nhắc lại ở đây.
  - Chú thích "dãy rỗng: đầu ra rỗng" mâu thuẫn với "Đầu vào: $n\ge1$" trên cùng trang, và với "L khác rỗng" ở lec02-s02-04 (lec02-s03-08).

### 3. Các công thức chính

- **lec02-s03-04**
  - Đã kể được: ⊕ là phép gộp hai giá trị; $\bigoplus L$ là gộp cả danh sách; φ là bước cuối của Reduce; G là một nhóm chờ gửi; $\bigoplus L'_\kappa=\bigoplus L_\kappa$ nghĩa là gộp bớt không làm đổi tổng.
  - **Không rút ra được:** ⊕ và φ cụ thể của đếm từ; bước "Reduce nhận $L'_\kappa$" (xem 2(b)).
  - Tên G trùng với $G_z$ ở mạch 2, là nhóm của tác vụ Reduce.
- **lec02-s03-05:** $\sum_p|\mathcal K(Z_p)|\le H\le|Z|$
  - Cận dưới: mỗi tác vụ phải gửi ít nhất một cặp cho mỗi từ nó có, vì "Combine không gộp qua hai tác vụ".
  - Cận trên: Combine phát một cặp cho mỗi nhóm nên không thêm cặp; nếu không có Combine thì $H$ đúng bằng số cặp Map phát.
  - Hai số 4 và 5 khớp với lec02-s03-03. Kể lại được.
  - **Không rút ra được:**
    - Khi Combine chạy nhiều lần trên từng phần bộ đệm thì $H$ rơi vào đâu giữa hai cận. Bảng chỉ có hai thái cực, "đủ" và "bỏ".
    - Combine được gì về thời gian và bộ nhớ.
- **lec02-s03-07:**
  - Kể lại được: $(s,c)\oplus(s',c')$ cộng riêng tổng, cộng riêng số lượng; $\phi=s/c$ chia ở cuối; $(3+9)/2=6\ne5$ là phản ví dụ.
  - **Không rút ra được:** cách tính có trọng số (xem 2(c)).
- **lec02-s03-08:** "không Combine $H=n$, có Combine $H\le m$; $n-1$ phép ⊕, một phép chia".
  - **Không rút ra được:** $n-1$ phép ⊕ chia giữa Map và Reduce thế nào. Với ví dụ 2, 4, 9 là 1 phép ở Map và 1 phép ở Reduce.
  - $H\le m$ chỉ đúng khi Combine chạy đủ trên cả tác vụ. Điều này ngầm mâu thuẫn với "0, 1 hay nhiều lần" và với hàng "Combine đủ" của lec02-s03-05.

---

## Đối chiếu với nhận xét trước

*Tôi so mặt trang hiện tại với những gì nhận xét trước mô tả.*

| Đề xuất trước | Đã làm (trang) | Mức | Còn thiếu |
|---|---|---|---|
| Đ1. Thống nhất cách cắm Combine | lec02-s03-02 có thêm câu "Mã giả gọi COMBINE một lần mỗi khóa; hệ thống thật gọi 0, 1 hay nhiều lần" | Gần như chưa làm | lec02-s03-02 vẫn thiếu Đầu ra, thiếu hàm gọi, vẫn hai vòng lặp tách nhau. lec02-s03-08 vẫn gọi CÔNG-VIỆC-MAPREDUCE kèm chú thích, vẫn có "dãy rỗng" |
| Đ2. Làm rõ bất biến | Bỏ $W_\kappa$, thay bằng $L'_\kappa$ có định nghĩa trên trang. Ô Khởi tạo "$L'_\kappa=L_\kappa$: Map vừa phát" cho $L_\kappa$ một nghĩa. Giả thiết tách thành hai gạch, gạch 2 nêu "Combine thay G bằng ⊕G" | Một phần, khoảng ⅓ | Chưa nhắc Bổ đề, chưa ghi ⊕ và φ của đếm từ, chưa có bước "Reduce nhận $L'_\kappa$", chưa có hình, chưa hiện dần. Chữ "sau Combine" lệch với ô Khởi tạo |
| Đ3. Bổ sung đánh giá | Bỏ cột "Cộng thêm ở Map" (cột chưa được giải thích) thay vì giải thích nó. Thêm "Giả thiết: Combine phát một cặp, cùng khóa", giúp cận trên đứng vững | Ít | Thiếu thời gian (lệch tải lec02-s02-10), bộ nhớ, ca trung bình, $H$ trung gian khi Combine chạy nhiều lần. Chưa đổi tên dòng "bỏ Combine". Chưa hiện dần |
| Đ4. Gộp s03-06 vào s03-07, đổi câu hỏi | Không | Chưa làm | Câu hỏi vẫn có đáp án đã tính sẵn ở lec02-s02-01. Dấu "." lạc dòng vẫn còn dưới $\phi(6,2)=3$. Độ rộng thẻ vẫn không có chú thích. Chưa có lý giải trọng số |
| Đ5. Bài tập cuối mạch | Không | Chưa làm | Mạch vẫn kết thúc bằng ví dụ chạy tay |
| Đ6. Neo ý tưởng vào tính chất, khớp ví dụ | Tiêu đề phụ lec02-s03-00 viết lại: nêu đúng điều kiện "kết hợp và giao hoán", hết mâu thuẫn "theo khóa" | Một phần | Tiêu đề phụ không báo nửa sau (trung bình). lec02-s03-01 vẫn lệch mèo/the. Chưa nhắc Bổ đề. Chưa giải thích "0, 1, nhiều lần" |
| Đ7. Lưu ý cài đặt | Không | Chưa làm | Không có dòng cài đặt nào |
| Đ8. Chạy tay làm lộ bất biến và chi phí | Không | Chưa làm | lec02-s03-03 vẫn có mũi tên cắt chéo, chưa có $C$: 10 → 9. lec02-s03-09 chưa có cột bất biến, chưa có hàng $H$. Dòng chi phí vẫn nằm ở lec02-s03-08 |

**Tổng quát:** hai trong tám đề xuất làm được một phần (Đ2, Đ6). Ba sửa đổi làm tốt: tiêu đề phụ mới, $L'_\kappa$ có định nghĩa, và giả thiết "phát một cặp" ở lec02-s03-05. Phần lớn chỗ "không rút ra được" của lần trước vẫn còn nguyên. Riêng việc bỏ cột "Cộng thêm ở Map" làm mất luôn chỗ đã có thể dạy về chuyện phép cộng dời từ Reduce sang Map.

---

## Nhận xét theo trang

| Trang | Điểm tốt | Vấn đề còn lại |
|---|---|---|
| lec02-s03-00 | Tiêu đề phụ mới nêu đúng điều kiện | Không nói nửa sau (trung bình: gửi trạng thái, chia ở cuối) |
| lec02-s03-01 | Dải năm ô, Combine "chèn sau Map", nhãn "6 cặp còn 2" | Câu dẫn (mèo) lệch với hình (the/a). Ví dụ dùng từ tiếng Anh, trong khi cả bài dùng mèo/chó. Không nhắc Bổ đề. "0, 1 hay nhiều lần" không có lời giải thích |
| lec02-s03-02 | Hàm con có tên. Chú thích "chỉ các cặp của tác vụ p" | Thiếu Đầu ra và hàm gọi. Dòng 2–3 và dòng 4 là hai vòng lặp tách nhau. Câu "hệ thống thật gọi 0, 1, nhiều lần" vẫn không nói vì sao |
| lec02-s03-03 | Bốn lớp hiện dần, nhãn "dòng 1", "dòng 2–4" nối với mã giả | Hai mũi tên cắt chéo. Không đối chiếu với mèo: [1, 1] của mạch 2. Không có $C$ |
| lec02-s03-04 | Ba cột khởi tạo/duy trì/kết thúc, có hai dòng số | Thiếu lý do cho cột Duy trì (Bổ đề). Thiếu bước Reduce nhận $L'_\kappa$. Thiếu ⊕ và φ của đếm từ. Chữ "sau Combine" lệch với Khởi tạo. Không hiện dần |
| lec02-s03-05 | Hai cận rõ, có ca tốt nhất và xấu nhất, câu "không gộp qua hai tác vụ" hay | Không có thời gian, bộ nhớ, ca trung bình. "tác vụ 1 bỏ Combine" nên ghi là "Combine chạy 0 lần". Trang hiện toàn bộ ngay |
| lec02-s03-06 | Bài toán có Đầu vào và Đầu ra, ví dụ [2, 4] \| [9] | Câu hỏi đã có đáp án ở lec02-s02-01. Không nêu động cơ ($H$). Trang thưa |
| lec02-s03-07 | Hình hai nhánh "chia sớm / gửi trạng thái" mạnh nhất mạch. Dòng "Trực quan" nối được với Combine | Mọi thứ hiện cùng lúc. Độ rộng thẻ không có chú thích. Dấu "." lạc dòng. Thiếu giải thích trọng số |
| lec02-s03-08 | Chú thích "Combine có thể không chạy" | Lời gọi công việc không có tham số Combine. "dãy rỗng" mâu thuẫn với $n\ge1$. "$H\le m$" thiếu chữ "Combine đủ". Dòng độ phức tạp đặt trước ví dụ |
| lec02-s03-09 | Hiện từng dòng, thử cách chia khác, thử bỏ Combine, quy về giả thiết | Không thấy bất biến (15, 3) chạy qua các dòng. Không có $H$ |

---

## Kiểm trình tự NT-DSFA-14

Combine là **cải tiến** của đếm từ. Trung bình là **thuật toán phụ**, vì nó không nằm trong ba bài toán của lec02-s01-11. Cả hai đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp. Chứng minh cho Combine là hợp lý, vì mục tiêu học tập thứ hai ở lec02-s01-03 là chứng minh tính đúng của hàm Combine. Mạch này không lặp lại ứng dụng, đúng quy tắc.

Các chỗ lệch:
1. **Tính chất đến sau ý tưởng và mã giả.** Bổ đề lec02-s02-01 là lý do cho phép gộp trước, nhưng không được nhắc ở lec02-s03-01. Nó chỉ xuất hiện dưới dạng giả thiết ở lec02-s03-04, sau cả ví dụ chạy tay.
2. **Mã giả chưa đủ lời gọi.**
   - lec02-s03-02 thiếu Đầu ra và hàm gọi.
   - lec02-s03-08 cắm Combine bằng chú thích, trong khi lec02-s05-02 gọi thẳng CHẠY-MAP-CÓ-COMBINE. Như vậy trong bài có ba cách cắm Combine khác nhau.
3. **Thiếu phần cài đặt.** "Gọi 0, 1 hay nhiều lần" là một sự thật cài đặt, nhưng thiếu cơ chế (bộ đệm Map tràn ra đĩa) và hệ quả (đầu ra Combine phải cùng dạng với đầu ra Map).
4. **Đánh giá thiếu thời gian và bộ nhớ** (lec02-s03-05). Vòng rút gọn vẫn đòi độ phức tạp. lec02-s02-09 đã hứa "Combine làm việc này", nhưng mạch 3 không quay lại thời gian pha và lệch tải. Ca trung bình cũng không có.
5. **Thuật toán phụ: động cơ đến muộn.** Lý do "$H$: $n\to\le m$" chỉ có ở lec02-s03-08. Câu hỏi ở lec02-s03-06 lặp lại một phép tính đã có ở lec02-s02-01.
6. **Ví dụ chạy tay không đi ngay sau mã giả.** Dòng độ phức tạp chen giữa lec02-s03-08 và lec02-s03-09. Đây là lệch nhẹ.
7. **Không có bài tập cuối mạch.** Mạch 2, 4, 6, 7 đều có, mạch 5 có bài tập lồng trong trang chi phí.
8. **Hiện dần chưa đều.** lec02-s03-04, s03-05 và s03-07 hiện toàn bộ ngay. Riêng lec02-s03-07 gánh cùng lúc lời giải, ý tưởng và công thức.

---

## Đề xuất (ưu tiên giảm dần)

**Ngân sách trang.** Phần giảng có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang**, đúng trần NT-DSFA-16. Chỉ có **một** trang thêm (bài tập, Đ-F), bù bằng cách **gộp lec02-s03-06 vào lec02-s03-07** (Đ-C). Mạch giữ nguyên 10 trang. Mọi đề xuất khác là sửa trong trang.

### Đ-A. Nối dây Combine một cách duy nhất (lec02-s03-02, lec02-s03-08)
- lec02-s03-02:
  - Thêm "**Đầu ra:** $Z'_p$, mỗi khóa của $Z_p$ một cặp".
  - Gộp dòng 2–4 thành một vòng: "2 $Z'_p$ ← dãy rỗng; 3 với mỗi khóa κ của $Z_p$: 4 $M_\kappa$ ← giá trị của κ trong $Z_p$; 5 nối COMBINE(κ, $M_\kappa$) vào $Z'_p$; 6 trả $Z'_p$".
  - Thêm hàm gọi: "CÔNG-VIỆC-CÓ-COMBINE(X, MAP, COMBINE, REDUCE, m, r, h): như CÔNG-VIỆC-MAPREDUCE (lec02-s02-03), dòng 3 gọi CHẠY-MAP-CÓ-COMBINE". Cách này khớp với lec02-s05-02.
- lec02-s03-04: đổi "nhóm G" thành "nhóm M" để khớp $M_\kappa$ và tránh trùng với $G_z$ của mạch 2.
- lec02-s03-08:
  - Lời gọi thành "CÔNG-VIỆC-CÓ-COMBINE(X, MAP-TRẠNG-THÁI, COMBINE-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH, m, r, h)".
  - Xóa chú thích "dãy rỗng: đầu ra rỗng" (đầu vào đã là $n\ge1$; Reduce chỉ chạy khi L khác rỗng).
  - Chuyển dòng chi phí xuống lec02-s03-09 (xem Đ-G).

### Đ-B. Bất biến kể được trọn vẹn (lec02-s03-04)
- Thêm một dòng dưới giả thiết: "Đếm từ: ⊕ là +, φ giữ nguyên; COMBINE = REDUCE-CỘNG phát ⊕M."
- Bất biến viết lại: "$L'_\kappa$: các giá trị của κ **đang chờ gửi ở mọi tác vụ Map**; $L_\kappa$: mọi giá trị Map phát cho κ. Luôn có $\bigoplus L'_\kappa=\bigoplus L_\kappa$." Bỏ chữ "sau Combine".
- Ba cột hiện dần qua ba lượt bấm:
  - **Khởi tạo:** "chưa Combine: $L'_\kappa=L_\kappa$".
  - **Duy trì:** "Combine thay M (cùng tác vụ) bằng ⊕M. Theo Bổ đề lec02-s02-01, ⊕ không đổi. Gọi 0 lần hay nhiều lần chỉ làm đổi số bước."
  - **Kết thúc:** "Reduce nhận đúng $L'_\kappa$, phát $\phi(\bigoplus L'_\kappa)=\phi(\bigoplus L_\kappa)$, như khi không có Combine."
- Ở hai dòng số, ghi ⊕ vào từng ô để bất biến hiện ra thành số: mèo "[1, 1] (⊕ = 2)" → "[2] (⊕ = 2)" → "2"; chó "[1], [1] (⊕ = 2)" → không đổi → "2".

### Đ-C. Gộp lec02-s03-06 vào lec02-s03-07, câu hỏi dẫn tới trạng thái (giải phóng một trang)
- **Lượt 0:**
  - Bài toán: $n\ge1$ số, khóa chung $\kappa_0$, đầu ra μ. Ví dụ [2, 4] | [9], μ = 5.
  - Động cơ: "Không Combine: $H=n$; muốn mỗi tác vụ gửi một cặp."
  - Câu hỏi mới, vì 6 và 4,25 đã tính sẵn ở lec02-s02-01: "Tác vụ 1 gửi 3, tác vụ 2 gửi 9. Reduce cần biết thêm gì để ra 5? (A) không cần gì (B) mỗi trung bình tính trên mấy số (C) số lớn nhất mỗi tác vụ."
- **Bấm 1:** nhánh trái của hình: (3 + 9)/2 = 6 ≠ 5. Nhãn "3 thay cho hai số, 9 thay cho một số; cân như nhau là sai". Dòng nhỏ: "tb không kết hợp (lec02-s02-01)".
- **Bấm 2:** Lời giải (B): $(2\cdot3+1\cdot9)/3=5$. Bỏ mã hóa độ rộng thẻ. Thay bằng chấm tròn dưới mỗi thẻ: (6, 2) hai chấm, (9, 1) một chấm, thẻ "3" không có chấm nào. Chú thích "số chấm = c".
- **Bấm 3:** nhánh phải (6, 2), (9, 1) → (15, 3) → 5, cùng công thức ⊕ và φ.
- **Bấm 4:** "Combine phát ⊕M = (s, c), **chưa chia**; Reduce phát φ(⊕L) = s/c. Đủ giả thiết lec02-s03-04."
- Xóa dấu "." lạc dòng.

### Đ-D. Neo ý tưởng và làm khớp ví dụ (lec02-s03-00, lec02-s03-01)
- lec02-s03-00, thêm vào tiêu đề phụ: "…; trung bình thì gửi (tổng, số lượng), chia ở cuối."
- lec02-s03-01:
  - Đổi câu dẫn cho khớp hình: "Văn bản thật lặp từ phổ biến: một tác vụ Map gửi (và, 1) bốn lần."
  - Đổi hình sang từ tiếng Việt: (và, 1)×4, (là, 1)×2 → (và, 4), (là, 2).
  - Thêm một dòng dưới định nghĩa: "Đúng nhờ Bổ đề lec02-s02-01: gộp theo nhóm tùy ý, tổng không đổi."

### Đ-E. Đánh giá đủ ba mặt, và hình cho "0, 1, nhiều lần" (lec02-s03-05)
- Thay dòng "$d_1, d_2$, tác vụ 1 bỏ Combine" bằng một **hình trục số $H$** cho tác vụ 6 cặp của lec02-s03-01:
  - Vạch 2 = $|\mathcal K|$, nhãn "Combine đủ".
  - Vạch 4, nhãn "hai lần tràn bộ đệm, mỗi lần 3 cặp: (và, 2), (là, 1) | (và, 2), (là, 1)".
  - Vạch 6 = $|Z|$, nhãn "Combine 0 lần".
  - Hình này cùng lúc giải thích "0, 1, nhiều lần" và cho thấy $H$ có thể rơi giữa hai cận.
- Thêm ba dòng, hiện theo lượt bấm:
  - **Thời gian:** "Map làm thêm $|Z|-H$ phép cộng, song song trên m máy. Reducer của từ nhiều nhất nhận ≤ m giá trị thay cho $c(w^\ast)$, nên hết lệch tải ở lec02-s02-10."
  - **Bộ nhớ:** "Mỗi tác vụ Map giữ một tổng tạm cho mỗi khóa, ≤ $|\mathcal K(Z_p)|$."
  - **Trung bình:** "Văn bản thật có từ phổ biến lặp nhiều, nên $H$ gần cận dưới."

### Đ-F. Trang mới lec02-s03-10: Bài tập cuối mạch (dùng trang Đ-C giải phóng)
- **Câu hỏi:** "Dùng REDUCE-TRUNG-BÌNH làm COMBINE được không? Chạy trên [2, 4] | [9]."
- **Lời giải:**
  - Combine phát $(\kappa_0, 3)$, là một số chứ không phải trạng thái.
  - Nếu coi 3 là (3, 1) thì Reduce được (12, 2), ra 6: sai.
- **Kết luận:**
  - Combine phát ⊕M, Reduce phát φ(⊕L).
  - Reduce làm Combine được khi φ giữ nguyên: đếm từ, và số lớn nhất ở lec02-s09-02.
- Dẫn sang bài tập về nhà của mục 3 (lec02-s08-06).

### Đ-G. Chạy tay làm lộ bất biến và chi phí (lec02-s03-03, lec02-s03-09)
- **lec02-s03-03:**
  - Phân biệt mũi tên theo tác vụ Reduce đích bằng nét liền và nét đứt. Không dùng xanh lam, vì màu đó dành cho $H$.
  - Ghi mờ "mạch 2: mèo: [1, 1]" trong ô Reduce 0.
  - Ở bấm 4, thêm "$C=I+H$: 10 → 9 (lec02-s02-08)".
- **lec02-s03-09:**
  - Thêm cột "⊕ mọi giá trị chờ gửi", ghi (15, 3) ở mọi dòng từ sau Map tới trước Reduce. Đó là bất biến của lec02-s03-04 hiện ra bằng số.
  - Sau bảng, thêm: "$H$ = 2 (không Combine: 3); Combine đủ: $H\le m$; 3 − 1 = 2 phép ⊕: 1 ở Map, 1 ở Reduce; một phép chia."
  - Ở bấm 7, ghi thêm "$H$ = 2" cho cách chia [2] | [4, 9].

### Đ-H. Lưu ý cài đặt, không có mã (cuối lec02-s03-02)
Thay câu "Mã giả gọi COMBINE một lần…" bằng dòng: "**Lưu ý cài đặt:** hệ thống gọi Combine mỗi lần bộ đệm Map tràn ra đĩa (nhiều lần), hoặc bỏ qua (0 lần). Vì vậy đầu ra Combine phải cùng dạng với đầu ra Map. Hadoop khai báo lớp combiner riêng; Spark `reduceByKey` tự gộp ở phía Map."

---

## Chấm điểm

Bản sửa làm rõ tiêu đề phụ, định nghĩa $L'_\kappa$ và thêm giả thiết cho cận ở lec02-s03-05. Tuy vậy mục Kể lại vẫn còn nhiều chỗ "không rút ra được từ trang chiếu": lec02-s03-01, s03-02, s03-04, s03-05, s03-06, s03-07 và s03-08. Ý 3 cũng chưa làm đủ ở lec02-s03-04 (⊕, φ, bước Reduce nhận gì) và lec02-s03-08 (chia phép ⊕ giữa Map và Reduce). Vì vậy ba tiêu chí có điều kiện đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,5 |

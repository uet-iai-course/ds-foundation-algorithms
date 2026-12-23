# Nhận xét của Claude CLI (thay Codex): mạch 3 "Hàm Combine và trạng thái gộp", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d3e7583` cộng thay đổi chưa commit; 10 trang (lec02-s03-00, lec02-s03-01, lec02-s03-02, lec02-s03-03, lec02-s03-04, lec02-s03-05, lec02-s03-06, lec02-s03-07, lec02-s03-08, lec02-s03-09).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Hàm Combine và trạng thái gộp" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/3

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
# Báo cáo góp ý: Mạch 3 "Hàm Combine và trạng thái gộp" (lec02-s03-00 → lec02-s03-09)

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 10 trang của mạch này, cùng những gì đã học ở mạch 1–2.)*

### 1. Ý đồ của phần này

Ở mạch 2, mỗi lần một từ xuất hiện thì Map gửi một cặp qua mạng (5 cặp cho "mèo chó mèo | chó chim"), mà gửi qua mạng chính là phần $H$ của chi phí truyền thông. Phần này cho Combine cộng trước các cặp cùng khóa ngay tại tác vụ Map, nên chỉ còn 4 cặp mà đầu ra không đổi. Nó chứng minh việc cộng trước không làm sai kết quả và đo xem $H$ giảm được bao nhiêu. Sau đó phần này chỉ ra không phải phép tính nào cũng gộp trước được: tính trung bình cục bộ rồi lấy trung bình của các trung bình thì ra 6 thay vì 5. Cách sửa là gửi trạng thái (tổng, số lượng) và chỉ chia ở bước cuối.

Từ mặt trang không rút ra được:
- Vì sao hệ thống gọi Combine "0, 1 hay nhiều lần", và ai quyết định số lần gọi (lec02-s03-01, lec02-s03-02). Sinh viên chỉ biết đó là một sự thật, không biết nó đến từ đâu.
- Tiêu đề phụ trên lec02-s03-00 viết "trung bình theo khóa cũng gom theo khóa như đếm từ". Câu này không nêu vấn đề (trung bình không gộp trước được). Hơn nữa, bài toán trên lec02-s03-06 chỉ có một khóa $\kappa_0$.

### 2. Các phương pháp và thuật toán

**(a) Combine cho đếm từ (lec02-s03-01 → s03-05)**
- **Ý tưởng:** trong mỗi tác vụ Map, cộng sẵn các cặp cùng từ rồi mới gửi.
- **Từng bước:** chạy Map như cũ để có dãy cặp của tác vụ $p$. Gom giá trị theo từng khóa *chỉ trong tác vụ đó*. Gọi COMBINE (ở đây chính là REDUCE-CỘNG) cho mỗi khóa. Gửi các cặp kết quả đi. Phân phối, nhóm và Reduce vẫn chạy như cũ, chỉ khác là Reduce nhận các tổng bộ phận, ví dụ mèo: [2] thay cho [1, 1] (lec02-s03-03).
- **Vì sao giải được vấn đề:** ít cặp hơn đi qua mạng. Kết quả không đổi vì phép cộng có tính kết hợp và giao hoán.
- **Khác mạch 2 ở đâu:** trước đây Map gửi từng lần gặp; nay mỗi tác vụ gửi một cặp cho mỗi từ. Từ "chó" có ở cả hai tác vụ nên vẫn đi hai cặp.
- **Không rút ra được từ trang chiếu:**
  - Hàm nào gọi CHẠY-MAP-CÓ-COMBINE. Trang chỉ ghi chú "thay CHẠY-MAP ở bước chạy Map" và không có lời gọi đầy đủ (lec02-s03-02).
  - Đến lec02-s03-08 lại gọi CÔNG-VIỆC-MAPREDUCE, nhưng hàm này không có tham số COMBINE. Sinh viên không biết Combine được cắm vào ở đâu.

**(b) Chứng minh tính đúng bằng bất biến (lec02-s03-04)**
- **Ý tưởng:** tổng ⊕ của mọi giá trị khóa κ còn chờ gửi không bao giờ đổi.
- **Từng bước:** lúc đầu, phần chờ gửi đúng bằng những gì Map phát. Mỗi lần Combine thay một nhóm bằng tổng của nhóm đó thì tổng chung vẫn giữ nguyên. Cuối cùng Reduce áp bước cuối φ lên tổng ấy.
- **Không rút ra được từ trang chiếu:**
  - $L_\kappa$ ở đây là gì. Ở mạch 2, $L_\kappa$ là danh sách Reduce *nhận*; ở trang này, $L_\kappa$ lại là danh sách Map *phát* khi không có Combine.
  - Reduce thực ra nhận $W_\kappa$ cuối cùng, và vì sao $\phi(\bigoplus W_\kappa)=\phi(\bigoplus L_\kappa)$. Ô "Kết thúc" nhảy thẳng tới $\phi(\bigoplus L_\kappa)$.
  - Vì sao "gộp nhóm nào: tổng giữ". Trang không nhắc tới Bổ đề của lec02-s02-01.
  - Với đếm từ thì ⊕ và φ là gì. Phải tự đoán: ⊕ là phép cộng, φ là hàm đồng nhất.

**(c) Combine phát trung bình cục bộ, cách sai (lec02-s03-06, s03-07)**
- **Ý tưởng:** mỗi tác vụ tự tính trung bình phần của mình, Reduce lấy trung bình các trung bình.
- **Từng bước:** [2, 4] cho 3, [9] cho 9, rồi (3+9)/2 = 6 ≠ 5.
- **Vì sao sai:** nhãn trên trang ghi "chia quá sớm, mất số lượng".
- **Không rút ra được từ trang chiếu:**
  - Cơ chế sai là số 3 đại diện cho *hai* số còn 9 chỉ đại diện cho *một* số, nên phải cân theo trọng số. Nhãn có nói "mất số lượng" nhưng không nói gì về trọng số.
  - Hình mã hóa "độ rộng thẻ = số phần tử c", nhưng trên ảnh không có chú thích nào cho thấy điều đó (lec02-s03-07).
  - Vì sao phải dùng Combine cho bài trung bình ngay từ đầu (để $H$ giảm từ $n$ xuống $\le m$). Lý do này chỉ xuất hiện muộn, ở lec02-s03-08.

**(d) Trung bình bằng trạng thái tổng–số lượng (lec02-s03-07 → s03-09)**
- **Ý tưởng:** gửi (tổng, số phần tử) thay cho trung bình, và chỉ chia ở cuối.
- **Từng bước:** Map biến mỗi số $a$ thành $(a, 1)$. Combine cộng từng thành phần: (2,1)⊕(4,1) = (6,2). Reduce cộng tiếp: (6,2)⊕(9,1) = (15,3), rồi chia 15/3 = 5.
- **Vì sao đúng:** cộng từng thành phần có tính kết hợp và giao hoán, nên đủ giả thiết của lec02-s03-04. Đổi cách chia ([2] | [4, 9]) hay bỏ Combine thì vẫn ra (15,3).
- **Khác (c) ở đâu:** giữ lại số lượng $c$, phép chia dời về cuối.
- Từ lời chú thích "Combine có thể không chạy: Reduce nhận thẳng $(a_i,1)$" có thể hiểu vì sao Map phải phát $(a_i, 1)$. Tuy vậy, quy tắc chung không có trên trang: đầu ra của Combine phải cùng dạng với đầu ra của Map, và Combine phát ⊕G chứ không phát φ(⊕G).

### 3. Các công thức chính

- **lec02-s03-04**
  - ⊕ là phép gộp hai giá trị; $\bigoplus L$ là gộp cả danh sách.
  - φ là bước cuối Reduce áp lên tổng.
  - $G$ là một nhóm giá trị cùng khóa đang chờ ở một tác vụ.
  - $W_\kappa$ là mọi giá trị của κ đang chờ gửi.
  - Đẳng thức $\bigoplus W_\kappa=\bigoplus L_\kappa$ nói rằng gộp bớt không làm đổi tổng.
  - Hai dòng ví dụ mèo/chó gắn được với bảng. Phần không rút ra được (nghĩa của $L_\kappa$, bước Reduce nhận $W_\kappa$, ⊕ và φ cụ thể của đếm từ) đã ghi ở mục 2(b).
- **lec02-s03-05:** $\sum_p|\mathcal K(Z_p)|\le H\le|Z|$
  - Cận dưới là tổng, qua các tác vụ, số từ khác nhau trong từng tác vụ: mỗi tác vụ một cặp cho mỗi từ.
  - Cận trên là toàn bộ số cặp Map phát, tức là khi không có Combine.
  - Ví dụ 2 + 2 = 4 và 5 khớp được với lec02-s03-03.
  - **Không rút ra được từ trang chiếu:**
    - Cột "Cộng thêm ở Map" bằng $|Z|-H$, và tổng số phép cộng (Map + Reduce) không đổi.
    - Điều gì quyết định $H$ rơi vào đâu giữa hai cận (số lần Combine chạy trên mỗi tác vụ).
    - Ảnh hưởng của Combine lên thời gian pha và lệch tải đã học ở lec02-s02-10.
- **lec02-s03-07:** $(s,c)\oplus(s',c')=(s+s',c+c')$ cộng riêng tổng và riêng số lượng; $\phi(s,c)=s/c$ chia ở cuối; $(3+9)/2=6\ne5$ là phản ví dụ. Kể lại đầy đủ được.
- **lec02-s03-08:** "không Combine $H=n$, có Combine $H\le m$" nghĩa là mỗi tác vụ gửi tối đa một cặp; "$n-1$ phép ⊕, một phép chia" là tổng khối lượng việc. Chưa rút ra được bao nhiêu phép ⊕ chạy song song ở Map và bao nhiêu chạy ở Reduce.

---

## Nhận xét theo trang

| Trang | Điểm tốt | Vấn đề |
|---|---|---|
| lec02-s03-00 | Từ khóa đủ | Tiêu đề phụ không nêu vấn đề của nửa sau ("trung bình gộp trước thì sai"). "Theo khóa" mâu thuẫn với bài toán một khóa $\kappa_0$ |
| lec02-s03-01 | Dải Map → **Combine** → phân phối → nhóm → Reduce đặt đúng chỗ Combine trong luồng | Câu dẫn nói "(mèo, 1) hai lần" nhưng hình lại là (the, 1)×4, (a, 1)×2. Hai ví dụ không ăn khớp. Không nhắc Bổ đề lec02-s02-01, là tính chất cho phép cộng trước. "0, 1 hay nhiều lần" nêu ra mà không giải thích |
| lec02-s03-02 | Hàm con có tên, có chú thích phạm vi "chỉ các cặp của tác vụ p" | Thiếu **Đầu ra**. Không có lời gọi từ công việc (dòng 3 của CÔNG-VIỆC-MAPREDUCE). Dòng 2–3 và dòng 4 là hai vòng lặp tách nhau, khó đọc. Tên $M_\kappa$ lẫn với $L_\kappa$ (mạch 2) và $G$ (lec02-s03-04) |
| lec02-s03-03 | Hình 4 lớp hiện dần; nhãn "dòng 1", "dòng 2–4" nối với mã giả; "5 cặp → 4 cặp gửi" rõ | Hai đường (chó, 1) và (chim, 1) cắt chéo nhau, khó theo dõi. Không đối chiếu với mèo: [1, 1] của mạch 2. Không nêu $C$: 10 → 9 |
| lec02-s03-04 | Bất biến có đủ ba cột khởi tạo / duy trì / kết thúc, kèm ví dụ số | $L_\kappa$ đổi nghĩa. Thiếu bước Reduce nhận $W_\kappa$. Thiếu lý do (Bổ đề) cho cột Duy trì. Không ghi ⊕ và φ của đếm từ. Không hiện dần |
| lec02-s03-05 | Cặp cận dưới/trên rõ; có ca tốt nhất và xấu nhất; câu "không gộp qua hai tác vụ" hay | Không có quan hệ "cộng ở Map $= |Z|-H$". Không có thời gian, bộ nhớ, ca trung bình. Ca tốt nhất $H=m$ ngầm giả định mọi tác vụ khác rỗng |
| lec02-s03-06 | Câu hỏi trắc nghiệm gây chú ý | Đáp án (B) = 6 đã được tính sẵn ở lec02-s02-01 ($\mathrm{tb}(\mathrm{tb}(2,4),9)=6$), nên câu hỏi mất sức gợi. Chưa nói vì sao cần Combine cho bài trung bình. Trang thưa |
| lec02-s03-07 | Hình hai nhánh "chia sớm / gửi trạng thái" là hình mạnh nhất của mạch | Mọi thứ hiện cùng lúc. Mã hóa độ rộng thẻ không có chú thích. Có dấu "." lạc trên một dòng riêng dưới "φ(6,2) = 3". Không nối lại với giả thiết của lec02-s03-04 ("Combine phát ⊕G, không phát φ(⊕G)") |
| lec02-s03-08 | Chú thích "Combine có thể không chạy" giải thích được vì sao Map phát $(a_i,1)$ | Gọi CÔNG-VIỆC-MAPREDUCE mà không có tham số Combine. Chú thích "dãy rỗng: đầu ra rỗng" mâu thuẫn với lec02-s02-04 ("L khác rỗng"). Độ phức tạp đặt trước ví dụ chạy tay |
| lec02-s03-09 | Hiện từng dòng; thử cách chia khác; thử bỏ Combine; quy về giả thiết của định lý | Không có $H$ trong bảng. Không thấy bất biến "⊕ mọi giá trị chờ gửi = (15, 3)" chạy qua từng dòng |

---

## Kiểm trình tự NT-DSFA-14

Mạch 3 gồm hai phần. Combine là **cải tiến** của đếm từ ở mạch 2, nên đi vòng rút gọn. Trung bình bằng trạng thái là **thuật toán phụ**: bài toán trung bình không nằm trong ba bài toán của mạch 1 (lec02-s01-11), nên cũng đi vòng rút gọn. Mạch này không lặp lại phần ứng dụng, đúng quy tắc. Combine có thêm ví dụ chạy tay và chứng minh, vượt mức vòng rút gọn, nhưng hợp lý vì mục tiêu học tập thứ hai là "Chứng minh tính đúng của … hàm Combine".

Các chỗ lệch trình tự:

1. **Thiếu tính chất trước ý tưởng (lec02-s03-01).** Ý tưởng "cộng trước" không được neo vào Bổ đề ở lec02-s02-01 (kết hợp, giao hoán, mỗi số góp một lần). Tính chất này chỉ xuất hiện ở lec02-s03-04, dưới dạng giả thiết, sau mã giả.
2. **Mã giả chưa đủ lời gọi (lec02-s03-02, lec02-s03-08).**
   - CHẠY-MAP-CÓ-COMBINE có tên nhưng không có hàm nào gọi nó.
   - lec02-s03-08 gọi CÔNG-VIỆC-MAPREDUCE kèm chú thích "có Combine", trong khi mạch 5 (lec02-s05-02) lại gọi thẳng CHẠY-MAP-CÓ-COMBINE.
   - Vậy là có ba cách cắm Combine khác nhau.
   - lec02-s03-02 thiếu Đầu ra.
3. **Cài đặt vắng mặt.** Định nghĩa trên lec02-s03-01 chứa một sự thật cài đặt ("gọi 0, 1, nhiều lần") mà không giải thích. Trang cũng không có điểm cần lưu ý nào: đầu ra Combine phải cùng dạng với đầu ra Map; Hadoop gọi Combine khi bộ đệm Map đầy; Spark `reduceByKey` gộp sẵn ở phía Map.
4. **Đánh giá chưa đủ (lec02-s03-05).**
   - Có bất biến (lec02-s03-04), có $H$ ở ca tốt nhất và xấu nhất.
   - Thiếu **thời gian**: phép cộng dời từ Reduce sang Map và chạy song song; Combine xóa lệch tải của lec02-s02-10.
   - Thiếu **bộ nhớ**: bảng $|\mathcal K(Z_p)|$ khóa ở mỗi tác vụ Map.
   - Thiếu **ca trung bình**: văn bản thật có từ phổ biến lặp nhiều, nên $H$ gần cận dưới. Hình "the ×4" có gợi ý điều này nhưng không ai nói ra.
5. **Thuật toán phụ (trung bình): bài toán, ví dụ và cách sai dồn vào một trang (lec02-s03-06).** Tính chất then chốt "trung bình không kết hợp" (lec02-s02-01) không được nhắc lại. Lý do cần Combine ($H$: $n\to m$) đến muộn, ở lec02-s03-08.
6. **Độ phức tạp đặt trước ví dụ chạy tay (lec02-s03-08 trước lec02-s03-09).** Ví dụ phải đi ngay sau mã giả; dòng $H$ nên chuyển xuống sau bảng chạy tay hoặc nhắc lại bằng số ở đó.
7. **Không có bài tập cuối mạch.** Mạch 2, 4, 6, 7 đều có; mạch 3 kết thúc bằng ví dụ.
8. **Hiện dần chưa đều.** lec02-s03-04, s03-05, s03-07 hiện toàn bộ ngay. Riêng lec02-s03-07 vừa là lời giải vừa là ý tưởng vừa là công thức.

---

## Đề xuất (ưu tiên giảm dần)

**Ngân sách trang.** Phần giảng hiện có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang**, đúng trần NT-DSFA-16. Đề xuất dưới đây chỉ thêm **một** trang (bài tập cuối mạch) và bù bằng cách **gộp lec02-s03-06 vào lec02-s03-07**. Số trang của mạch giữ nguyên 10. Mọi đề xuất khác là sửa trong trang.

### Đ1. Thống nhất cách cắm Combine (lec02-s03-02, lec02-s03-08)
- lec02-s03-02:
  - Thêm "**Đầu ra:** $Z'_p$, một lần COMBINE cho mỗi khóa của $Z_p$".
  - Thêm một dòng gọi: "CÔNG-VIỆC-MAPREDUCE-CÓ-COMBINE(X, MAP, COMBINE, REDUCE, m, r, h): như CÔNG-VIỆC-MAPREDUCE, dòng 3 gọi CHẠY-MAP-CÓ-COMBINE".
  - Gộp dòng 2–4 thành một vòng: "với mỗi khóa κ của $Z_p$: $G_\kappa$ ← các giá trị của κ trong $Z_p$; nối COMBINE(κ, $G_\kappa$) vào $Z'_p$". Như vậy tên $G$ khớp với lec02-s03-04.
- lec02-s03-08: gọi CÔNG-VIỆC-MAPREDUCE-CÓ-COMBINE(X, MAP-TRẠNG-THÁI, COMBINE-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH, m, r, h).
- Sửa chú thích "dãy rỗng" thành "n = 0: không reducer nào chạy, đầu ra rỗng" và đặt nó ở lời gọi công việc.

### Đ2. Làm rõ bất biến (lec02-s03-04)
- Định nghĩa trên trang:
  - "$L_\kappa$: mọi giá trị Map phát cho κ (đúng danh sách Reduce nhận khi không có Combine)".
  - "$W_\kappa$: giá trị của κ đang chờ gửi; Reduce nhận $W_\kappa$ cuối cùng".
- Cột **Duy trì**: "Combine thay $G\subseteq W_\kappa$ bằng $\bigoplus G$; theo Bổ đề (lec02-s02-01), $\bigoplus W_\kappa$ không đổi. Gọi 0 lần thì không có bước nào; gọi nhiều lần thì có nhiều bước."
- Cột **Kết thúc**: "Reduce phát $\phi(\bigoplus W_\kappa)=\phi(\bigoplus L_\kappa)$, như khi không có Combine."
- Thêm một dòng nhỏ dưới tiêu đề bảng: "đếm từ: ⊕ = +, φ(x) = x".
- **Hình thay bảng, hiện dần ba lượt bấm.** Ba khung ngang cho khóa mèo, mỗi khung có một khay "chờ gửi" và một ô tròn ghi "⊕ = 2":
  1. Khay tác vụ 1 chứa [1, 1].
  2. Sau Combine, khay chứa [2]; mũi tên ghi "Combine thay G bằng ⊕G".
  3. Khay ở tác vụ Reduce 0 chứa [2], ra "φ(2) = 2".
- Dòng chó đặt dưới ba khung, với hai khay [1] ở hai tác vụ và nhãn "không gộp qua tác vụ, ⊕ vẫn = 2".

### Đ3. Bổ sung đánh giá cho Combine (lec02-s03-05)
- Thêm đẳng thức: "cộng ở Map $=|Z|-H$; cộng ở Reduce $=H-|\mathcal K(Z)|$; tổng $|Z|-|\mathcal K(Z)|$ không đổi". Ví dụ: 1 + 1 = 2 có Combine, 0 + 2 = 2 không có Combine.
- **Hình:** hai thanh ngang cùng dài $|Z|=5$.
  - Thanh "Combine đủ": 1 ô "cộng ở Map" màu cam và 4 ô "$H$" màu xanh lam.
  - Thanh "không Combine": 5 ô $H$.
  - Chú thích: "mỗi phép cộng ở Map bớt một cặp qua mạng".
- Thêm một dòng **thời gian**: "reducer của từ nhiều nhất nhận ≤ m giá trị thay cho $c(w^\ast)$: hết lệch tải của lec02-s02-10".
- Thêm một dòng **bộ nhớ**: "mỗi tác vụ Map giữ bảng $|\mathcal K(Z_p)|$ khóa".
- Thêm **ca trung bình**: "từ phổ biến lặp nhiều (the ×4: 6 cặp còn 2), $H$ gần cận dưới". Dòng này dùng lại hình của lec02-s03-01.
- Thêm câu: "$H$ rơi vào đâu giữa hai cận tùy số lần Combine chạy trên mỗi tác vụ".
- Dòng "$d_1, d_2$, tác vụ 1 bỏ Combine" sửa thành "tác vụ 1: Combine chạy 0 lần".
- Ca tốt nhất ghi thêm "mọi tác vụ khác rỗng".
- Để trang không quá dày, hiện từng dòng của bảng theo lượt bấm.

### Đ4. Gộp lec02-s03-06 vào lec02-s03-07, đổi câu hỏi (giải phóng một trang)
- **Lượt 0:**
  - Bài toán một dòng: "Đầu vào $n\ge1$ số, chung khóa $\kappa_0$; đầu ra trung bình μ".
  - Động cơ: "không Combine: $H=n$; muốn $H\le m$".
  - Câu hỏi mới, vì đáp án 6 đã có ở lec02-s02-01: "Combine gửi trung bình cục bộ. Chia [2, 4] | [9] và [2] | [4, 9] thì ra? (A) 5 và 5 (B) 6 và 4,25 (C) 6 và 6".
- **Bấm 1:** nhánh "chia sớm" cho cả hai cách chia, ra 6 và 4,25. Nhãn: "kết quả phụ thuộc cách chia: phá 'mọi cách gộp như nhau'".
- **Bấm 2:** chú thích trọng số: "3 thay cho 2 số, 9 thay cho 1 số; đúng là $(2\cdot3+1\cdot9)/3=5$, cần giữ số lượng". Bỏ mã hóa độ rộng thẻ. Thay bằng chấm tròn dưới mỗi thẻ (thẻ (6, 2) có hai chấm, thẻ (9, 1) một chấm, thẻ "3" mất hết chấm), có chú thích "số chấm = c".
- **Bấm 3:** nhánh "gửi trạng thái" (15, 3) → 5, cùng công thức ⊕ và φ.
- **Bấm 4:** nối lại lec02-s03-04: "trung bình $=\phi(\bigoplus L)$ với ⊕ cộng từng thành phần, φ = s/c. Combine phát ⊕G (chưa chia), nên đủ giả thiết."
- Xóa dấu "." lạc dòng.

### Đ5. Trang mới lec02-s03-10: Bài tập cuối mạch (dùng trang được giải phóng ở Đ4)
- **Câu hỏi:** "Dùng REDUCE-TRUNG-BÌNH làm Combine được không? Chạy trên [2, 4] | [9]."
- **Lời giải:**
  - Combine phát $(\kappa_0, 3)$, tức φ(⊕G), là một số chứ không phải trạng thái.
  - Nếu Reduce coi 3 là (3, 1) thì được (12, 2), ra 6: sai.
- **Kết luận:**
  - Combine phát ⊕G, Reduce phát φ(⊕L).
  - Reduce làm Combine được khi φ đồng nhất: đếm từ, và số lớn nhất ở lec02-s09-02.
- Dẫn tới Bài tập 02.10, 02.11 trong bảng lec02-s08-06.
- Bài tập này kiểm đúng quy tắc cốt lõi của mạch và không trùng phương sai (đã có ở lec02-s08-05) hay số lớn nhất (lec02-s09-01).

### Đ6. Neo ý tưởng vào tính chất và làm khớp ví dụ (lec02-s03-00, lec02-s03-01)
- **lec02-s03-00**, tiêu đề phụ: "Mỗi lần gặp từ là một cặp qua mạng; Combine cộng trước tại tác vụ Map (5 cặp còn 4). Trung bình gộp trước thì sai (6 thay 5): gửi (tổng, số lượng), chia ở cuối."
- **lec02-s03-01**, hình hai ô:
  - Ô trái là tác vụ 1 "mèo chó mèo": (mèo, 1), (chó, 1), (mèo, 1) → Combine → (mèo, 2), (chó, 1), nhãn "3 cặp còn 2". Ô này khớp với câu dẫn.
  - Ô phải giữ hình the/a, nhãn "văn bản thật: từ phổ biến, 6 còn 2".
- Thêm dòng: "Bổ đề (lec02-s02-01): gộp theo thứ tự, nhóm tùy ý, nên cộng trước ở Map không đổi tổng; mỗi cặp bớt là bớt một đơn vị $H$ trong $C=I+H$."
- Giải thích "0, 1, nhiều lần" bằng một dải nhỏ dưới định nghĩa: bộ đệm Map → "đầy: tràn 1 → Combine" → "đầy: tràn 2 → Combine" → "gộp các lần tràn → có thể Combine lần nữa"; nhánh phụ "bộ đệm chưa đầy hay hệ thống bỏ qua → 0 lần".

### Đ7. Điểm cài đặt, không có mã (cuối lec02-s03-02 và lec02-s03-08)
Một dòng "**Lưu ý cài đặt**":
- Đầu ra Combine cùng dạng khóa–giá trị với đầu ra Map, vì Reduce không biết Combine đã chạy hay chưa.
- Hadoop khai báo lớp Combine riêng.
- Spark `reduceByKey` tự gộp ở phía Map.
- Trung bình dùng trạng thái (tổng, số lượng), qua `aggregateByKey`.

### Đ8. Chạy tay làm lộ bất biến và chi phí (lec02-s03-03, lec02-s03-09)
- **lec02-s03-03:**
  - Tô màu mũi tên theo tác vụ Reduce đích (0 xanh, 1 cam) để hai đường chéo dễ theo.
  - Trong ô Reduce 0, ghi mờ "trước: mèo: [1, 1]".
  - Ở bấm 4, thêm "$C=I+H$: 10 → 9".
- **lec02-s03-09:**
  - Thêm cột thứ ba "⊕ mọi giá trị chờ gửi". Cột này ghi (15, 3) ở mọi dòng, từ sau Map tới trước Reduce, đúng là bất biến của lec02-s03-04 hiện ra bằng số.
  - Thêm dòng "$H$: 2 (có Combine), 3 (không)".
  - Chuyển dòng "Không Combine: $H=n$; có Combine: $H\le m$" từ lec02-s03-08 xuống đây, sau bảng.
  - Bổ sung cách chia phép ⊕: "Map: $n-m$ phép, song song; Reduce: $m-1$ phép và một phép chia".

---

## Chấm điểm

Mục Kể lại như sinh viên còn nhiều chỗ "không rút ra được từ trang chiếu": lec02-s03-01, s03-02/s03-08, s03-04, s03-05, s03-07. Ý 3 cũng chưa làm đủ được ở lec02-s03-04 và lec02-s03-05. Vì vậy ba tiêu chí có điều kiện đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,5 |

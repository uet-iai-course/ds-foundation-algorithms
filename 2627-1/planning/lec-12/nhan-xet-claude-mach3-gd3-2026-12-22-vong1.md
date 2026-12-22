# Nhận xét của Claude CLI (thay Codex): mạch 3 "Băm tĩnh và băm mở rộng", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `5d4c169` cộng thay đổi chưa commit; 12 trang (lec12-s03-00, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 6,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Băm tĩnh và băm mở rộng" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/3

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec12-s03-00, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 3 "Băm tĩnh và băm mở rộng" (lec12-s03-00 → lec12-s03-11)

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 12 trang, cộng với những gì đã học ở mạch 1–2.)*

### 1. Ý đồ của phần này

Ở mạch 2, B+-Tree tra một khóa phải đọc 5 khối. Mạch này hỏi: có thể tính thẳng ra khối chứa khóa để chỉ đọc 1 khối không? Băm tĩnh làm được việc đó. Nhưng số thùng của băm tĩnh cố định, nên khi tệp lớn lên hoặc hàm băm phân bố lệch thì chuỗi tràn dài ra. Muốn đổi số thùng lại phải băm lại cả tệp (800 lần đọc/ghi). Băm mở rộng giữ nguyên hàm băm, chỉ dùng thêm một bit khi có thùng đầy, nên mỗi lần chỉ tách đúng thùng đó (1 đọc, 2 ghi). Mạch kết thúc bằng chi phí và kết luận rằng băm không hợp với truy vấn khoảng.

Những chỗ không rút ra được từ trang chiếu:
- **lec12-s03-00, lec12-s03-10**: mục tiêu 10 ms/truy vấn (100 truy vấn/giây) của tình huống chung không được nhắc lại. Mạch không khép vòng bằng câu "băm: 1 khối = 4,1 ms < 10 ms". Mạch 2 cũng đã cho B+-Tree có đệm ba mức chỉ tốn 8,2 ms < 10 ms. Vì thế sinh viên không biết băm thắng B+-Tree có đệm ở đâu.
- **lec12-s03-10**: câu "băm hợp chỉ mục trong bộ nhớ" ngược với thông điệp mở đầu ("băm đọc một thùng" trên đĩa). Không rõ "trong bộ nhớ" là bảng địa chỉ thùng nằm trong bộ nhớ, hay băm chỉ nên dùng cho chỉ mục trong bộ nhớ.

### 2. Từng phương pháp

**Băm tĩnh (lec12-s03-01, lec12-s03-02)**
- *Ý tưởng một câu:* hàm băm biến khóa thành số thùng, nên đọc thẳng thùng đó mà không phải đi qua các mức cây.
- *Từng bước:* Tra cứu: tính số thùng từ khóa, đọc thùng đó, rồi lần theo chuỗi thùng tràn và lấy mọi bản ghi có đúng khóa. Chèn: tính số thùng, đi tới khối cuối của chuỗi; còn chỗ thì đặt vào, hết chỗ thì nối thêm một thùng tràn mới.
- *Vì sao giải được vấn đề:* thùng không tràn thì chỉ đọc 1 khối (tìm 22222). Thùng có tràn thì tốn thêm một khối cho mỗi thùng tràn (tìm 98345 mất 2 khối).
- *Khác B+-Tree:* không có các mức nút, không giữ thứ tự khóa.
- **Không rút ra được từ trang chiếu:**
  - lec12-s03-02: hàm băm tốt cần tính chất gì (đều, ngẫu nhiên), và vì sao thùng 4 rỗng còn thùng 5 có 4 bản ghi. Trang chỉ có nhãn "lệch".
  - lec12-s03-02: vì sao chọn dự phòng d = 0,2.
  - lec12-s03-02: "100 000 bản ghi, chuỗi 9 khối" là của thùng nào, và có giữ nguyên 480 thùng không. Phải tự suy ra từ phép chia 208,3.

**Băm mở rộng (lec12-s03-03 → lec12-s03-07)**
- *Ý tưởng một câu:* hàm băm 32 bit cố định; bảng địa chỉ chỉ dùng g bit đầu; thùng đầy thì xét thêm một bit để chia đôi riêng thùng đó.
- *TRA-BẢNG:* lấy g bit đầu của giá trị băm làm số mục, rồi theo con trỏ của mục tới thùng. Ví dụ tra Wu: Finance bắt đầu bằng 10, nên vào mục 10.
- *CHÈN-MỞ-RỘNG:*
  1. Tra bảng để tìm thùng.
  2. Thùng còn chỗ thì chèn rồi dừng.
  3. Thùng đầy mà mọi bản ghi trong thùng có cùng giá trị băm (hoặc đã dùng hết 32 bit) thì nối thùng tràn rồi dừng. Đây là trường hợp Brandt.
  4. Ngược lại, nếu thùng chỉ có một mục trỏ tới (độ sâu cục bộ bằng độ sâu toàn cục) thì nhân đôi bảng trước.
  5. Tách thùng: tạo thùng mới, nửa sau các mục trỏ tới thùng mới, bản ghi có bit kế tiếp bằng 1 chuyển sang thùng mới.
  6. Quay lại thử chèn.
- *NHÂN-ĐÔI-BẢNG:* mỗi mục thành hai mục (thêm 0, thêm 1), cả hai trỏ cùng thùng cũ. g tăng 1, không đụng tới đĩa.
- *TÁCH-THÙNG:* chia các mục trỏ tới thùng thành hai nửa, chia bản ghi theo bit thứ β, độ sâu cục bộ của cả hai thùng tăng 1.
- *Vì sao giải được vấn đề:* chỉ một thùng bị chia, nên chèn tốn 1 đọc 2 ghi thay vì băm lại 400 khối. Thùng tràn chỉ xuất hiện khi các bản ghi trùng hẳn giá trị băm.
- *Khác băm tĩnh:* số thùng tăng dần theo dữ liệu; nhiều mục có thể chung một thùng; có thêm bảng địa chỉ trung gian.
- **Không rút ra được từ trang chiếu:**
  - lec12-s03-04, lec12-s03-05: (I1)–(I3) là gì. Hai trang này ghi "hợp lệ: (I1)–(I3)" và "Đầu vào: cấu trúc hợp lệ (I1)–(I3)", nhưng phải tới lec12-s03-09 mới định nghĩa.
  - lec12-s03-04, lec12-s03-10: bảng địa chỉ thùng nằm ở đâu, và vì sao NHÂN-ĐÔI-BẢNG tốn "0 khối".
  - lec12-s03-03: vì sao lấy bit **đầu** chứ không lấy bit cuối.
  - lec12-s03-05: "chuỗi tràn của j đi theo bản ghi" nghĩa là gì.
  - lec12-s03-06: trường hợp tách xong mà cả hai bản ghi vẫn dồn về một phía, phải lặp thêm vòng, không có ví dụ nào minh họa.
  - lec12-s03-03: vì sao đổi khóa từ mã giảng viên (băm tĩnh) sang dept_name (băm mở rộng).

### 3. Công thức chính

| Trang | Công thức | Sinh viên kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|---|
| lec12-s03-02 | (1+c)(t_S+t_T) | 1 thùng chính cộng c thùng tràn, mỗi thùng là một lần đọc rời (định vị + truyền) | — |
| lec12-s03-02 | n_B=(n_r/f_r)(1+d)=400·1,2=480 | số khối cần nếu xếp đầy, nhân thêm phần dự phòng | lý do chọn d=0,2; vì sao hình dùng 8 thùng cho 12 bản ghi (12/2·1,2=7,2 → 8 không ghi ra) |
| lec12-s03-02 | n_r/n_B≈20,8<f_r=25 | trung bình mỗi thùng chưa đầy nên ít tràn | giả thiết "băm đều" để trung bình có nghĩa |
| lec12-s03-02 | ⌈208,3/25⌉=9>5 | tệp tăng 10 lần mà vẫn 480 thùng thì chuỗi dài 9 khối, tệ hơn B+-Tree | chữ "n_B giữ 480" không có trên trang |
| lec12-s03-03 | 2·400=800 ≫ 1+2=3 | băm lại cả tệp đọc và ghi 400 khối; tách một thùng thì đọc 1, ghi 2 | 400 là số khối của takes, còn hình vẽ bảng giảng viên; liên hệ với "đổi mod: mọi khóa dời" (lec12-s03-02) nằm ở trang khác |
| lec12-s03-04, s03-06 | 2^g mục; 2^{g−g_j} mục trỏ tới thùng j | nhãn "1 mục, 2 mục, 4 mục" cạnh thùng | — |
| lec12-s03-09 | 2^{1−1}=1, 2^{2−1}=2, 2^{3−1}=4 | số mục trỏ tới thùng Mozart | không ghi đó là g=1,2,3 (ba khung của lec12-s03-06) |
| lec12-s03-10 | ≤32−g_j lần thử lại | mỗi lần thử lại g_j tăng 1 | không nói đây cũng là lập luận *dừng* của vòng lặp |
| lec12-s03-10 | 4+480·0,1=52>44 ms | truy vấn khoảng phải đọc mọi thùng (1 định vị + 480 khối liền), chậm hơn quét 44 ms | 480 là số thùng của băm *tĩnh*, trong khi tiêu đề nói băm *mở rộng*; thùng của băm mở rộng không nằm liền nhau thì sao |

---

## Đối chiếu trình tự NT-DSFA-14

Thuật toán chính của mạch là băm mở rộng, đi đủ vòng. Băm tĩnh là thuật toán phụ, đi vòng rút gọn.

| Bước chuẩn | Có ở đâu | Lệch |
|---|---|---|
| Bài toán | lec12-s03-00 (một câu) | **Thiếu trang bài toán riêng.** Không nhắc lại đầu vào/đầu ra (tra A=v, tệp nhận thêm bản ghi), mục tiêu 10 ms, mốc 20,5 ms và 8,2 ms của B+-Tree. |
| Ví dụ bài toán | — | **Thiếu.** Ví dụ đầu tiên (lec12-s03-02) là ví dụ chạy tay của mã giả, không phải ví dụ đặt vấn đề. |
| Ứng dụng thực tế | — | **Thiếu hoàn toàn trong mạch.** Chỉ có một dòng ở mạch 1 (lec12-s01-10: "băm: tra khóa; ít dùng vì khoảng"). |
| Tính chất của bài toán (có chứng minh) | rải rác ở lec12-s03-02 (lệch, chuỗi 9 khối) và lec12-s03-03 (800 ≫ 3) | **Lệch:** không có trang tính chất. Tính chất nằm lẫn trong trang ví dụ và trang ý tưởng, không có chứng minh hay lập luận, ví dụ "đổi số thùng thì hầu hết khóa phải dời". Mạch 2 có hẳn "Tính chất 1–4", mạch này không có. |
| Ý tưởng | lec12-s03-01 (một câu cho băm tĩnh); lec12-s03-03 (băm mở rộng) | Ổn với băm mở rộng. Nhưng lec12-s03-04 dùng trạng thái "vừa nhân đôi, chưa tách" khi NHÂN-ĐÔI-BẢNG chưa được giới thiệu. |
| Mã giả đủ bước, hàm con có tên | lec12-s03-01; lec12-s03-04 (TRA-BẢNG); lec12-s03-05 | Tốt: có hàm con, có gọi lại, có vòng "lặp". **Thiếu** mã giả tra cứu đầy đủ cho băm mở rộng (TRA-BẢNG chỉ trả về thùng, không đọc thùng và chuỗi tràn). Không có xóa. CHÈN-BĂM-TĨNH không ghi khối. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | lec12-s03-02 (5 lượt); lec12-s03-06 (7 lượt); lec12-s03-07 (5 lượt, có câu hỏi) | Đạt. Riêng lec12-s03-03 vẽ ba trạng thái cùng lúc, chưa thấy tách theo lượt bấm. |
| Cài đặt | lec12-s03-08 | Có nhưng quá cô đọng: biến `dau` không được giải thích, không có đoạn mã, không nói bảng địa chỉ để ở đâu, không nói chọn hàm băm 32 bit thế nào. |
| Đánh giá: bất biến và cách giữ | lec12-s03-09 | **Lệch vị trí:** (I1)–(I3) đã được dùng từ lec12-s03-04/05 mà tới đây mới định nghĩa. Bảng "giữ / g tăng / hai nửa" chỉ liệt kê, không lập luận. Thiếu: vì sao (I3) suy ra TRA-BẢNG đúng; vì sao vòng lặp dừng. Phi ví dụ khó hiểu. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất/xấu nhất/trung bình | lec12-s03-02 (băm tĩnh); lec12-s03-10 | Băm tĩnh có đủ ba trường hợp. **Băm mở rộng không tách ba trường hợp.** Thiếu trường hợp xấu nhất về bộ nhớ: tiền tố trùng dài làm g tăng vọt, bảng 2^g mục. Không quy ra ms. |
| Cải tiến (lặp lại từ ý tưởng) | băm mở rộng chính là cải tiến của băm tĩnh | Chấp nhận được. Có thể thêm một câu về hướng cải tiến tiếp (gộp thùng khi xóa, băm tuyến tính) nếu muốn. |
| Bài tập cuối mạch | lec12-s03-11 | Đạt. Câu "bỏ NHÂN-ĐÔI-BẢNG" bám đúng bất biến. |
| Vòng rút gọn cho băm tĩnh (ý tưởng, mã giả, độ phức tạp) | lec12-s03-01, lec12-s03-02 | Đủ ba thành phần. Nhưng độ phức tạp, tính chất và ví dụ bị dồn chung một trang quá tải (lec12-s03-02). |

---

## Nhận xét và đề xuất theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: những chỗ sinh viên không kể lại được

**(a) Định nghĩa (I1)–(I3) ngay ở lec12-s03-04.**
- Đổi hình ở lec12-s03-04 sang một trạng thái *ổn định* thay cho trạng thái "đang chèn Einstein, chưa tách". Nên dùng khung 3 của lec12-s03-06: g=2; 00, 01 → [Mozart] với g_j=1; 10 → [Wu, Einstein] với g_j=2; 11 → [Srinivasan, El Said] với g_j=2. Trạng thái này có cả thùng 2 mục lẫn thùng 1 mục.
- Đặt ba nhãn màu, mỗi nhãn một bất biến:
  - (I1) "g_j ≤ g": ô g_j xanh lục đặt cạnh ô g tím.
  - (I2) "2^{g−g_j} mục liền nhau": ngoặc gộp 00–01, ghi 2^{2−1}=2.
  - (I3) "mọi bản ghi của thùng có tiền tố g_j bit giống nhau": tô bit đầu "0" của Music trên dải khoa, nối bằng nét mảnh tới thùng Mozart.
- Thêm một dòng hệ quả: "(I3) ⇒ TRA-BẢNG luôn chỉ đúng thùng có thể chứa v".

**(b) Khép vòng mục tiêu 10 ms (lec12-s03-00 và lec12-s03-10).**
- Dòng phụ đề lec12-s03-00 nên nói rõ: "B+-Tree đệm rỗng 5 khối = 20,5 ms; đệm ba mức 2 khối = 8,2 ms; băm: 1 khối = 4,1 ms nếu bảng địa chỉ nằm trong bộ nhớ".
- Ở lec12-s03-10 thêm cột "ms" cho mỗi dòng. Vẽ lại bốn làn thời gian của lec12-s01-04b và thêm làn thứ năm "băm: 1 ô 4,1 ms", cùng vạch 10 ms nét đứt.

**(c) Nói rõ bảng địa chỉ thùng ở đâu (lec12-s03-04 hoặc lec12-s03-08).** Thêm một dòng: "bảng 2^g mục giữ trong bộ nhớ; g=3 → 8 con trỏ; takes cần bao nhiêu mục". Câu này giải thích luôn "NHÂN-ĐÔI-BẢNG: 0 khối" ở lec12-s03-10. Sửa kết luận lec12-s03-10 thành "băm: truy vấn điểm, khi bảng địa chỉ vừa bộ nhớ; khoảng: B+-Tree" để hết mâu thuẫn với lec12-s03-00.

**(d) Phi ví dụ ở lec12-s03-09.**
- Câu "tra Mozart đọc mục 0, không thấy" không cho biết thao tác nào sai. Thay bằng một hình nhỏ hai cột:
  - "đúng": TÁCH-THÙNG chia theo bit β, Mozart (0 011) ở thùng mà mục 0 trỏ tới.
  - "sai": một bước cụ thể bị làm sai, ví dụ chuyển bản ghi sang thùng mới theo bit cuối thay vì bit β. Khi đó Mozart nằm ở thùng mà mục 0 không trỏ tới. Gạch chéo mũi tên tra cứu và ghi "(I3) hỏng".
- Ở công thức 2^{1−1}, 2^{2−1}, 2^{3−1}, ghi rõ "g=1, 2, 3 (ba khung lec12-s03-06)" dưới từng số hạng.

**(e) "chuỗi tràn của j đi theo bản ghi" (lec12-s03-05, lec12-s03-08).** Viết lại: "bản ghi trong chuỗi tràn của j cũng chia theo bit β như bản ghi trong thùng".

### Ưu tiên 2: bù các bước còn thiếu trong trình tự

**(f) Thêm trang "Bài toán và vai trò" sau lec12-s03-00.**
- Đầu vào: tệp takes 10 000 bản ghi, liên tục nhận thêm bản ghi. Truy vấn A=v. Mục tiêu 10 ms.
- Đầu ra: các bản ghi có A=v.
- Khung ứng dụng: chỉ mục băm trong hệ CSDL, bảng băm trong bộ nhớ của bộ tối ưu và phép nối băm, kho khóa–giá trị. Tác giả nên chọn ví dụ hệ thống cụ thể và dẫn nguồn.
- Mỗi ứng dụng một dòng "vì sao chỉ cần truy vấn điểm".

**(g) Thêm trang "Tính chất của băm" (trước hoặc thay phần dưới của lec12-s03-02).** Mỗi tính chất một dòng, có số liệu từ hình 12 mã giảng viên:
- (T1) Cùng khóa thì cùng thùng → 1 khối.
- (T2) Băm đều → trung bình n_r/n_B bản ghi mỗi thùng. Ở hình: 12/8 = 1,5 < 2.
- (T3) Băm phá thứ tự → 10101, 12121, 15151 rơi vào thùng 3, 7, 5. Chuyển câu này từ lec12-s03-10 về đây.
- (T4) n_B cố định → chuỗi dài n_r/(n_B f_r): từ 1 khối thành 9 khối khi tệp tăng 10 lần.
- (T5) Đổi số thùng thì phần lớn khóa phải dời. Đề xuất một hình hai cột tính sẵn từ tổng chữ số:
  - "mod 8 → mod 9": 10/12 khóa đổi thùng, chỉ 10101 (3) và 12121 (7) đứng yên.
  - "mod 8 → mod 16": 7/12 khóa đổi thùng, vì mọi thùng cùng tách một lúc.
  - Đặt cạnh băm mở rộng: chỉ tách thùng đầy, dời tối đa f_r bản ghi.

  Hình này chính là chứng minh trực quan cho 800 ≫ 3 ở lec12-s03-03.

**(h) Tách lec12-s03-02 thành hai trang.**
- *Trang 1:* hình 8 thùng với tra 22222 (1 khối) và 98345 (2 khối). Ghi thêm "f_r = 2 trong hình; n_B = (12/2)·1,2 = 7,2 → 8" để công thức n_B có ví dụ ngay trên hình.
- *Trang 2:* chi phí và tăng trưởng. Vẽ biểu đồ đường: trục ngang n_r (10 000 → 100 000), trục dọc số khối đọc. Đường băm tĩnh với 480 thùng đi từ 1 lên 9. Đường B+-Tree nằm ngang ở 5. Đánh dấu giao điểm, ghi "từ khoảng ... bản ghi, băm tĩnh thua". Chuyển dòng "100 000 bản ghi · chuỗi 9 khối" ra khỏi hình thùng, vì đặt ở đó dễ hiểu nhầm là một phần của ví dụ 12 mã.

**(i) Thêm mã giả TRA-MỞ-RỘNG(v) ở lec12-s03-04:** "j ← TRA-BẢNG(v); đọc thùng j; đi theo chuỗi tràn; xuất bản ghi có A=v". Lec12-s03-10 dòng "tra cứu: 1; có tràn: 1+c" sẽ có hàm tương ứng.

### Ưu tiên 3: tăng tính trực quan

**(j) lec12-s03-03.**
- Cho ba trạng thái hiện theo lượt bấm, và tách khung thứ ba làm hai:
  - "NHÂN-ĐÔI-BẢNG: g=1, mục 0 và mục 1 cùng trỏ thùng cũ";
  - "TÁCH-THÙNG theo bit 1: Srinivasan, Wu sang thùng mới; thử lại, Mozart vào thùng cũ".
- Thêm một dòng giải thích bit đầu: "dùng bit đầu: mục π tách thành π0, π1 nằm liền nhau → (I2)". Liên kết với dòng "mục i thành 2i, 2i+1" ở lec12-s03-08.
- Đổi chú thích công thức: "(2) 400 khối của takes".
- Thêm một dòng vì sao đổi khóa sang dept_name: khóa có giá trị trùng, cần để minh họa luật dừng ở Brandt.

**(k) lec12-s03-05.**
- Thêm sơ đồ quyết định bốn nhánh, dùng đúng bốn đáp án của câu hỏi ở lec12-s03-07: còn chỗ → chèn thẳng; trùng hết giá trị băm → nối tràn; g_j = g → nhân đôi rồi tách; g_j < g → tách. Mỗi nhánh tô một màu.
- Ở lec12-s03-06 và lec12-s03-07, gắn nhãn màu tương ứng cho từng lần chèn: Einstein = nhân đôi + tách, El Said = chèn thẳng, Gold = nhân đôi + tách, Katz = tách, Brandt = tràn.

**(l) lec12-s03-06.**
- Ghi rõ bước "thử lại" sau mỗi lần tách, ví dụ một mũi tên cong "lặp: TRA-BẢNG lại".
- Thêm một ca tách hai vòng, dùng chính dữ liệu đã có: từ g = 1 với thùng 1 = [Srinivasan 1111, El Said 1100], chèn Califieri (History 1100).
  - Vòng 1: nhân đôi lên g = 2, tách theo bit 2. Cả hai bản ghi có bit 2 bằng 1 nên cùng sang thùng 11, thùng 10 rỗng.
  - Thử lại: Califieri vào mục 11, thùng lại đầy.
  - Vòng 2: nhân đôi lên g = 3, tách theo bit 3. Srinivasan sang 111, El Said ở 110. Califieri vào [El Said, Califieri].

  Ca này cho thấy vì sao mã giả cần vòng "lặp".

**(m) lec12-s03-08.** Thêm 6–10 dòng mã Python hoặc chú thích cụ thể:
- `dau = (pi >> (g - gj)) << (g - gj)`, tức mục đầu tiên trỏ tới thùng j;
- bảng là list con trỏ trong bộ nhớ;
- giá trị băm là chuỗi 32 bit;
- mỗi thùng là một khối, có con trỏ tới thùng tràn.

**(n) lec12-s03-09: chuyển bảng thành lập luận ngắn.** Mỗi ô "giữ" kèm một mệnh đề. Ví dụ ô TÁCH-THÙNG/(I3): "mục nửa sau có bit β = 1, bản ghi có bit β = 1 sang z, nên tiền tố β bit khớp". Thêm hai dòng:
- "Đúng: (I3) ⇒ v chỉ có thể nằm ở thùng TRA-BẢNG(v)";
- "Dừng: mỗi vòng lặp tăng g_j, mà g_j ≤ 32".

**(o) lec12-s03-10.**
- Tách bảng thành ba cột tốt nhất / trung bình / xấu nhất cho tra cứu và chèn.
- Thêm trường hợp xấu về bộ nhớ: hai khóa trùng 20 bit đầu → g ≥ 21 → bảng ≥ 2^21 ≈ 2 triệu mục chỉ vì một thùng.
- Phần truy vấn khoảng: ghi rõ 480 là của băm tĩnh. Thêm dòng cho băm mở rộng: thùng không liền nhau nên mỗi thùng một lần định vị, cỡ (số thùng) × 4,1 ms.

---

## Tóm tắt điểm mạnh

- Ví dụ chạy tay ở lec12-s03-06 và lec12-s03-07 rất tốt: cùng một dải giá trị băm 4 bit, bit đang xét viền đậm, nhãn "1 mục / 2 mục / 4 mục", đi qua cả bốn nhánh của CHÈN-MỞ-RỘNG, có câu hỏi dự đoán trước lời giải.
- Màu ký hiệu nhất quán (g tím, g_j xanh lục). Mã giả có hàm con đặt tên và gọi lại rõ.
- Câu hỏi cuối lec12-s03-11 bám đúng bất biến.
- Ví dụ băm tĩnh dùng lại 12 mã giảng viên đã quen từ mạch 1–2, và số 400, 44 ms của takes.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 7,5 |

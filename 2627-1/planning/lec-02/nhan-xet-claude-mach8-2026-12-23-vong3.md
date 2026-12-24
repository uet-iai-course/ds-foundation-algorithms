# Nhận xét của Claude CLI (thay Codex): mạch 8 "Tổng kết", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `378d244`; 8 trang (lec02-s08-00, lec02-s08-01, lec02-s08-02, lec02-s08-03, lec02-s08-04, lec02-s08-05, lec02-s08-06, lec02-s08-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach8-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 8) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/8

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec02-s08-00, lec02-s08-01, lec02-s08-02, lec02-s08-03, lec02-s08-04, lec02-s08-05, lec02-s08-06, lec02-s08-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s08-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Đã đọc xong 8 ảnh, `mach.md`, nhận xét lần trước và các mạch khác. Báo cáo như sau.

# Nhận xét bản sửa (vòng 3): Mạch 8 «Tổng kết» (lec02-s08-00 … lec02-s08-07)

## Kể lại như sinh viên

*Tôi chỉ dựa vào ảnh và chữ trên 8 trang. Ký hiệu học ở mạch trước ($H$, $I$, $q$, $\rho$, $g$, ⊕) coi như đã biết. Chỗ nào mặt trang không đủ để kể lại thì ghi rõ.*

### 1. Ý đồ của phần này

Ba bài toán (đếm từ, nhân ma trận với véc-tơ, nhân hai ma trận) đều tính những tổng có số hạng nằm rải trên nhiều máy. Với mỗi bài phải chọn một khóa để gom đủ số hạng của từng tổng về một reducer, và phải đọc ($I$) và gửi ($H$) càng ít càng tốt (lec02-s08-01). Phần này đi theo thứ tự: câu hỏi và ba khung ví dụ (lec02-s08-01) → bảng sáu thuật toán (lec02-s08-02) → bất biến và cận (lec02-s08-03) → bài tập $N=12$ (lec02-s08-04) → câu hỏi tự kiểm tra, bài tập về nhà, tài liệu.

- **Vì sao phải gửi ít** (mạng 1 Gb/s nhiều máy dùng chung, 400 TB): **không rút ra được từ trang chiếu** (lec02-s08-00, lec02-s08-01). Trên trang chỉ có nhãn «gom qua mạng».

### 2. Từng phương pháp

| Phương pháp | Ý tưởng (một câu) | Kể từng bước bằng lời | Vì sao giải được | Khác cách trước |
|---|---|---|---|---|
| Đếm từ (khóa $w$) | Mọi lần gặp một từ đều về một reducer. | Máy 1 đọc «mèo chó mèo», máy 2 đọc «chó chim». Hai cặp (chó, 1) qua mạng về «chó: 2» (lec02-s08-01). | Kể được: «mọi cặp của $w$ về một lần Reduce» (lec02-s08-02). | — |
| Combine | Gộp cặp cùng khóa tại máy trước khi gửi. | Máy 1 gửi (mèo, 2), «$H$: 5 còn 4 cặp» (lec02-s08-01). | Kể được: «⊕ kết hợp, giao hoán». | Gửi ít hơn, đầu ra như cũ. Hình chỉ vẽ trạng thái *sau* khi gộp, nên con số 5 phải tự nhớ. |
| Trung bình bằng $(s,c)$ | Gửi cặp tổng–số lượng, chia ở cuối. | Chỉ có «$(15,3)\to\mu=5$; gửi $(s,c)$, chia ở cuối» (lec02-s08-02). Từ câu 2 ở lec02-s08-05 suy được $s/c$ là trung bình, nên $c$ là số lượng. | **Vì sao không gửi luôn trung bình cục bộ (3 và 9 cho 6 ≠ 5): không rút ra được từ trang chiếu** (lec02-s08-02). | Không kể được. |
| $Av$ theo hàng (khóa $i$) | Reducer hàng $i$ cộng các tích của hàng đó. | Hàng 4: 1, 2, 0, 8 → $y_4=11$ (lec02-s08-01). | Kể được: «$a_{ij}$ góp vào $y_i$». | — |
| $Av$ theo dải | Cắt cột $A$ và $v$ ở cùng chỗ, mỗi phần chỉ đọc đoạn $v$ của mình. | Vạch đứt giữa $v_1,v_2$ và $v_3,v_4$; «$I=16+4\cdot4=32$; dải: $16+4\cdot2=24$» (lec02-s08-01). | Kể được phần lớn: hệ số 2 khớp với «2 dải» và «dải chỉ cần đoạn $v$». **Thừa số 4 là số tác vụ: không rút ra được từ trang chiếu** (lec02-s08-01): không hình nào vẽ tác vụ. | Đọc ít hơn. **Lợi ích chính là $v$ vừa bộ nhớ: không rút ra được từ trang chiếu** (lec02-s08-01, lec02-s08-02). |
| $AB$ theo ô (khóa $(i,k)$) | Mỗi ô một reducer, nhận trọn hàng $i$ của $A$ và cột $k$ của $B$. | Ô (1, 3), dải hàng 1 của $A$, dải cột 3 của $B$ (lec02-s08-01). «Mỗi phần tử tới $N$ ô», $H=2N^3=128$, $q=8$ (lec02-s08-02). | Kể được. Thừa số $2N^2$ (số phần tử) phải tự ghép. | — |
| Nhóm hàng–cột (khóa $(\hat\imath,\hat k)$) | Một reducer tính cả một khối của $AB$. | **Không rút ra được từ trang chiếu** (lec02-s08-01, lec02-s08-02). Không hình nào vẽ reducer của nhóm. Chỉ có «$g$ bản sao thay cho $N$», «64, $q=16$, bằng cận». | Chỉ biết kết luận. | Ít bản sao hơn, đổi lại reducer lớn hơn ($q$ 8 → 16): phải tự suy. |
| Hai công việc (khóa $(\hat\imath,\hat\jmath,\hat k)$) | Reducer chỉ nhận một khối $A$ và một khối $B$, tính tổng bộ phận; việc 2 cộng các tổng đó. | Khối (1, 2), «khối 2×2 của A / của B», «thêm nhóm j», «64 + 32», «96 < 128» (lec02-s08-01). **Việc 2 cộng mấy tổng mỗi ô và 32 là gì: không rút ra được từ trang chiếu** (lec02-s08-01). | Ghép được hai trang: cận chỉ áp dụng khi «reducer tính trọn ô» (lec02-s08-03), còn ở đây reducer chỉ tính «tổng bộ phận» (lec02-s08-02). | Cùng $q=8$, gửi 96 thay cho 128. |
| Cận một công việc | Không thuật toán một việc nào gửi dưới $4N^4/q$. | Chỉ có kết luận (lec02-s08-03). **Vì sao thì không rút ra được từ trang chiếu**: không có ý «reducer cỡ $q$ phủ tối đa $q^2/4N^2$ ô». | Kể được kết luận và điều kiện. | — |
| Bất biến chung | Với mỗi khóa, ⊕ các giá trị trên mọi máy không đổi qua từng bước. | Bảng bốn bước – «giữ nhờ» (lec02-s08-03). **Không đổi so với cái gì (bằng $c(w)$, $y_i$), và bất biến nào cho ba thuật toán $AB$: không rút ra được từ trang chiếu** (lec02-s08-03). | Kể được một phần, chỉ cho các bài tổng theo khóa. | — |

### 3. Từng công thức chính

- **«$H$: 5 còn 4 cặp», «$y_4=11$»** (lec02-s08-01): kể được.
- **$I=16+4\cdot4=32$, dải $16+4\cdot2=24$** (lec02-s08-01, lec02-s08-02): 16 khớp với 16 ô của lưới; thừa số 2 khớp với hai đoạn $v$. **Thừa số 4 đầu tiên (số tác vụ Map) không rút ra được từ trang chiếu.**
- **«64 + 32», «96 < 128»** (lec02-s08-01): đã tách. Nhưng **64 là bản sao, 32 là tổng bộ phận thì không rút ra được từ trang chiếu**. Nhãn «tổng bộ phận» lại đứng ngay trước «96 < 128», nên rất dễ đọc thành «tổng bộ phận = 96».
- **$H=2N^3=128$**: kể được thừa số $N$; thừa số $2N^2$ phải tự ghép.
- **$H=4N^4/q=64$, $q=16$ và $H=3\sqrt2N^3/\sqrt q=96$** (lec02-s08-02): trên chính trang này không có thành phần. Ghép được với $H=2gN^2$, $q=2N^2/g$ và $H_1+H_2=3gN^2$ ở lec02-s08-04. Số 3 = 2 + 1 giờ đọc được qua «64 + 32» và «864 + 432»: tiến bộ so với bản trước.
- **$(15,3)\to\mu=5$**: đọc được là 15/3. $s$, $c$ là tổng và số lượng thì phải suy.
- **Reduce $=\phi(\bigoplus L)$** (lec02-s08-03): **$\phi$ là gì (ví dụ $s/c$) không rút ra được từ trang chiếu.**
- **«Combine: $H$ từ tổng số khóa mỗi tác vụ tới số cặp phát»** (lec02-s08-03): viết bằng lời nên giờ kể được. Nhưng hai đầu là trường hợp tốt nhất và xấu nhất thì không được gọi tên, và không có ví dụ $4\le H\le5$.
- **$H\ge4N^4/q$** (lec02-s08-03): kể được kết luận. Từng thừa số đến từ đâu: không rút ra được.
- **lec02-s08-04**: hai công thức đầu trang không ghi thuộc thuật toán nào. Cột $H\cdot q$ được câu kết luận giải thích. $\rho\ge288/32$ tự tính được ($288=2\cdot12^2$). Cột «$q\le32$» đọc được. Tôi kiểm lại mọi số: $3456\cdot24=864\cdot96=82944=4\cdot12^4$; $1296\cdot32=41472$; $2592=82944/32$. Tất cả đúng.
- **$(s,s_2,c)$, $\phi=s_2/c-(s/c)^2$** (lec02-s08-05): $s_2=\sum x^2$ đã ghi, nên kể được: trung bình bình phương trừ bình phương trung bình.
- **$\beta\ge10^6/10^5=10$, $I=10^7+100\cdot10^5$** (lec02-s08-05): kể được.
- **$F_A+mF_v$** (lec02-s08-05): chỉ có đáp số. «Mỗi phần trọn khối» khó hiểu.

**Tóm lại:** so với vòng trước, sinh viên giờ kể được cách tính $I$ của dải (trừ thừa số tác vụ), cấu tạo 96 = 64 + 32 (nhưng chưa biết số nào là gì), và đọc được bảng ở cùng $N=4$. Vẫn chưa kể được: cơ chế nhóm hàng–cột, bẫy trung bình cục bộ, lý do của cận, bất biến cho $AB$, và vì sao phải gửi ít.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|
| Phụ đề lec02-s08-00 thêm lý do (cụm 1 000 máy, gửi qua mạng ít nhất) | **Chưa làm** | Phụ đề vẫn chỉ liệt kê chủ đề. |
| Khung 1: nhãn $H$ | **Đã làm** | «H: 5 còn 4 cặp», màu lam, khớp màu của bảng. Chưa có lượt bấm cho thấy hai (mèo, 1) trước khi gộp. |
| Khung 2: phép tính $I$ | **Đã làm, tốt** | «I = 16 + 4·4 = 32», «dải: 16 + 4·2 = 24», màu cam. |
| Khung 2: bốn hộp tác vụ đọc $v$ | **Chưa làm** | Thừa số 4 (số tác vụ) vẫn không thấy trên hình. |
| Khung 3: tách $96=64+32$ | **Đã làm, chưa đủ** | Có «64 + 32», nhưng không ghi số nào là bản sao, số nào là tổng bộ phận. Nhãn «tổng bộ phận» đặt cạnh 96 gây hiểu nhầm. |
| Khung 3: khối vuông, nhãn $\hat\jmath$, mũi tên «việc 2 cộng» | **Chưa làm** | «Khối 2×2 của A» vẫn là thanh đứng hẹp, «của B» vẫn là thanh ngang dẹt. Hai khung nét đứt lệch nhau vẫn không có nhãn. |
| Bảng lec02-s08-02: số ở $N=4$ cho ba dòng $AB$ | **Đã làm, tốt** | 128 / 64 / 96 nối được với lec02-s08-01. Cột «Ví dụ» giờ đồng loại. |
| Bảng hiện dần | **Đã làm** | Sáu lượt, mỗi dòng một lượt. |
| Chuỗi «điểm nghẽn → đổi gì», dòng cải tiến thụt vào | **Chưa làm** | Dòng gốc và dòng cải tiến vẫn ngang hàng. «Combine, trung bình» và «theo hàng, dải» vẫn gộp chung một dòng. |
| Ví dụ trung bình có bẫy $6\ne5$ | **Chưa làm** | |
| lec02-s08-03: viết lại bất biến «bằng …» | **Chưa làm** | Câu bất biến giữ nguyên, vẫn mơ hồ. |
| lec02-s08-03: dòng Map | **Đã làm** | «mỗi số hạng đọc một lần». |
| lec02-s08-03: chú giải $\mathcal K(Z_p)$, $\lvert Z\rvert$, $\phi$ | **Làm một phần** | Bỏ công thức, thay bằng lời «từ tổng số khóa mỗi tác vụ tới số cặp phát»: dễ đọc hơn. $\phi$ vẫn chưa chú giải. Nhãn tốt nhất / xấu nhất không có. |
| lec02-s08-03: làn số ví dụ, bất biến cho $AB$, trực giác cận, thời gian / bộ nhớ | **Chưa làm** | Một phần ba dưới trang vẫn trống. |
| lec02-s08-04: cột «vừa $q\le32$?» | **Đã làm** | Dấu ✗ ở dòng nhóm chặn được phần lớn cái bẫy «864 < 1296». Chưa tô màu. |
| lec02-s08-04: câu hỏi đủ ý, lượt bấm «một việc vừa $q\le32$ ⇒ $g=12$» | **Chưa làm** | Câu hỏi vẫn ghi «$g=3$» trong khi dòng đầu dùng $g=N$. Không nói 32 là giới hạn bộ nhớ của reducer. |
| lec02-s08-05: định nghĩa $s_2$, lý do cho đáp án | **Làm phần lớn** | Câu 2 và câu 3 đã có lý do. Câu 1 vẫn chỉ có đáp số. |
| Đưa lec02-s08-05 lên trước bài tập | **Chưa làm** | |
| lec02-s08-06: 02.9 về mục 3 | **Đã làm** | |
| lec02-s08-06: kiểm 02.14 | **Chưa làm** | «02.14 (trên lớp: b, c)» vẫn không có trang nào ở mạch 9 (mạch 9 có 02.6, 02.7, 02.9, 02.8). |
| Gộp lec02-s08-06 với lec02-s08-07 | **Chưa làm** | Mạch vẫn 8 trang. Phần giảng (mạch 1–8) vẫn $11+12+10+8+5+7+11+8=72/72$. |
| Nhắc thời gian pha, mức tăng tốc (mục tiêu học tập ở lec02-s01-03) | **Chưa làm** | |

**Đánh giá chung:** vòng này sửa tốt phần *số liệu* (I, 64 + 32, $N=4$ trong bảng, cột $q\le32$, $s_2$). Phần *hình* (khung 3) và *đánh giá* (lec02-s08-03) gần như giữ nguyên.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch tổng kết không có thuật toán mới, nên chỉ xét trình tự lớn và bước đánh giá. Ứng dụng không bị lặp, trang chiếu không có đoạn mã: **đúng quy tắc**. Các chỗ còn lệch:

1. **Tính chất bài toán.** «Mỗi số hạng góp vào 1 hay $N$ tổng» (lec02-s01-11) giờ có trong cột «Vì sao» («$a_{ij}$ góp vào $y_i$», «mỗi phần tử tới $N$ ô») ở lec02-s08-02. Nhưng ở lec02-s08-01, nơi đặt bài toán, tính chất này chưa được nói ra, mà chính nó giải thích vì sao khung 3 phải nhân bản.
2. **Cải tiến chưa thành chuỗi** (lec02-s08-02). Gốc → cải tiến không được tách. Thứ tự «Combine» rồi «trung bình» trên cùng một dòng làm mất lý do của cải tiến (trung bình không kết hợp).
3. **Đánh giá thiếu trục** (lec02-s08-03):
   - *Thời gian:* $T_P$, mức tăng tốc, $N^3$ phép nhân, $N^2(g-1)$ phép cộng.
   - *Bộ nhớ:* $N\to N/\beta$, $q$.
   - *Tốt nhất / xấu nhất:* khoảng Combine không gọi tên; lệch tải không có.
4. **Bất biến chỉ phủ bài tổng theo khóa** (lec02-s08-03). «$L_{(i,k)}$ gồm đúng hàng $i$, cột $k$» (lec02-s06-04) và bất biến của tổng bộ phận không được tổng kết.
5. **Bài tập không đứng cuối.** lec02-s08-04 (bài tập) đứng trước lec02-s08-05 (tự kiểm tra). Nên đổi chỗ để bài tập là phần chốt.
6. **Hiện dần:** lec02-s08-01 và lec02-s08-02 có; lec02-s08-03 vẫn hiện cả bảng một lúc.

---

## Vấn đề còn lại theo trang

**lec02-s08-00.** Phụ đề chỉ nêu cách làm, không nêu lý do.

**lec02-s08-01.**
- Khung 1: chỉ có trạng thái sau Combine. Nhãn «gộp tại máy» đè lên viền hộp máy 1.
- Khung 2: không có tác vụ, nên «4·4» chưa có nghĩa. Hình hàng 4 → $y_4$ kể chuyện khác với dòng $I$ ngay dưới.
- Khung 3:
  - Hai «khối 2×2» vẽ thành thanh, trông như hàng của $A$ và cột của $B$ (tức là theo ô).
  - Hai khung nét đứt không có nhãn $\hat\jmath$.
  - Không có bước việc 2 cộng.
  - Nhãn «tổng bộ phận» lệch: nằm cạnh 96, không nằm dưới 32.
  - Lớp cuối thay mất hình ô (1, 3), nên trạng thái cuối không còn hình theo ô để so sánh; chỉ còn câu chốt nói đến 128.
- Không khung nào vẽ nhóm hàng–cột.

**lec02-s08-02.**
- **Bẫy mới:** dòng «nhóm» ghi 64 ở $q=16$, còn hai dòng kề bên ở $q=8$. Sinh viên dễ đọc «nhóm 64 < hai việc 96». Đây chính là lỗi «so khác $q$» đã sửa ở lec02-s08-01. Ở $q=8$, $N=4$: nhóm buộc $g=4$, tức là theo ô, 128.
- Dòng theo ô không ghi «bằng cận», trong khi lec02-s08-01 ghi «128 = cận».
- «Vì sao» của hai việc không nói ý cốt lõi: reducer không tính trọn ô, nên cận không áp dụng.
- Ngoặc kép «((i, k))» rối.
- Dòng «Combine, trung bình» gộp hai ý.

**lec02-s08-03.**
- Bất biến «chờ gửi … không đổi» mơ hồ. Ở bước phân phối và Reduce, giá trị không còn «chờ gửi»; câu cũng không nói «bằng đầu ra cần tính».
- $\phi$ chưa chú giải.
- Cận không có trực giác.
- Không có thời gian, bộ nhớ, tốt nhất / xấu nhất, bất biến cho $AB$.
- Một phần ba trang trống.

**lec02-s08-04.**
- Câu hỏi nén, mâu thuẫn «$g=3$» với dòng $g=N$, không nói 32 đến từ đâu.
- Hai công thức đầu trang không ghi tên thuật toán.
- Kết luận «gửi nửa cận» so với một cận *không đạt được* ở $q=32$ ($g\mid12$, $288/g\le32$ ⇒ $g=12$). So với cách một việc chạy được thật (theo ô, 3456), hai việc chỉ gửi 0,375 lần. Trang chưa nói ý này.

**lec02-s08-05.**
- Câu 1 chỉ có đáp số; «mỗi phần trọn khối» khó hiểu.
- Hơn nửa trang trống.
- Đứng sau bài tập.

**lec02-s08-06.** 02.14 không có trang tương ứng.

**lec02-s08-07.** Ít nội dung, nên gộp với lec02-s08-06.

---

## Đề xuất (giữ trần 72 trang)

Gộp lec02-s08-06 với lec02-s08-07 (bớt 1 trang). Mọi bổ sung khác nằm trong chỗ trống của các trang có sẵn. Mạch 8 còn 7 trang, phần giảng còn 71/72. Nếu lec02-s08-03 quá chật, có thể dùng chính trang vừa bớt cho một trang «Đánh giá: thời gian, bộ nhớ», tổng vẫn 72/72.

| Mới | Từ trang | Thay đổi |
|---|---|---|
| 1 | lec02-s08-00 | Phụ đề có lý do |
| 2 | lec02-s08-01 | Hộp tác vụ ở khung 2; vẽ lại khung 3 |
| 3 | lec02-s08-02 | Chuỗi cải tiến; sửa bẫy $q$ ở dòng nhóm |
| 4 | lec02-s08-03 | Bất biến «bằng», bất biến $AB$, trực giác cận, thời gian / bộ nhớ, hiện dần |
| 5 | lec02-s08-05 (đưa lên trước) | Lý do cho câu 1 |
| 6 | lec02-s08-04 (bài tập cuối) | Câu hỏi đủ ý, lượt bấm «một việc vừa $q\le32$» |
| 7 | lec02-s08-06 + lec02-s08-07 (**gộp**) | Bài tập về nhà (sửa 02.14), tài liệu, Bài 03 |

### Trang 1 (lec02-s08-00)

Phụ đề: «Mỗi đầu ra là một tổng có số hạng rải trên 1 000 máy; chọn khóa gom đủ, gửi qua mạng ít nhất.» Nếu muốn giữ danh sách chủ đề, đặt câu này lên trước danh sách.

### Trang 2 (lec02-s08-01)

- **Khung 1.** Lượt a: máy 1 có ba thẻ (mèo, 1), (chó, 1), (mèo, 1), nhãn «$H=5$». Lượt b: hai thẻ mèo chập thành (mèo, 2), nhãn «$H$: 5 còn 4». Dời «gộp tại máy» ra khỏi viền hộp.
- **Khung 2.** Thay hình «tích hàng 4» bằng bốn hộp nhỏ $A_{11},A_{12},A_{21},A_{22}$ dưới lưới, mỗi hộp kèm thanh $v$ bốn ô.
  - Lượt a: mọi ô $v$ đều tô; dưới hình ghi «$I=\underbrace{16}_{\text{bản ghi}}+\underbrace{4}_{\text{tác vụ}}\cdot\underbrace{4}_{\text{số }v}=32$».
  - Lượt b: $A_{11},A_{21}$ chỉ tô $v_1,v_2$; $A_{12},A_{22}$ chỉ tô $v_3,v_4$; ô thừa gạch xám; nhãn «dải: $16+4\cdot2=24$».
  - Phép tính $y_4=11$ đã có ở bảng tổng kết và mạch 4, có thể bỏ khỏi khung này.
- **Khung 3** ($N=4$, $q=8$). Vẽ $A$ 4×4 bên trái, $B$ 4×4 phía trên, $AB$ ở giữa, như hình ở lec02-s07-05.
  - Lượt a (theo ô): ô (1, 3), hàng 1 của $A$, cột 3 của $B$ tô màu. Nhãn «$q=4+4$; mỗi phần tử tới 4 ô: 128 = cận».
  - Lượt b (hai việc): khối (1, 2) của $AB$ viền đậm. Hai cặp khối **vuông** 2×2 vẽ ngay trên $A$, $B$:
    - màu đậm, nhãn $\hat\jmath=1$: $A$ hàng 1–2 × cột 1–2 và $B$ hàng 1–2 × cột 3–4;
    - màu nhạt, nhãn $\hat\jmath=2$: $A$ hàng 1–2 × cột 3–4 và $B$ hàng 3–4 × cột 3–4.
  - Trong ô (1, 3): hai thẻ $x_{1\hat13}$, $x_{1\hat23}$, mũi tên «việc 2 cộng» về $(AB)_{13}$.
  - Nhãn: «$H=\underbrace{64}_{\text{2 bản sao}}+\underbrace{32}_{\text{tổng bộ phận}}=96<128$».
  - Giữ ô (1, 3) của lượt a ở dạng mờ để còn thấy hai cách cạnh nhau.
- Thêm nửa câu dưới câu hỏi: «$a_{ij}$ góp vào 1 tổng, phần tử của $A$, $B$ góp vào $N$ tổng: phải nhân bản».

### Trang 3 (lec02-s08-02): chuỗi cải tiến

Mỗi lượt bấm hiện một bài toán. Dòng cải tiến thụt vào, có ↳.

| Thuật toán (khóa) | Điểm nghẽn → đổi gì | Ví dụ ($N=4$) | Vì sao đúng |
|---|---|---|---|
| đếm từ ($w$) | — | $H=5$ | mọi cặp của $w$ về một Reduce |
| ↳ Combine | gửi (mèo, 1) hai lần → gộp tại máy | $H=4$ | ⊕ kết hợp, giao hoán |
| ↳ trạng thái $(s,c)$ | trung bình cục bộ $(3+9)/2=6\ne5$ → gửi (6, 2), (9, 1) | $(15,3)\to5$ | chia ở cuối |
| $Av$ theo hàng ($i$) | — | $I=32$ | $a_{ij}$ chỉ góp vào $y_i$ |
| ↳ dải | $v$ 8 TB không vừa máy → cắt đoạn | $I=24$ | cột $j$ chỉ cần $v_j$ |
| $AB$ theo ô ($(i,k)$) | — | $H=128$, $q=8$, bằng cận | mỗi phần tử tới $N$ ô |
| ↳ nhóm ($(\hat\imath,\hat k)$) | $N$ bản sao → reducer tính một khối | $q=16$: $H=64$, bằng cận; $q=8$: buộc $g=4$, tức theo ô | $g$ bản sao thay $N$ |
| ↳ hai việc ($(\hat\imath,\hat\jmath,\hat k)$) | cận một việc → reducer chỉ tính tổng bộ phận | $q=8$: $64+32=96$ | không tính trọn ô nên cận không áp dụng; việc 2 cộng $g$ tổng mỗi ô |

### Trang 4 (lec02-s08-03): đánh giá đủ trục, hiện từng dòng

- Bất biến: «Từ sau Map đến trước Reduce, với mỗi khóa: ⊕ mọi giá trị của khóa đó trên các máy **bằng** ⊕ mọi số hạng của tổng cần tính. Reduce phát $\phi(\cdot)$, ví dụ $\phi(s,c)=s/c$; đếm từ: $\phi$ giữ nguyên.»
- Thêm cột ví dụ vào bảng bốn bước:
  - mèo: $[1,1]\to[2]\to[2]\to2$;
  - $y_4$: $[1,2]\,|\,[0,8]\to[3]\,|\,[8]\to[3,8]\to11$.
- Dòng $AB$: «theo ô, nhóm: reducer nhận đủ hàng $i$, cột $k$; hai việc: $x_{i\hat\jmath k}$ đủ các $j$ của nhóm $\hat\jmath$, việc 2 cộng $g$ tổng.»
- Ghi nhãn hai đầu khoảng Combine: «tốt nhất: mỗi tác vụ một khóa; xấu nhất: không gộp được gì», kèm ví dụ «$4\le H\le5$».
- Trực giác cận, ngay dưới dòng cận: «reducer cỡ $q$ giữ trọn $s$ hàng, $t$ cột: $s+t\le q/N$, phủ tối đa $q^2/4N^2$ ô. $N=4$: $q=8$ → 1 ô/reducer → 16 × 8 = 128; $q=16$ → 4 ô → 4 × 16 = 64.» Hai số này khớp đúng với lec02-s08-01 và lec02-s08-02.
- Dòng «Thời gian, bộ nhớ»:
  - $T_P=(n/P-1+P-1)\tau$; $n=16$, $P=4$: $6\tau$, $S_4=2{,}5$;
  - $Av$: bộ nhớ $N\to N/\beta$;
  - $AB$: $N^3$ phép nhân ở mọi cách; hai việc thêm $N^2(g-1)$ phép cộng;
  - lệch tải: Reduce $\ge(c(w^*)-1)\tau$ khi không Combine.

### Trang 5 (lec02-s08-05, đưa lên trước bài tập)

Câu 1: «$m$ tác vụ, mỗi tác vụ đọc trọn khối $A$ của mình và cả $v$: $F_A+mF_v$». Bỏ cụm «mỗi phần trọn khối».

### Trang 6 (lec02-s08-04, bài tập cuối mạch)

- Câu hỏi: «$N=12$, reducer giữ tối đa 32 giá trị. Tính $H$, $q$ của theo ô ($g=12$), nhóm ($g=3$), hai việc ($g=3$); so với cận một việc ở $q=32$.»
- Gắn nhãn hai công thức: «một việc, nhóm $g$» và «hai việc».
- Tô đỏ nhạt dòng nhóm (✗).
- Thêm lượt bấm 6: «Một việc vừa $q\le32$: $288/g\le32$, $g\mid12$ ⇒ $g=12$ (theo ô), $H=3456$; hai việc 1296, bằng 0,375 lần. Cận 2592 không đạt được với $g$ nguyên.»

### Trang 7 (gộp lec02-s08-06 và lec02-s08-07)

- Bảng bài tập rút còn hai dòng «trên lớp / về nhà», có cột mạch. Sửa hoặc bỏ «02.14 (trên lớp: b, c)».
- Ba tài liệu, mỗi tài liệu một dòng.
- Câu nối: «Bài 03: PageRank lặp $y=Av$, dùng lại nhân theo dải.»

---

## Chấm điểm

Vòng trước: 7,5 · 6 · 7,5 · 6,5 · 7 · 6,5 · 7.

Mục Kể lại như sinh viên vẫn chưa làm được đầy đủ: thiếu cơ chế nhóm hàng–cột, bẫy trung bình, lý do của cận, bất biến cho $AB$, lý do phải gửi ít, và nghĩa của 64 / 32. Vì vậy «Ý đồ của mạch» và «Hiểu trực quan thuật toán» chưa thể đạt 9. Ý 3 cũng chưa đầy đủ, nên «Liên kết ví dụ–toán» chưa thể đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |

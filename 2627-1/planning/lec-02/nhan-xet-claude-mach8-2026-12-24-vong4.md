# Nhận xét của Claude CLI (thay Codex): mạch 8 "Tổng kết", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d2561ad` cộng thay đổi chưa commit; 8 trang (lec02-s08-00, lec02-s08-01, lec02-s08-02, lec02-s08-03, lec02-s08-04, lec02-s08-05, lec02-s08-06, lec02-s08-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach8-2026-12-23-vong3.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản sửa (vòng 4): Mạch 8 «Tổng kết» (lec02-s08-00 … lec02-s08-07)

Tôi đã đọc 8 ảnh, `mach.md`, nhận xét lần trước và chữ của các mạch 1–7 và 9. Mọi con số trên trang đều đúng khi tính lại, kể cả 128, 64, 96 = 64 + 32, 3456, 864, 1296, 2592, 82944, 41472, 3/8 và $10^7+100\cdot10^5$.

---

## Kể lại như sinh viên

*Tôi chỉ dựa vào ảnh và chữ trên 8 trang. Ký hiệu học ở mạch trước ($H$, $I$, $q$, $\rho$, $g$, ⊕) coi như đã biết.*

### 1. Ý đồ của phần này

Ba bài toán (đếm từ, nhân ma trận với véc-tơ, nhân hai ma trận) đều phải tính những tổng có số hạng nằm ở nhiều máy. Với mỗi bài, phải chọn một khóa sao cho mọi số hạng của một tổng về cùng một reducer, và phải đọc ($I$) và gửi ($H$) càng ít càng tốt (lec02-s08-01). Phần này đi theo thứ tự sau:

1. Câu hỏi chung và ba khung ví dụ có số liệu; câu chốt «phần tử góp vào $N$ ô phải nhân bản» (lec02-s08-01).
2. Bảng tám thuật toán, cách cải tiến thụt vào dưới cách gốc (lec02-s08-02).
3. Bất biến và chi phí (lec02-s08-03).
4. Câu hỏi tự kiểm tra (lec02-s08-04).
5. Bài tập $N=12$ (lec02-s08-05).
6. Bài tập về nhà và tài liệu tham khảo.

- **Vì sao phải gửi ít** (mạng là nút cổ chai): **không rút ra được từ trang chiếu** (lec02-s08-00, lec02-s08-01). Trên trang chỉ có nhãn «gom qua mạng» và chữ «ít nhất» trong câu hỏi.

### 2. Từng phương pháp

| Phương pháp | Ý tưởng (một câu) | Kể từng bước bằng lời | Vì sao giải được | Khác cách trước |
|---|---|---|---|---|
| Đếm từ (khóa $w$) | Mọi lần gặp một từ đều về một reducer. | Máy 1 đọc «mèo chó mèo», máy 2 đọc «chó chim». Mỗi lần gặp một từ thì phát một thẻ. Hai thẻ (chó, 1) qua mạng về hộp «chó: 2». Tổng cộng gửi 5 thẻ, mèo gửi 2 lần (lec02-s08-01, lớp 1). | Kể được: cặp của $w$ về một Reduce (lec02-s08-02). | — |
| Combine | Gộp các thẻ cùng khóa ngay tại máy rồi mới gửi. | Hai thẻ (mèo, 1) chập thành (mèo, 2). $H$ còn 4 (lec02-s08-01, lớp 2). | Kể được: ⊕ kết hợp, giao hoán; bất biến «⊕ trên mọi máy bằng tổng cần tính» (lec02-s08-03). | Gửi ít hơn, đầu ra như cũ. **Hai đầu tốt nhất / xấu nhất mâu thuẫn với mạch 3** (xem lec02-s08-03 bên dưới). |
| Trạng thái $(s,c)$ | Gửi cặp (tổng, số lượng), chỉ chia ở cuối. | $(15,3)\to5$. Gửi trung bình cục bộ thì ra 6, sai (lec02-s08-02). | Kể được: «chia ở cuối». | Khác Combine thường ở chỗ giá trị gửi đi là cặp chứ không phải một số. **Số 6 tính từ dữ liệu nào ($[2,4]\,|\,[9]$): không rút ra được từ trang chiếu** (lec02-s08-02). Sinh viên phải nhớ lại mạch 3. |
| $Av$ theo hàng (khóa $i$) | Reducer của hàng $i$ cộng mọi tích của hàng đó. | Lưới 16 bản ghi chia cho 4 tác vụ. Thanh bên phải cho thấy tác vụ nào cũng đọc đủ 4 số của $v$, nên $I=16+4\cdot4=32$ (lec02-s08-01, lớp 3). | Kể được: «$a_{ij}$ chỉ góp vào $y_i$». | — |
| Chia dải | Cắt cột của $A$ và cắt $v$ ở cùng một chỗ, nên mỗi tác vụ chỉ đọc đoạn $v$ của dải mình. | Vạch cắt giữa cột 2 và cột 3. Tác vụ 1, 3 chỉ đọc $v_1,v_2$; tác vụ 2, 4 chỉ đọc $v_3,v_4$. $I=16+4\cdot2=24$ (lớp 4). | Kể được, và «đoạn vừa bộ nhớ» (lec02-s08-02). | Đọc ít hơn, $v$ vừa bộ nhớ. **Vì sao chọn $\beta$ nhỏ nhất, trong khi $I$ còn giảm khi $\beta$ tăng: không rút ra được từ trang chiếu** (lec02-s08-04, câu 3). |
| $AB$ theo ô (khóa $(i,k)$) | Mỗi ô của tích một reducer, nhận trọn hàng $i$ của $A$ và cột $k$ của $B$. | Ô (1, 3) nhận hàng 1 và cột 3, nên $q=4+4$. Mỗi phần tử tới $N=4$ ô, nên $H=128$ (lớp 5; lec02-s08-02). | Kể được. Tự ghép được $128=32\cdot4$. | — |
| Nhóm hàng–cột (khóa $(\hat\imath,\hat k)$) | Một reducer tính cả một khối của $AB$. | **Không rút ra được từ trang chiếu** (lec02-s08-01, lec02-s08-02). Không lớp hình nào vẽ reducer của nhóm. Trên trang chỉ có «$g$ bản sao thay $N$», «$q=16$: $H=64$ = cận; $q=8$: $g=N$». | Chỉ biết kết luận. | Ít bản sao hơn, đổi lại reducer lớn hơn. Ý «ở $q=8$, nhóm quay về theo ô» nằm gọn trong ký hiệu «$g=N$». |
| Hai công việc (khóa $(\hat\imath,\hat\jmath,\hat k)$) | Reducer chỉ nhận một khối $A$ và một khối $B$ rồi tính tổng bộ phận; việc 2 cộng các tổng bộ phận. | Khối (1, 2) của $AB$. Với $\hat\jmath=1$: khối $A$ hàng 1–2, cột 1–2 cùng khối $B$ hàng 1–2, cột 3–4. Với $\hat\jmath=2$: hai khối nét đứt. $q=4+4$. Việc 2 cộng 2 tổng cho mỗi ô. $H=64$ (bản sao) $+\,32$ (tổng bộ phận) $=96<128$ (lớp 6). | Kể được: «không tính trọn ô: ngoài cận» (lec02-s08-02). | Cùng $q=8$ mà gửi 96 thay cho 128. Ghép được $32=16$ ô $\times\,2$. **Ghép $64=32$ phần tử $\times\,2$ bản sao thì phải tự suy, vì trang không ghi «2 bản mỗi phần tử».** |
| Cận một công việc | Không thuật toán một việc nào gửi dưới $4N^4/q$. | Reducer cỡ $q$ phủ không quá $q^2/(4N^2)$ ô, «nên» $H\ge4N^4/q$ (lec02-s08-03). | Kể được kết luận và trực giác «một reducer phủ được ít ô». **Vì sao một reducer phủ tối đa $q^2/4N^2$ ô, và bước «nên» đi từ số ô sang $H$: không rút ra được từ trang chiếu** (lec02-s08-03). | — |
| Bất biến | Với mỗi khóa, ⊕ các giá trị trên mọi máy luôn bằng tổng cần tính. | Làn số: mèo $[1,1]\to[2]\to[2]\to2$; ô (1, 1): $1,2,5,7\to$ không gộp $\to[1,2,5,7]\to19$ (lec02-s08-03). | Kể được cho đếm từ, $Av$ và theo ô. | **Bất biến của nhóm và hai việc: không rút ra được từ trang chiếu** (lec02-s08-03). |

### 3. Từng công thức chính

- **«$H$: 5 còn 4 cặp»** (lec02-s08-01): kể được. Lớp 1 cho 5 thẻ, lớp 2 cho 4 thẻ.
- **$I=16+4\cdot4=32$, dải $16+4\cdot2=24$** (lec02-s08-01): giờ kể được đủ ba thừa số. 16 là số bản ghi, 4 là bốn tác vụ (bốn thanh), 4 hay 2 là số ô $v$ mỗi tác vụ đọc.
- **$q=4+4$** (lec02-s08-01): kể được cho cả theo ô (hàng + cột) và hai việc (khối + khối).
- **$H=64+32=96<128$** (lec02-s08-01): nhãn «bản sao», «tổng bộ phận» đã nằm đúng dưới 64 và 32. $32=16\cdot2$ ghép được từ «2 tổng mỗi ô». **Vì sao 64 thì không rút ra được từ trang chiếu**: thiếu «32 phần tử × 2 bản».
- **Cột «Ví dụ» của lec02-s08-02**: kể được, trừ **«$q=8$: $g=N$»**. Muốn hiểu cụm này là «nhóm quay về theo ô, 128» thì phải nhớ mạch 7.
- **«Combine: tốt nhất $H$ = tổng số khóa mỗi tác vụ (4), xấu nhất = số cặp Map phát (5)»** (lec02-s08-03): đọc được, nhưng **mâu thuẫn với lec02-s03-05**. Ở đó, 4 là «Combine đủ», còn «tốt nhất» là $m$ (mỗi tác vụ một khóa).
- **$q^2/(4N^2)$ và $H\ge4N^4/q$** (lec02-s08-03): kể được nghĩa (số ô một reducer phủ được; lượng gửi tối thiểu). **Từng thừa số đến từ đâu, và vì sao $N=4$, $q=8$ cho đúng 128: không rút ra được từ trang chiếu.**
- **$F_A+mF_v$** (lec02-s08-04): kể được nhờ thêm «$v$ đọc $m$ lần».
- **$(s,s_2,c)$, $\phi=s_2/c-(s/c)^2$**: kể được: trung bình bình phương trừ bình phương trung bình.
- **$\beta\ge10^6/10^5$, $I=10^7+100\cdot10^5$**: kể được phép tính. **Vì sao chọn $\beta$ nhỏ nhất: không rút ra được từ trang chiếu** (lec02-s08-04).
- **lec02-s08-05**: $2gN^2$, $2N^2/g$, $2gN^2+gN^2$, $2N^2/g^2$ nay nằm đúng dòng thuật toán, kể được. $\rho\ge288/32$ với $288=2N^2$ tự tính được. 3/8 kể được. **Cột $H\cdot q$ đo gì (với một việc, $H\cdot q=4N^4$ không đổi): không rút ra được từ trang chiếu.** **Vì sao «một việc chỉ có theo ô» ở $q\le32$: không rút ra được từ trang chiếu.**

**Tóm lại:** so với vòng trước, sinh viên giờ kể được thừa số tác vụ trong $I$, cấu tạo hình học của hai việc (khối vuông, $\hat\jmath$, việc 2 cộng), nghĩa của 64 và 32, cái bẫy trung bình và kết luận 3/8. Vẫn chưa kể được: cơ chế nhóm hàng–cột, lý do của cận, lý do chọn $\beta$ nhỏ nhất, ý nghĩa cột $H\cdot q$, bất biến của nhóm và hai việc, và vì sao phải gửi ít.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|
| Phụ đề lec02-s08-00 có lý do | **Chưa làm** | Vẫn chỉ liệt kê chủ đề. |
| Khung 1: lượt (mèo, 1) ×2 rồi gộp | **Đã làm** | Hai lớp; «H = 5 cặp, mèo gửi 2 lần» rồi «5 còn 4». |
| Khung 2: hộp tác vụ, thừa số 4 | **Đã làm, tốt** | Bốn thanh $v$ theo tác vụ, ô thừa gạch chéo. Hình $y_4$ đã bỏ. |
| Khung 3: khối vuông, nhãn $\hat\jmath$, «việc 2 cộng», nhãn dưới 64 / 32 | **Đã làm, tốt** | Khối nay vuông 2×2, có nhãn $\hat\jmath$ trên cả $A$ và $B$, nhãn đặt đúng chỗ. Chưa có «× 2 bản». Ô (1, 3) của theo ô biến mất ở trạng thái cuối. |
| Câu tính chất «góp vào $N$ ô phải nhân bản» | **Đã làm** | Câu chốt ở lec02-s08-01. |
| Bảng: chuỗi cải tiến ↳ | **Đã làm** | Tám dòng, mỗi dòng một lượt bấm. Chưa có ý «điểm nghẽn» của từng cải tiến. |
| Bảng: bẫy trung bình | **Đã làm, gọn** | «tb cục bộ: 6». Chưa ghi «≠ 5». |
| Bảng: sửa bẫy so khác $q$ ở dòng nhóm | **Đã làm** | «$q=8$: $g=N$». Đúng, nhưng chỉ nói bằng ký hiệu. |
| Bảng: «= cận» ở dòng theo ô; «Vì sao» của hai việc | **Đã làm** | |
| Bảng: ngoặc kép «((i, k))» | **Chưa làm** | |
| lec02-s08-03: bất biến «bằng» | **Đã làm** | «luôn bằng tổng cần tính». |
| lec02-s08-03: bất biến $AB$ | **Làm một phần** | Chỉ có theo ô. |
| lec02-s08-03: làn số ví dụ | **Đã làm, tốt** | Hàng mèo và hàng ô (1, 1), dùng lại số 19 của mạch 1 và mạch 6. |
| lec02-s08-03: nhãn tốt nhất / xấu nhất cho Combine | **Đã làm, nhưng sai nhãn** | Xem lec02-s08-03 bên dưới. |
| lec02-s08-03: trực giác cận | **Làm một phần** | Có câu «phủ không quá $q^2/(4N^2)$ ô». Thiếu số $N=4$ và bước suy ra $H$. |
| lec02-s08-03: thời gian, bộ nhớ, lệch tải | **Chưa làm** | |
| lec02-s08-03: hiện dần bảng | **Chưa làm** | Chỉ hai dòng dưới hiện dần. |
| Đưa tự kiểm tra lên trước bài tập | **Đã làm** | Bài tập 02.14 nay là trang nội dung cuối. |
| Tự kiểm tra câu 1: lý do | **Đã làm** | |
| 02.14: kết luận so với cách một việc chạy được | **Đã làm, tốt** | «một việc chỉ có theo ô; hai việc gửi 3/8 lần». |
| 02.14: câu hỏi đủ ý ($g=N$ ở dòng theo ô) | **Chưa làm** | Vẫn «$g=3$?». |
| 02.14: lý do $g=12$ | **Chưa làm** | |
| lec02-s08-06: mục của 02.14 | **Chưa làm** | Vẫn «02.14 (trên lớp: b, c)» ở mục 7. Trang lec02-s08-05 không chia câu a, b, c, và nằm ở mạch 8. |
| Gộp lec02-s08-06 với lec02-s08-07 | **Chưa làm** | Không bắt buộc: phần giảng vẫn 72/72, chưa vượt trần. |

**Đánh giá chung:** vòng này sửa đúng chỗ yếu nhất về hình (khung 2 và khung 3 của lec02-s08-01) và về trình tự (bài tập đứng cuối). Chỗ còn yếu dồn vào hai nơi: lec02-s08-03 (cận, thời gian / bộ nhớ, nhãn Combine) và khoảng trống của thuật toán nhóm.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch tổng kết không giới thiệu thuật toán mới. Trình tự lớn nay khớp: bài toán và ví dụ (lec02-s08-01) → tính chất (câu chốt lec02-s08-01) → thuật toán và cải tiến (lec02-s08-02) → đánh giá (lec02-s08-03) → bài tập cuối mạch (lec02-s08-04, lec02-s08-05). Ứng dụng không bị lặp lại, trang chiếu không có đoạn mã: **đúng quy tắc**. Các chỗ còn lệch:

1. **Cận được dùng trước khi được nêu.** «128 = cận» (lec02-s08-01) và «= cận» (lec02-s08-02) xuất hiện trước công thức $H\ge4N^4/q$ ở lec02-s08-03. Cận là tính chất của bài toán, nên phải đứng trước, hoặc ít nhất ghi công thức ngay lần đầu dùng.
2. **Đánh giá thiếu trục** (lec02-s08-03):
   - không có thời gian ($T_P$, $S_P$; $N^3$ phép nhân; $N^2(g-1)$ phép cộng của việc 2);
   - không có bộ nhớ ($N\to N/\beta$; $q$ là bộ nhớ reducer nhưng trang không nói vậy);
   - không có lệch tải hay trường hợp xấu nhất về thời gian.
   - Tốt nhất / xấu nhất của Combine thì gọi sai tên (xem lec02-s08-03 bên dưới).
3. **Bất biến chỉ phủ tổng theo khóa và theo ô.** Nhóm và hai việc chưa có bất biến (lec02-s08-03).
4. **Cải tiến không nói vì sao cần** (lec02-s08-02). Mỗi dòng ↳ cho biết vì sao *đúng*, chưa cho biết *điểm nghẽn* nào dẫn tới nó (mèo gửi 2 lần; $v$ không vừa máy; $N$ bản sao; vướng cận).
5. **Thuật toán phụ «nhóm» thiếu ý tưởng trên hình.** Vòng rút gọn (ý tưởng, mã giả, độ phức tạp) ở đây mới có độ phức tạp.
6. **Mã giả không được gọi tên.** Bảng lec02-s08-02 không nhắc hàm con nào (MAP-TÍCH, COMBINE-TRẠNG-THÁI, MAP-KHỐI-VUÔNG…). Tổng kết vì thế không nối về mã giả đã học.
7. **Hiện dần:** lec02-s08-01, lec02-s08-02, lec02-s08-04, lec02-s08-05 có; bảng của lec02-s08-03 hiện cả một lúc.

---

## Vấn đề còn lại theo trang

**lec02-s08-00.** Phụ đề chỉ liệt kê cách làm, không nêu lý do («gửi qua mạng ít nhất»).

**lec02-s08-01.**
- **Khung 2:**
  - Vạch cắt dải và vạch chia tác vụ trông giống nhau (cùng nét đậm, liền). Sinh viên khó thấy «2 dải» khác «4 tác vụ».
  - Lưới không ghi tên $A$.
  - Ở cỡ chụp, các vạch ô nhỏ rất mờ, lưới trông như 2×2 chứ không ra 16 bản ghi.
- **Khung 3:**
  - Không lớp nào vẽ nhóm hàng–cột, nên dòng «nhóm» ở lec02-s08-02 mồ côi hình.
  - Trang không ghi 64 đến từ đâu.
  - Ở trạng thái cuối, hình theo ô (ô 1, 3) đã bị thay, chỉ còn chữ «theo ô: 128» mờ.
  - «128 = cận» dùng chữ «cận» trước khi trang nào nêu công thức.
- **Chung:** không có lý do vì sao phải gửi ít.

**lec02-s08-02.**
- «$q=8$: $g=N$» đúng, nhưng chỉ nói bằng ký hiệu; nên viết ra «tức theo ô, 128».
- «tb cục bộ: 6» thiếu «≠ 5».
- Ngoặc kép «((i, k))» vẫn rối.
- Thiếu cột hoặc chú thích «điểm nghẽn» cho các dòng ↳.
- Tiêu đề cột «Ví dụ ($N=4$)» không áp dụng cho ba dòng đầu.

**lec02-s08-03.**
- **Nhãn Combine mâu thuẫn với lec02-s03-05.** Ở mạch 3, $\sum_p|\mathcal K(Z_p)|$ (= 4) là $H$ khi Combine chạy đủ. «Tốt nhất» là $m$, khi mỗi tác vụ chỉ có một khóa; «xấu nhất» là $|Z|$. Ở đây «tốt nhất = 4» trộn hai trục: Combine chạy đủ hay không chạy, và dữ liệu thuận hay nghịch. Cụm «tổng số khóa mỗi tác vụ» cũng mơ hồ, vì là tổng qua các tác vụ của số khóa *khác nhau* ở từng tác vụ.
- Trong dòng cận, chữ «nên» là một bước nhảy. Trang thiếu phép đếm «số reducer ≥ số ô ÷ số ô mỗi reducer» và thiếu ví dụ $N=4$ khớp với 128 và 64.
- Bất biến $AB$ chỉ có theo ô.
- Không có thời gian, bộ nhớ.
- Bảng không hiện dần.
- Bất biến nêu cả $Av$ nhưng bảng không có hàng $Av$. Không nhất thiết phải thêm hàng; chỉ cần câu bất biến khớp với hai hàng đang có.

**lec02-s08-04.**
- Câu 3: «chọn $\beta=10$ nhỏ nhất» không có lý do. Từ $I=n+mN/\beta$, sinh viên sẽ nghĩ $\beta$ càng lớn càng tốt. Lý do nằm ở $H$ (một hàng nằm ở $\beta$ dải thì gửi ít nhất $\beta$ cặp, lec02-s05-04). Câu này cũng chưa tính ra $I=2\cdot10^7$.
- Công thức $\phi$ ở câu 2 bị ngắt dòng giữa dấu «−».
- Còn khoảng một phần tư trang trống.

**lec02-s08-05.**
- Câu hỏi ghi «$g=3$?» trong khi dòng đầu dùng $g=N$.
- Cột $H\cdot q$ không có chú thích.
- Lượt bấm 5 không giải thích vì sao «một việc chỉ có theo ô» ($q=288/g\le32$ và $g\mid12$ nên $g=12$). Trang cũng không nói cận 2592 cần $g=9$, không chia hết 12, nên không đạt được.
- Dòng ✗ chưa tô màu.

**lec02-s08-06.** «02.14 (trên lớp: b, c)» ở mục 7 không khớp với trang lec02-s08-05: trang đó không chia câu a, b, c và nằm ở mạch 8.

**lec02-s08-07.** Ổn. Có thể gộp với lec02-s08-06 nếu cần chỗ.

---

## Đề xuất (giữ trần 72 trang)

Không thêm trang. Mọi bổ sung dưới đây nằm trong lớp hình hoặc chỗ trống của các trang có sẵn. Phần giảng giữ $11+12+10+8+5+7+11+8=72/72$. Nếu lec02-s08-03 quá chật, có thể gộp lec02-s08-06 với lec02-s08-07 để lấy một trang «Đánh giá: thời gian, bộ nhớ»; tổng vẫn 72.

### lec02-s08-00
Đặt lên đầu phụ đề câu: «Mỗi đầu ra là một tổng có số hạng ở nhiều máy: chọn khóa gom đủ, đọc và gửi qua mạng ít nhất.» Giữ danh sách chủ đề ở dòng dưới.

### lec02-s08-01
- **Khung 3, thêm một lớp «nhóm»** giữa lớp 5 (theo ô) và lớp 6 (hai việc). Lớp này không tốn chỗ vì dùng đúng các khối đã vẽ:
  - Một khung liền bao *cả hai* khối $A$ ($\hat\jmath=1$ và $\hat\jmath=2$), tức trọn hàng 1–2 của $A$. Một khung liền bao cả hai khối $B$, tức trọn cột 3–4 của $B$. Khối (1, 2) của $AB$ viền đậm.
  - Nhãn: «nhóm: một reducer nhận cả hai, $q=8+8=16>8$ ✗».
  - Sang lớp 6, khung tách đôi theo $\hat\jmath$, nhãn «hai việc: cắt theo $j$, $q=4+4$».
  - Như vậy sinh viên thấy bằng mắt ba điều: nhóm làm gì, vì sao ở $q=8$ nhóm không vừa, và hai việc chính là nhóm cắt đôi theo $j$.
- **Dòng $H$:** viết «$H=\underbrace{32\cdot2}_{\text{bản sao}}+\underbrace{16\cdot2}_{\text{tổng bộ phận}}=96<\underbrace{32\cdot4}_{\text{theo ô}}=128$». Ba con số khi đó kể trọn câu chuyện: 32 phần tử, 16 ô, $g=2$ so với $N=4$ bản sao.
- **Lớp 6:** giữ ô (1, 3) cùng hàng 1 và cột 3 ở dạng viền mờ, để trạng thái cuối còn cả hai cách cạnh nhau.
- **Lớp 5:** đổi nhãn thành «$128=4N^4/q$ = cận».
- **Khung 2:**
  - Vạch cắt dải nét đứt màu cam; vạch chia tác vụ xám mảnh.
  - Tô hai dải hai màu nhạt, như ở lec02-s05-01.
  - Ghi chữ $A$ trên lưới; làm rõ 16 ô.

### lec02-s08-02
- Dòng trạng thái: «tb cục bộ: $(3+9)/2=6\ne5$».
- Dòng nhóm: «$q=16$: $H=64$ = cận; $q=8$: buộc $g=N$, tức theo ô, 128».
- Dưới tên mỗi dòng ↳, thêm một dòng chữ xám nhỏ nêu điểm nghẽn:
  - Combine: «mèo gửi 2 lần»;
  - trạng thái: «trung bình không kết hợp»;
  - dải: «$v$ không vừa máy»;
  - nhóm: «$N$ bản sao»;
  - hai việc: «vướng cận».
- Trong cột đầu, ghi tên hàm con bằng chữ nhỏ: REDUCE-CỘNG, COMBINE-TRẠNG-THÁI, MAP-TÍCH, NHÂN-THEO-DẢI, MAP-NHÂN-BẢN, MAP-THEO-NHÓM, MAP-KHỐI-VUÔNG / REDUCE-TỔNG-BỘ-PHẬN.
- Đổi tiêu đề cột đầu thành «Thuật toán · khóa» để bỏ ngoặc kép.

### lec02-s08-03
- **Sửa dòng Combine** cho khớp lec02-s03-05: «Combine chạy đủ: $H$ = cộng số khóa *khác nhau* của từng tác vụ ($2+2=4$); không chạy: số cặp Map phát (5). Tốt nhất $m$ (mỗi tác vụ một khóa); xấu nhất $\lvert Z\rvert$ (không khóa nào lặp trong tác vụ).»
- **Cận, thêm một dòng:**
  - «Cần ít nhất $N^2\big/\tfrac{q^2}{4N^2}$ reducer, mỗi reducer nhận tới $q$ giá trị, nên $H\ge4N^4/q$.»
  - Số liệu: «$N=4$: $q=8$ → 1 ô mỗi reducer, 16 × 8 = 128; $q=16$ → 4 ô, 4 × 16 = 64.» Hai số này khớp với lec02-s08-01 và lec02-s08-02.
- **Bất biến $AB$**, mở rộng: «nhóm: khối $(\hat\imath,\hat k)$ nhận đủ hàng, cột của mọi ô trong khối; hai việc: $x_{i\hat\jmath k}$ đủ các $j$ của nhóm $\hat\jmath$, việc 2 cộng $g$ tổng.»
- Bảng hiện dần: lượt 1 tiêu đề cột, lượt 2 hàng mèo, lượt 3 hàng ô (1, 1).
- Thời gian và bộ nhớ: đưa sang lec02-s08-04 dưới dạng câu hỏi để tiết kiệm chỗ.

### lec02-s08-04 (dùng phần trống)
- Câu 3: thêm «$\beta$ nhỏ nhất vì mỗi hàng nằm ở $\beta$ dải gửi $\ge\beta$ cặp ($H$ tăng); $I=2\cdot10^7$».
- **Câu 4 mới (thời gian):** «$n=16$ số, $P=4$ máy, cộng tại máy: $T_P$, $S_P$?» Đáp án hiện khi bấm: «$(16/4-1+4-1)\tau=6\tau$, $S_4=15/6=2{,}5$; không Combine, khóa phổ biến nhất cần $\ge(c(w^\ast)-1)\tau$.»
- **Câu 5 mới (bộ nhớ):** «Bộ nhớ mỗi tác vụ Map của theo hàng, theo dải? Bộ nhớ reducer của ba thuật toán $AB$?» Đáp án: $N$, $N/\beta$; $q=2N$, $2N^2/g$, $2N^2/g^2$.
- Giữ công thức $\phi$ trên một dòng.

### lec02-s08-05
- Câu hỏi: «$N=12$, reducer giữ tối đa 32 giá trị. Tính $H$, $q$ của theo ô ($g=N$), nhóm ($g=3$), hai việc ($g=3$); so với cận một việc.»
- Tiêu đề cột: «$H\cdot q$ (một việc: $=4N^4$)».
- Tô đỏ nhạt dòng nhóm (✗).
- Lượt bấm 5: «Một việc: $q=288/g\le32$ và $g\mid12$ nên $g=12$, tức theo ô, 3456. Cận 2592 cần $g=9$, không đạt. Hai việc 1296, bằng 3/8 lần.»

### lec02-s08-06
Sửa mục 7 thành «02.14 (trên lớp)», hoặc chuyển 02.14 sang mục 8, cho khớp với trang lec02-s08-05. Nếu ghi chú bài giảng có câu a, b, c thì ghi rõ trên trang lec02-s08-05 đang giải câu nào.

---

## Chấm điểm

Vòng trước: 7,5 · 6,5 · 7,5 · 7 · 7,5 · 6,5 · 7,5.

Vòng này tiến bộ rõ ở hình (khung 2, khung 3), ở trình tự (bài tập đứng cuối, câu tính chất) và ở bảng (chuỗi ↳, bẫy trung bình, sửa bẫy $q$). Tuy vậy, mục Kể lại như sinh viên vẫn thiếu cơ chế nhóm hàng–cột, lý do của cận, lý do chọn $\beta$ nhỏ nhất, nghĩa cột $H\cdot q$, bất biến của nhóm và hai việc, và vì sao phải gửi ít. Vì vậy «Ý đồ của mạch» và «Hiểu trực quan thuật toán» chưa thể đạt 9. Ý 3 chưa đầy đủ (64, $H\cdot q$, $q^2/4N^2$), nên «Liên kết ví dụ–toán» cũng chưa thể đạt 9. Nhãn Combine mâu thuẫn với mạch 3 và trục thời gian / bộ nhớ vẫn thiếu, nên «Cân bằng trực giác–chứng minh» còn thấp.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |

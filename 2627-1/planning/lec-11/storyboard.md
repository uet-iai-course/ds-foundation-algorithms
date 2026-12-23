# Storyboard Bài 11 — Nén bằng từ điển và nén mất dữ liệu (dựng lại theo NT-DSFA-14, NT-DSFA-16)

**Trạng thái:** chốt sau 3 vòng rà (2026-12-23); phản hồi vòng 3 ở mục 20, đề xuất cho tác giả ở mục 21.

Tệp này thay toàn bộ storyboard ngày 2026-11-19 (sáu mạch LZ77, LZ78, LZW, JPEG; bản cũ còn trong lịch sử git). Deck dựng lại toàn bộ; `data-slide-id` mới, không giữ mã trang cũ (NT-DSFA-16 (g)); tên tệp deck giữ.

- **Deck:** `2627-1/lecture-11-nen-bang-tu-dien-va-nen-mat-du-lieu.html` (bản cũ bị thay khi dựng).
- **Nguồn nội dung (P1):** ghi chú `materials/lec-11/lecture-note.md` bản công bố 022f7c2 (sáu mục, Định nghĩa 11.1 … Mệnh đề 11.35, Ví dụ 11.1–11.12, Bài tập 11.1–11.6, Tình huống 11.1–11.2); `materials/lec-11/exercises.md` bản 701f9c4 (Bài tập 11.7–11.17; recitation 11.7, 11.8, 11.10, 11.11, 11.12); gói mã `materials/lec-11/code/` bản d3e7583 (`check_practice.py` đạt). Sách: Nelson và Gailly (1996), *The Data Compression Book*, ấn bản 2 (NG), Chương 7–9, 11; Blelloch, CMU 15-499, phần nén bằng từ điển (CMU-LZ) và nén mất dữ liệu (CMU-L). Khi ghi chú khác `outline.md`, dùng ghi chú (mục 12).
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md` mục 3: NT-DSFA-14 (trình tự mười bước, bố cục mạch, listing, chạy tay bằng `fragment`, "Mật độ trang listing"), NT-DSFA-16 (a)–(g) (72 + 14 trang; trang "Tính đúng:", "Ý tưởng chứng minh:" trần 50; `fragment` ở mạch mở đầu và Tổng kết), NT-DSFA-7, -8, -10, -12; VP-DSFA-1, -4, -8, -9, -10; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25.
- **Kế hoạch gốc:** `planning/lec-11/outline.md` §0–§2, §4.1, §4.2, §5, §6.1, §9; bài tập theo `exercises.md` đã commit (dàn ý §11 còn số hiệu cũ). Chỗ lệch ghi ở mục 12.
- **Vai lập tệp:** tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` chế độ Edit cho mọi dòng mặt trang và ghi chú diễn giả. Mọi số đã tính lại bằng gói mã (mục 9); số đếm đo bằng bộ mô phỏng `deck_lint` (mục 10).

## 0. Tóm tắt quyết định

1. **Sáu mạch theo bố cục NT-DSFA-14, hai bài toán:** 1 Mở đầu (khung NT11 cộng bài toán, ví dụ, ứng dụng của nén chuỗi có cụm lặp và nén ảnh có ngưỡng sai số); 2 Nén chuỗi có cụm lặp: nén cửa sổ trượt LZ77; 3 Từ điển cụm LZ78 và từ điển nạp sẵn LZW; 4 Nén ảnh có ngưỡng sai số: biến đổi cosine rời rạc và lượng tử hóa; 5 Biến đổi cosine bằng nhân ma trận và chọn hệ số chất lượng; 6 Tổng kết; 7 Bài tập trên lớp. Tên mạch 2–5 trùng nguyên văn tên mục `##` 2–5 của ghi chú (mỗi tên ≤ 16 âm tiết, TITLE16).
2. **Số trang: 72 + 14** (trần 72 + 14). Mạch 1: 11; mạch 2: 13; mạch 3: 15; mạch 4: 16; mạch 5: 9; mạch 6: 8; recitation 14. Dàn ý §4.2 dự kiến 69 + 11; lệch ở mạch 3, 4 (trang bài tập cuối mạch; tách listing mã hóa và giải mã LZW; tách listing nén và giải nén ảnh để mỗi cột ≤ 14 dòng), mạch 5, 6 (sau cổng: chạy tay DCT hai tích gộp vào trang listing `s05-02`, mạch 6 thêm trang "Bài tập về nhà" `s06-06`) và recitation (lời giải 11.8, 11.10, 11.11 tách hai trang); lý do ở mục 12.
3. **Bài toán, thuật toán chính, cải tiến:**
   - nén chuỗi có cụm lặp: thuật toán chính LZ77 (MÃ-HÓA-LZ77, TÌM-KHỚP-DÀI-NHẤT; GIẢI-MÃ-LZ77, CHÉP-TUẦN-TỰ), vòng đầy đủ; hai cải tiến LZ78 (MÃ-HÓA-LZ78, GIẢI-MÃ-LZ78, TRA-CON, THÊM-NÚT, ĐỌC-CỤM) và LZW (MÃ-HÓA-LZW, TRA-CỤM, THÊM-MỤC, GIẢI-MÃ-LZW), mỗi cái vòng rút gọn có ý tưởng, listing, chạy tay, tính đúng, chi phí;
   - nén ảnh có ngưỡng sai số: thuật toán chính nén theo khối (NÉN-ẢNH, GHI-HỆ-SỐ; GIẢI-NÉN-ẢNH, ĐỌC-HỆ-SỐ; hàm con DỊCH-MỨC, DCT-KHỐI, LƯỢNG-TỬ, GIẢI-LƯỢNG-TỬ, IDCT-KHỐI, CỘNG-128-LÀM-TRÒN-CẮT), vòng đầy đủ; hai cải tiến DCT bằng nhân ma trận (DCT-MA-TRẬN, IDCT-MA-TRẬN, NHÂN-MA-TRẬN) và chọn hệ số chất lượng (CHỌN-HỆ-SỐ, ĐO-SAI-SỐ), vòng rút gọn.
4. **Listing (NT-DSFA-14 bước 6):** mười một thủ tục có listing riêng hoặc dòng gọi lại; tên viết hoa trùng khối `algorithm` của ghi chú và trùng hàm Python của gói (bảng mục 4). Listing trong `<pre class="ex-code"><code class="language-plaintext" data-trim>`, không thu cỡ chữ; mỗi thủ tục ≤ 20 dòng, mỗi cột ≤ 14 dòng. Chú thích `▷ …` cuối dòng mang đúng nhãn bước in nghiêng của ghi chú (GC29): *tìm khớp*, *phát bộ ba*, *tiến con trỏ*, *chép*, *ghi ký tự kế*, *tra con*, *phát cặp*, *thêm nút*, *đọc cụm*, *tra cụm*, *phát mã*, *thêm mục*, *mã đã có*, *mã chưa có*, *xuất*, *dịch mức*, *biến đổi*, *lượng tử*, *ghi hệ số*, *đọc hệ số*, *giải lượng tử*, *biến đổi ngược*, *cộng 128*, *tích thứ nhất*, *tích thứ hai*, *nén thử*, *đo sai số*.
5. **Ví dụ chạy tay (▶), 8 trang**, mỗi trang ngay sau listing của nó (`s05-02`: trên cùng trang listing, bằng `fragment`): `s02-05` (mã hóa LZ77, ba bộ ba đầu), `s02-07` (giải mã ba bộ ba đầu), `s03-04` (LZ78 trên sáu ký tự đầu), `s03-09` (mã hóa LZW trên `abababa`), `s03-11` (giải mã 97, 98, 256, 258), `s04-09` (khối CHEETAH.GS, $q=2$), `s05-02` (hệ số DC bằng hai tích, cùng trang listing), `s05-06` (chọn $q$ cho hai ảnh); dữ liệu chỉ lấy từ ghi chú. Hai listing không có trang chạy tay riêng: giải mã LZ78 (`s03-03`; bước 5 của `s03-04` chạy ĐỌC-CỤM(2) trên cây chung) và giải nén ảnh (`s04-10`; một dòng chạy ĐỌC-HỆ-SỐ trên đuôi khối mẫu), lý do ở mục 12. Các trang này mang `data-handrun="true"`, cùng ba trang lời giải recitation là vết chạy tay (`s07-02`, `s07-04`, `s07-07`; phân loại vòng 1); ngoài chúng, `fragment` chỉ có ở `s01-09` (lời giải câu hỏi mạch 1 trong bốn bước), `s06-01`, `s06-04` (ba lớp của cây chọn phương pháp) và `s06-05` (NT-DSFA-16 (c)).
6. **Một ví dụ tính tay mỗi mạch (NT23):** mạch 1 tốc độ bit và sai số RMS trên CHEETAH.GS (`s01-09`, sau hai bài toán); mạch 2 mã hóa ba bộ ba đầu của `aacaacabcabaaac` (`s02-05`); mạch 3 giải mã LZW có mã chưa có (`s03-11`); mạch 4 nén khối CHEETAH.GS với $q=2$ (`s04-09`; giải nén một dòng ở `s04-10`); mạch 5 chọn $q$ cho hai ảnh với $\varepsilon=10$ (`s05-06`); mạch 6 không có ví dụ tính tay mới (không khái niệm mới): `s06-01` chỉ mang dòng kết quả của Ví dụ 11.12 trên hình. Ngoại lệ ở mạch 4: `s04-03` là ví dụ có số của tính chất thứ hai (bước 2 của NT-DSFA-14 cho Mệnh đề 11.24), cùng khối dữ liệu với `s04-09`. Các trang ▶ khác là vết chạy theo NT-DSFA-14 bước 6, ghi kết quả từng bước của listing; các ví dụ khác chỉ một dòng kết quả hay ở ghi chú diễn giả.
7. **Cài đặt (bước 7):** hai trang "điểm cần lưu ý" (`s02-08` LZ77, `s04-11` nén theo khối), lấy từ §2.3, §4.3 và mã gói; không mã Python trên mặt trang. Bốn cải tiến không có trang cài đặt; điểm cài đặt của chúng (bảng băm khóa (mã cha, ký tự); $T$ tính sẵn) ở ghi chú diễn giả của trang listing.
8. **Ứng dụng (bước 3):** một bảng `s01-10` cho cả hai bài toán, mỗi hàng một hệ thống thật với vai trò của thuật toán; nguồn ở ghi chú diễn giả (RFC 1950–1952, PNG 1.2 Chương 5, ISO 32000-1 §7.4.4, §7.4.8, Library of Congress fdd000133, `jpeg.org`, `libjpeg.txt`, NG Chương 7, 9) và ở trang "Tài liệu tham khảo". Không số hiệu năng.
9. **Câu hỏi của mạch (NT33):** mạch 1 `s01-09` ($\varepsilon=10$: $q$ lớn nhất trong bảng và tốc độ bit; lời giải hiện ở fragment); mạch 2 `s02-05` ▶ (số phép so của lượt 3 tại $p=3$); mạch 3 `s03-11` ▶ (mã 258 khi $\texttt{next\_code}=258$); mạch 4 `s04-06` (lượng tử $F_{01}=-18$; lời giải ở bước *lượng tử* của `s04-09` ▶); mạch 5 `s05-06` ▶ (CLOWN.GS dừng ở $q$ nào, sau mấy lần thử); mạch 6 `s06-05` (hai câu, lời giải hiện dần); recitation mỗi bài một "Câu hỏi (Bài tập 11.k):".
10. **Bài tập cuối mạch (bước 10):** 11.2 (`s02-12`), 11.3 (`s03-14`), 11.4 (`s04-15`), 11.5 (`s05-08`) chỉ đề, lời giải ở ghi chú diễn giả; 11.1 thành câu hỏi của mạch 1 (một phần câu (a), $q=2$ thay cho $q=3,4,5$ của bài) và đầy đủ ở bảng bài tập; 11.6 ở ghi chú diễn giả của `s06-04`, bảng của trang mang lời giải. 11.9 (LZSS) là bài tập tổng hợp của mạch 6 (`s06-06`, NT-DSFA-10), lời giải ở ghi chú diễn giả; bảng "Bài tập về nhà" cùng trang xếp 11.1–11.17, bài recitation ghi "(trên lớp)".
11. **VP-DSFA-10:** tên tiếng Việt đứng trước, kể cả trong tiêu đề; tiếng Anh trong ngoặc ở lần đầu trên mặt trang (mục 3). Giữ nguyên: LZ77, LZ78, LZW, LZSS (tên riêng ghép họ tác giả và năm); DCT, IDCT, DC, AC, RMS (viết tắt chuẩn; "bpp" thay bằng "bit mỗi điểm"); JPEG, DEFLATE, gzip, zlib, PNG, GIF, PDF, `compress`, libjpeg-turbo; `EOS`, $\texttt{next\_code}$; "zigzag" (`outline.md` §5).
12. **Mật độ (đo bằng bộ mô phỏng, mục 10):** 79 trang được đếm (66 phần giảng, 13 recitation; trừ bìa và trang tiêu đề mạch); mọi trang ≤ trần công cụ; trung vị phần giảng 30, cả deck 30 (đo lại sau vòng 3, mục 20).
13. **Hình:** 30 tệp hình mới hay sửa (vòng 2: thêm `lzw-cum-mau-slide.svg`; `chon-phuong-phap`, `lz77-vet` thành lớp chạy tay), hậu tố `-slide.svg` trong `img/lec-11/` (mục 5); các tệp `*-trang-chieu.svg` của deck cũ không dùng, bị xóa trong commit deck nếu không còn tham chiếu (đề xuất cho điều phối viên, mục 14). Mạch nào cũng có hình (NT29).
14. **Màu (NT32):** `\tA` (term-a) khoảng lùi $d$ và trường khoảng lùi; `\tB` (term-b) độ dài khớp $\ell$ và trường độ dài; `\tC` (term-c) ký tự thô (ký tự kế $c$ của LZ77, ký tự $c$ của cặp LZ78); `\tD` (term-d) bước lượng tử $Q_{uv}$. Mỗi đại lượng giữ một màu trong cả deck, ở mọi trang nó xuất hiện trên mặt trang (NT32); màu luôn đi kèm ký hiệu hay nhãn chữ, không bao giờ là phương tiện duy nhất.
15. **Rà soát:** storyboard qua cổng NT của Claude, rồi `codex_review.py` toàn bài và từng mạch (`### Mạch k — …`), bảy tiêu chí, điều kiện dừng và các tiêu chí miễn (mạch 1: Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán; mạch 6: Hiểu trực quan thuật toán). `--ask` nên thêm yêu cầu kiểm trình tự NT-DSFA-14.

## 1. Bảng mạch

| Mạch | Tên trên trang tiêu đề | Loại | Chức năng | Đầu vào | Đầu ra | Đóng góp vào câu hỏi trung tâm | Mục ghi chú, `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi của mạch / trang trả lời |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; hai đặc tả, tốc độ bit, sai số RMS; hai bài toán, ví dụ, ứng dụng; bản đồ thuật toán | Bài 10 (mã Huffman, Mệnh đề 10.2), Bài 08 (số bit một bộ đếm) | trên `aac`, tham chiếu 6 bit đắt hơn 4 bit Huffman, cụm dài thì rẻ hơn; CHEETAH.GS $q=1,2,25$: $3{,}48$; $2{,}30$; $0{,}64$ bit mỗi điểm, RMS $4{,}3$; $6{,}9$; $17{,}4$ | đặt câu hỏi: nén mỗi loại dữ liệu bằng cách nào để còn ít bit nhất | Mở đầu, Mục tiêu, Tiên quyết, §1.1–§1.3; `topic-01` … `-04` | — (bìa `s01-01`) | 11 | 16 | $\varepsilon=10$: $q$ lớn nhất trong bảng, tốc độ bit? (`s01-09`) / fragment `s01-09` |
| 2 | Nén chuỗi có cụm lặp: nén cửa sổ trượt LZ77 | thuật toán | ba tính chất, Bổ đề 11.4; cửa sổ, bộ ba; listing mã hóa, chạy tay; listing giải mã, chạy tay; cài đặt; tính đúng; chi phí; Bài tập 11.2 | `aac` lặp vẫn tốn 4 bit (mạch 1) | ba bộ ba đầu, 42 bit so với 64 (cả chuỗi 70 so với 120 ở lời giải 11.8); $\le W(L+1)$ phép so mỗi lượt, $\le nW$ cả chuỗi; $\lceil\log_2W\rceil+\lceil\log_2(L+1)\rceil+8$ bit mỗi bộ ba | trả lời nửa "văn bản" khi cụm lặp nằm gần | §2.1–§2.4; `topic-05` … `-08` | `s02-00` | 13 | 24 | tại $p=3$, thử $d=1,2,3$ tốn mấy phép so (`s02-05` ▶) / lượt 3 của `s02-05` |
| 3 | Từ điển cụm LZ78 và từ điển nạp sẵn LZW | thuật toán (cải tiến) | giới hạn LZ77 có số; LZ78: ý tưởng, listing, chạy tay, tính đúng, chi phí; LZW: ý tưởng, listing mã hóa, chạy tay, listing giải mã, chạy tay có mã chưa có, ý tưởng chứng minh, chi phí; Bài tập 11.3 | `aabaacabcabcb`: $W=2$ 120 bit, $W=6$ 70 bit | LZ78 72 bit; LZW 90 bit, 7 trong 10 mã một ký tự; hòa vốn $2{,}625$ (cặp 21 bit) và $1{,}5$ (mã 12 bit) | nhớ cụm ở mọi khoảng cách | §3.1–§3.3; `topic-09` … `-11` | `s03-00` | 15 | 26 | mã 258 đến khi $\texttt{next\_code}=258$: mục 258 là gì (`s03-11` ▶) / bước cuối của `s03-11` |
| 4 | Nén ảnh có ngưỡng sai số: biến đổi cosine rời rạc và lượng tử hóa | thuật toán | ba tính chất (Mệnh đề 11.22, 11.24, năng lượng); đường ống; lượng tử hóa; mã hệ số; listing nén; chạy tay khối; listing giải nén; cài đặt; tính đúng của mã hệ số; ý tưởng chứng minh Định lý 11.29; chi phí; Bài tập 11.4 | cụm điểm ảnh hiếm khi lặp đúng từng byte (ghi chú diễn giả `s04-00`, Mệnh đề 11.22 ở `s04-01`) | 205 bit so với 512, sai số $4{,}18$, $4{,}21$; $\beta(2)\approx9{,}10$; $8\,192$ phép nhân mỗi khối | trả lời nửa "ảnh" với cận sai số | §4.1–§4.4; `topic-12` … `-15` | `s04-00` | 16 | 27 | $q=2$, $F_{01}=-18$: $\hat F_{01}$? (`s04-06`) / bước *lượng tử* của `s04-09` ▶ |
| 5 | Biến đổi cosine bằng nhân ma trận và chọn hệ số chất lượng | thuật toán (cải tiến) | hai vòng rút gọn: nhân ma trận (ý tưởng, listing cùng chạy tay, tính đúng và chi phí); chọn $q$ (giới hạn một $q$ chung, listing, chạy tay, tính đúng, chi phí); Bài tập 11.5 | $8\,192\,000$ phép nhân cho CHEETAH.GS; một $q$ chung | $1\,024$ phép nhân mỗi khối; $q=4$, $q=5$: $20\,367$ byte so với $21\,405$ | rút ngắn "ảnh" cho cả danh mục | §5.1–§5.2; `topic-16`, `-17` | `s05-00` | 9 | 15 | $\varepsilon=10$: CLOWN.GS dừng ở $q$ nào, sau mấy lần thử (`s05-06` ▶) / bước $q=5$ của `s05-06` |
| 6 | Tổng kết | tổng kết | vấn đề trung tâm (hình ba lớp); bảng thuật toán (ý tưởng, bảo đảm, vì sao đúng); bảng số bit, cận, chi phí; cây chọn phương pháp; câu hỏi tự kiểm tra; bài tập tổng hợp 11.9 và bảng bài tập về nhà; tài liệu | đầu ra mạch 2–5 | chọn bộ nén theo đặc tả, dạng dư thừa, bộ nhớ | trả lời | §6, Tình huống, Tóm tắt; `topic-18`, `-20`, `-21`, `-23` | `s06-00` | 8 | 12 | hai câu (`s06-05`) / fragment cùng trang |
| 7 | Bài tập trên lớp | thực hành | Bài tập 11.7, 11.8, 11.10, 11.11, 11.12 | mạch 2–5 | lời giải khớp `exercises.md` | luyện | `exercises.md`; `topic-22` | `s07-00` | 14 | 60 | mỗi bài một "Câu hỏi (Bài tập 11.k):" / trang lời giải kế tiếp |

Phần giảng $11+13+15+16+9+8=72$ trang; $16+24+26+27+15+12=120$ phút. Recitation 14 trang, 60 phút (11.7: 8; 11.8: 14; 11.10: 12; 11.11: 14; 11.12: 10; trang tiêu đề: 2).

Liên kết giữa các mạch (NT13), mỗi liên kết nêu kết quả kế thừa và giới hạn mở mạch sau:

- **1 → 2.** Mã Huffman trả cho mỗi lần lặp của một cụm số bit tỷ lệ với độ dài cụm (Ví dụ 11.1); một lệnh "lùi $d$, chép $\ell$" với $W=6$, $L=4$ tốn 6 bit bất kể $\ell$ (tính chất 2 của §2.1): đắt hơn 4 bit trên `aac`, rẻ hơn khi cụm dài.
- **2 → 3.** LZ77 chỉ dùng lại cụm trong $W$ ký tự cuối; trên `aabaacabcabcb`, $W=2$ cho 10 bộ ba, 120 bit, dài hơn 104 bit thô; tăng cửa sổ $4\,096\to65\,536$ thêm 4 bit mỗi bộ ba và nhân cận $nW$ lên 16 lần (câu cuối §2, câu mở §3).
- **3 → 4.** Ba bộ nén từ điển chỉ dùng lại cụm khớp đúng từng byte; trên ảnh chụp, trong khoảng 20 điểm liền nhau thường có một hai điểm lệch một mức xám (câu cuối §3, NG Chương 11).
- **4 → 5.** Nén theo khối đạt ngưỡng với bộ nhớ một dải, nhưng DCT theo định nghĩa tốn $8\,192$ phép nhân mỗi khối, $8\,192\,000$ cho CHEETAH.GS; một $q$ chung phải đạt ngưỡng trên ảnh khó nhất (câu cuối §4).
- **5 → 6.** DCT dạng ma trận còn $1\,024$ phép nhân mỗi khối; CHỌN-HỆ-SỐ chọn $q=4$ cho CHEETAH.GS, $q=5$ cho CLOWN.GS, $20\,367$ byte thay cho $21\,405$ (Ví dụ 11.11). Mạch 6 đặt sáu thuật toán cạnh nhau theo đặc tả, dư thừa, bộ nhớ.
- **6 → 7.** Recitation chép chồng lấn $(2,9,\mathrm e)$, hoàn tất vết LZ77, LZ78, kiểm mã chưa có của LZW trên chuỗi mạch 2, và so biến đổi toàn ảnh với biến đổi theo khối.

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="11">`, lớp gốc `course-deck lecture-11`; không `<style>`. `data-slide-id` dạng `lec11-sKK-mm`; trang tiêu đề mạch `lec11-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`; mặt trang chỉ gồm `h2` và `p.strand-keys`, không `p.strand-lead` (NT-DSFA-17, người dùng 2026-12-23), ý cốt lõi của mạch ở ghi chú diễn giả. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 11".
- **Fragment trên trang ▶ (`data-handrun="true"`):**
  - mỗi fragment là một bước, gọi theo tên thủ tục hay nhãn bước in nghiêng của listing;
  - phần đổi ở bước đó được tô bằng viền đậm hay nền nhạt kèm nhãn chữ, không chỉ màu, không dùng bốn màu `term-a` … `term-d` cho phần tô;
  - fragment chỉ thêm, không ẩn hay thay phần đã hiện (không `fade-out`, không `current-visible`); khi hiện hết, trang chứa đủ mọi bước (NT23), nên ảnh chụp `Reveal.slide(h, v, 99)` là bản đầy đủ;
  - hàng bảng dùng `<tr class="fragment">`; hình dùng `figure.handrun-stack` (lớp có sẵn từ Bài 12) với `<img>` lớp 0 (`role="img"`, `alt` mô tả trạng thái cuối) và các lớp `-run-k.svg` trong suốt có lớp `fragment`, `alt=""`, `aria-hidden="true"`, cùng `viewBox`;
  - câu hỏi của mạch 2, 3, 5 đứng sẵn trên mặt trang ▶, lời giải hiện ở fragment kế (NT33); câu hỏi mạch 4 ở `s04-06`, lời giải ở bước *lượng tử* của `s04-09` ▶;
  - ba trang lời giải recitation là vết chạy tay (`s07-02`, `s07-04`, `s07-07`) theo cùng quy tắc (phân loại vòng 1).
- **Fragment ngoài trang ▶:** `s01-09` (bốn bước: lời giải và $R$, hàng hiệu, tổng 136, căn và "Trực quan."), `s06-01` (hai hàng số theo từng kho), `s06-04` (ba lớp cây, mỗi lớp một kho cùng hàng bảng), `s06-05` (lời giải từng câu). Cùng quy tắc chỉ thêm.
- **Số đếm (NT17), theo `deck_lint.py`:** từ có chữ cái hay số đứng riêng, tách bằng khoảng trắng, ngoài KaTeX, cộng 1 cho mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết; trong ô bảng chỉ tính từ có chữ cái; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần 40 (trang chữ), 30 (trang có hình; nhắm 20), 50 (trang có tiêu đề mở bằng "Tính đúng:" hay "Ý tưởng chứng minh:", NT-DSFA-16 (c), kể cả khi có hình), 60 (tiêu đề khớp `CAP60_TITLE` của `deck_lint.py`: "Mục tiêu học tập", "Nội dung", "Bảng tổng kết", "Bảng tổng kết (tiếp)", "So sánh: …", "Tài liệu tham khảo"; trang "Bài tập …" không có "Lời giải:"). Trang chi phí giữ trần 40 (không dùng `SYLL40`). Trang ▶ đếm khi mọi fragment đã hiện.
- **Mật độ trang listing** (NT-DSFA-14): chữ trong `<pre>` không tính vào NT17; mỗi thủ tục ≤ 20 dòng; mỗi trang tối đa hai cột (`div.ex-grid2`), mỗi cột ≤ 14 dòng không trống; không thu cỡ chữ; chữ ngoài `<pre>` tính bình thường. Bảng ở mục 4.
- **Chỉ số ngoài KaTeX:** trong `<pre>` dùng chữ chỉ số Unicode khi có (`x₁`, `xₙ`, `dₜ`, `ℓₜ`, `cₜ`, `iₜ`, `kₜ`, `m_h` viết `mₕ`, `m_w` viết `m_w` vì không có chữ chỉ số w), chỉ số chạy trong ngoặc vuông (`x[p+ℓ+1]`, `y[p+j−d]`); $\hat F$, $\tilde F$, $\tilde A$ viết `F̂`, `F̃`, `Ã`; tập ứng viên $\mathcal Q$ viết `𝒬`.
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho tính đúng và lời giải; không "chúng ta", "ta thấy", "rõ ràng"; không ghi "Bước k", không thời lượng; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 11, §k (…); Nelson và Gailly 1996, …</p>`. Ghi chú diễn giả không gửi cho người rà, nên ý cần cho câu hỏi của mạch nằm trên mặt trang.
- **Văn phong mặt trang:** nhãn được phép `Đầu vào:`, `Đầu ra:`, `Giới hạn:`, `Mô hình:`, `Giả thiết:`, `Kết luận:`, `Bất biến:`, `Câu hỏi:`, `Lời giải:`, `Nhắc lại:`, `Ký hiệu:`, `Trường hợp biên:`, `Diễn giải:`, `Trực quan.`, `Định nghĩa.`, `Mệnh đề.`, `Bổ đề.`, `Định lý.`, `Ví dụ.`; không nhãn "Ý tưởng": bước ý tưởng là tiêu đề dạng câu ≤ 16 âm tiết cộng câu thường; dấu thập phân phẩy; không "→" nối hai cụm chữ (NT18); không mã nội bộ (VP8); không câu 8 từ trở lên chép nguyên văn ghi chú (NOTECOPY) hay ghi chú diễn giả (DUPNOTE). "Giới hạn:" chưa có trong danh sách nhãn của P3: thay bằng "Mô hình:" hay đưa vào "Đầu vào:" nếu cổng lint báo (mục 11).
- **Ví dụ xuyên suốt (VP-DSFA-6):** "chuỗi `aacaacabcabaaac`" (LZ77; recitation 11.8, 11.11), "chuỗi `aabaacabcabcb`" (LZ78, LZW, Tổng kết), "chuỗi `abababa`" (mã chưa có), "khối CHEETAH.GS" (Hình 11.9 của NG; mạch 4, 5), "bảng hai ảnh" (CHEETAH.GS, CLOWN.GS ở tám hệ số chất lượng, NG Hình 11.14; mạch 1, 5). Chuỗi viết trong `code`, một ký tự đứng riêng chữ đứng $\mathrm a$, dấu cách `␣`.

## 3. Thuật ngữ và ký hiệu (VP-DSFA-10, NT9, NT32)

Tiếng Anh chỉ đứng trong ngoặc, một lần, ở trang nội dung đầu tiên mà thuật ngữ xuất hiện trong thân trang; tiêu đề trang, trang "Nội dung" và trang tiêu đề mạch không mang tiếng Anh.

| Tiếng Việt | Tiếng Anh (ngoặc, lần đầu) | Trang đầu tiên | Ký hiệu, màu |
|---|---|---|---|
| bộ nén, bộ giải nén | compressor, decompressor | `s01-06` | $\varphi$, $\psi$; $y=\psi(\varphi(x))$ |
| đặc tả khôi phục đúng; khôi phục gần đúng | exact; approximate reconstruction | `s01-06` | $y=x$; $E_{\mathrm{RMS}}\le\varepsilon$ |
| nén không mất dữ liệu; nén mất dữ liệu | lossless; lossy compression | `s01-06` | |
| tốc độ bit; bit mỗi điểm | bit rate; — (deck không dùng "bpp") | `s01-06`; `s01-09` | $R$ |
| sai số căn bình phương trung bình | root mean squared error (RMS) | `s01-06` | $E_{\mathrm{RMS}}$, $\varepsilon$ |
| cụm; cụm lặp | phrase | `s02-01` (trong ô bảng) | |
| hệ số chất lượng | quality factor | `s01-08` | $q$ |
| cửa sổ trượt; lịch sử; vùng nhìn trước; con trỏ | sliding window; search buffer; look-ahead buffer; cursor | `s02-03` | $W$, $L$, $p$ |
| bộ ba; khoảng lùi; độ dài khớp; ký tự kế | token; distance; match length | `s02-03` | $(\tA{d},\tB{\ell},\tC{c})$ |
| chép tuần tự | sequential copy | `s02-02` | CHÉP-TUẦN-TỰ |
| bộ mã hóa tham lam | greedy encoder | `s02-04` | |
| bảng băm chuỗi | chained hash table | `s02-08` (tiếng Anh ở ghi chú diễn giả; mặt trang giữ trần) | |
| từ điển cụm; cặp; cây từ điển | phrase dictionary; —; dictionary tree, trie | `s03-02` | $D$, $D[i]$, $(i,\tC{c})$ |
| từ điển nạp sẵn; mã kế tiếp | preloaded dictionary; next code | `s03-07` | $\texttt{next\_code}$, $\operatorname{first}(s)$ |
| mã chưa có trong từ điển | — | `s03-11` | |
| ký hiệu kết thúc dòng | end of stream | `s03-03` | `EOS` |
| dịch mức | level shift | `s04-02` | $A=P-128$ |
| biến đổi cosine rời rạc; biến đổi ngược | discrete cosine transform (DCT); inverse DCT (IDCT) | `s04-02` | $T$, $F=TAT^{\top}$ |
| ma trận trực chuẩn | orthonormal matrix | `s04-04` | $TT^{\top}=I$ |
| năng lượng của khối | energy | `s04-03` | $\sum A_{\xi\eta}^2$ |
| lượng tử hóa; bước lượng tử; giải lượng tử | quantization; step size; dequantization | `s04-06` | $\tD{Q_{uv}}$, $\hat F$, $\tilde F$ |
| thứ tự zigzag; hệ số DC, AC; mã loạt–biên độ | zigzag order; DC, AC coefficients; run-length coding | `s04-07` | $r$, $\kappa$ |
| mã hóa theo khối | block coding | `s04-08` | |
| nhân ma trận | matrix multiplication | `s05-01` | $B=AT^{\top}$ |
| hiện tượng khối | blocking artifacts | `s05-04` (ghi chú diễn giả) | |

Ký hiệu khác: $\Sigma$ (256 giá trị byte), $x=x_1\cdots x_n$, $x[i..j]$ (`s01-02`, "Ký hiệu:"); $\tau$ số đơn vị mã (`s02-10`); $M$, $b$ số mục, số bit mỗi mã (`s03-06`, `s03-13`); $m$, $m_{\mathrm h}$, $m_{\mathrm w}$ (`s01-08`); $\beta(q)$ (`s04-13`); $\mathcal Q$ (`s05-05`). Bài 11 không dùng $M$ cho bộ nhớ khối như Bài 13: ở đây $M$ là số mục tối đa của từ điển (bảng ký hiệu của ghi chú).

## 4. Listing, công thức trung tâm, kết quả chính

**Listing** (toàn văn ở trang của nó trong mục 6; số dòng tính cả dòng tiêu đề thủ tục, không tính dòng trống).

| Trang | Cột trái (dòng) | Cột phải (dòng) | Thủ tục dài nhất | Khối ghi chú | Hàm Python |
|---|---|---|---|---|---|
| `s02-04` | MÃ-HÓA-LZ77 (6), TÌM-KHỚP-DÀI-NHẤT (8): một cột, 14 | — | 8 | TT 11.6 | `ma_hoa_lz77`, `tim_khop_dai_nhat` |
| `s02-06` | GIẢI-MÃ-LZ77 (6), CHÉP-TUẦN-TỰ (5): một cột, 11 | — | 6 | TT 11.7 | `giai_ma_lz77`, `chep_tuan_tu` |
| `s03-03` | MÃ-HÓA-LZ78 (9), TRA-CON (2), THÊM-NÚT (3): 14 | GIẢI-MÃ-LZ78 (9), ĐỌC-CỤM (5): 14 | 9 | TT 11.12 | `ma_hoa_lz78`, `tra_con`, `them_nut`, `giai_ma_lz78`, `doc_cum` |
| `s03-08` | MÃ-HÓA-LZW (11) | TRA-CỤM (3), THÊM-MỤC (4) | 11 | TT 11.16 | `ma_hoa_lzw` (TRA-CỤM là `D.get((w, c))`, THÊM-MỤC là gán trong thân hàm) |
| `s03-10` | GIẢI-MÃ-LZW (10, một cột) | — | 10 | TT 11.17 | `giai_ma_lzw` |
| `s04-08` | NÉN-ẢNH (8) | GHI-HỆ-SỐ (8) | 8 | TT 11.27 (nén) | `nen_anh`, `ghi_he_so` (DỊCH-MỨC, DCT-KHỐI, LƯỢNG-TỬ, GIẢI-LƯỢNG-TỬ, IDCT-KHỐI, CỘNG-128-LÀM-TRÒN-CẮT gọi lại từ `s04-02`, `s04-06`) |
| `s04-10` | GIẢI-NÉN-ẢNH (7), ĐỌC-HỆ-SỐ (7): một cột, 14 | — | 7 | TT 11.27 (giải nén) | `giai_nen_anh`, `doc_he_so` |
| `s05-02` | DCT-MA-TRẬN (6, hai dòng nhãn `▷` riêng), IDCT-MA-TRẬN (3) | NHÂN-MA-TRẬN (4); dưới hai cột: bảng vết hai hàng, công thức $F_{00}$ | 6 | TT 11.32, VD 11.10 | `dct_ma_tran`, `idct_ma_tran`, `nhan_ma_tran` |
| `s05-05` | CHỌN-HỆ-SỐ (5), ĐO-SAI-SỐ (2) | — | 5 | TT 11.34 | `chon_he_so`, `do_sai_so` |

**Công thức trung tâm** (NT31: nhãn ≤ 4, mỗi nhãn ≤ 6 âm tiết, dòng thay số từ ví dụ của mạch, một dòng "Trực quan."):

| Công thức | Trang | Chú giải | Dòng thay số | Trực quan |
|---|---|---|---|---|
| $R=\dfrac{\lvert\varphi(x)\rvert}{m}$, $E_{\mathrm{RMS}}=\sqrt{\tfrac1m\sum_i(x_i-y_i)^2}$ (Đ 11.1) | `s01-06`, thay số `s01-09` | (1) bit dòng nén · (2) số mẫu $m$ | $R=8\cdot18\,367/64\,000\approx2{,}30$; hàng 0 của khối mẫu: tổng bình phương 136, $\sqrt{136/8}=\sqrt{17}\approx4{,}12$ | "Trực quan. Lệch 8 mức góp 64 trong 136; hàng này trong ngưỡng." (`s01-09`) |
| $\underbrace{\tA{\lceil\log_2W\rceil}}_{(1)}+\underbrace{\tB{\lceil\log_2(L+1)\rceil}}_{(2)}+\underbrace{\tC{8}}_{(3)}$ bit mỗi bộ ba (MĐ 11.9(e)) | `s02-11` | (1) ghi $d-1$; $\ell=0$: bỏ qua · (2) độ dài $0..L$ · (3) ký tự kế | $W=6$, $L=4$: $3+3+8=14$; ba bộ ba đầu $3\cdot14=42<8\cdot8=64$, $8/3\approx2{,}7>1{,}75$ (cả chuỗi 70 so với 120: lời giải 11.8, `s07-05`) | "Trực quan. So với bit thô: lợi khi bộ ba mô tả hơn $1{,}75$ ký tự." |
| $\underbrace{\lceil\log_2M\rceil}_{(1)}+\underbrace{\tC{\lceil\log_2257\rceil}}_{(2)}$ bit mỗi cặp (MĐ 11.14(d)) | `s03-06` | (1) mã cụm, $M$ giá trị · (2) ký tự, `EOS` | $M=8\ge6+1$: $6\cdot(3+9)=72<104$; $M=4\,096$: $(12+9)/8=2{,}625$ | "Trực quan. Cặp có lợi khi mô tả hơn $2{,}625$ ký tự." |
| $\underbrace{b}_{(1)}\,\underbrace{\tau}_{(2)}<\underbrace{8n}_{(3)}\iff n/\tau>b/8$ (MĐ 11.20(d)) | `s03-13` | (1) bit mỗi mã · (2) số mã · (3) bit thô | trên hình: `aabaacabcabcb`, mười mã, $10\cdot9=90$ bit cạnh LZ78 $6\cdot12=72$, 7 mã một ký tự, $n/\tau=1{,}3$ giữa hòa vốn $1{,}125$ ($b=9$) và $1{,}5$ ($b=12$) | "Trực quan. Bỏ ký tự thô: hòa vốn $1{,}5$ thay $2{,}625$." |
| $F=TAT^{\top}$, $F_{uv}=\sum_{\xi}\sum_{\eta}T_{u\xi}A_{\xi\eta}T_{v\eta}$ (Đ 11.23) | `s04-02` | (1) điểm ảnh · (2) mẫu $(u,v)$ | $F_{00}=(\sum P-64\cdot128)/8=(9\,680-8\,192)/8=186$ (ở `s04-03`) | "Trực quan. Khối giống mẫu $(u,v)$ thì $\lvert F_{uv}\rvert$ lớn." |
| $\sum_{u,v}F_{uv}^2=\sum_{\xi,\eta}A_{\xi\eta}^2$ (MĐ 11.24(c)) | `s04-04`, thay số `s04-03` | — | $43\,372$; $F_{00}^2=34\,596$, $79{,}8\,\%$ | "Kết luận: lệch trên hệ số bằng lệch trên điểm ảnh." (`s04-04`); "Trực quan." ở `s04-03`: khối gần phẳng, năng lượng dồn vào $F_{00}$ |
| $\hat F_{uv}=\operatorname{round}\big(F_{uv}/\tD{Q_{uv}}\big)$, $\tilde F_{uv}=\tD{Q_{uv}}\hat F_{uv}$, $\tD{Q_{uv}}=1+(1+u+v)q$ (Đ 11.25) | `s04-06` | (1) hệ số · (2) bước lượng tử · (3) tần số | $q=2$: $Q_{01}=5$, $-18/5=-3{,}6\mapsto-4$, $\tilde F_{01}=-20$, lệch $2\le2{,}5$ (ở `s04-09`) | "Trực quan. Hệ số tần số cao vốn nhỏ, mắt ít thấy: bước lớn, phần lớn thành 0." |
| $E_{\mathrm{RMS}}(A,\tilde A)=\underbrace{\sqrt{\tfrac1{64}\sum(F_{uv}-\tilde F_{uv})^2}}_{(1)}\le\underbrace{\tfrac12\sqrt{\tfrac1{64}\sum \tD{Q_{uv}}^2}}_{(2)}=\beta(q)$ (ĐL 11.29) | `s04-13` | (1) sai số hệ số · (2) RMS nửa bước | $q=2$: $\beta(2)\approx9{,}10$, $4{,}18\le\beta(2)$; sau cắt $4{,}21\le9{,}60$; hàng *đẳng thức* $A-\tilde A=T^{\top}(F-\tilde F)T$ | "Trực quan. Hệ số lệch tối đa nửa bước; $\beta(q)+\tfrac12\le\varepsilon$: cả ảnh đạt." |
| $\underbrace{64}_{(1)}\cdot\underbrace{64}_{(2)}\cdot\underbrace{2}_{(3)}=8\,192$ phép nhân mỗi khối (MĐ 11.30(a)) | `s04-14` | (1) hệ số · (2) số hạng · (3) phép nhân | công thức hiển thị $128m=\tfrac m{64}\cdot8\,192=1\,000\cdot8\,192=8\,192\,000$ (CHEETAH.GS) | không có dòng "Trực quan." (trang bảng chi phí); dòng "Kết luận: mọi khối như nhau." (tốt nhất bằng xấu nhất) |
| $\underbrace{2}_{(1)}\cdot\underbrace{64}_{(2)}\cdot\underbrace{8}_{(3)}=1\,024$ (MĐ 11.33) | `s05-03` | (1) hai tích · (2) phần tử · (3) nhân mỗi phần tử | công thức hiển thị $\tfrac m{64}\cdot1\,024=16m<128m$; $\tfrac{64\,000}{64}\cdot1\,024=1\,024\,000<8\,192\,000$; "Kết luận: mọi khối như nhau; nhớ thêm $B$." | "Trực quan. Nhân $T_{u\xi}$ một lần cho cả tổng trong, rồi dùng lại tổng trong cho tám $u$." |
| $32m\le N\le\underbrace{\lvert\mathcal Q\rvert}_{(1)}\cdot\underbrace{(16m+16m)}_{(2)}=32m\lvert\mathcal Q\rvert$ (MĐ 11.35) | `s05-07` | (1) lần thử · (2) nén, giải nén | $m=64\,000$: $8\cdot(16m+16m)=16\,384\,000=1\cdot(128m+128m)<8\cdot(128m+128m)=131\,072\,000$ | "Trực quan. Giảm dần: không cần RMS đơn điệu; tăng dần, dừng ở $q$ đầu tiên vượt: cần." |

**Kết quả chính và trang:**

| Kết quả | Phát biểu | Tính đúng hay chứng minh trên deck |
|---|---|---|
| Đ 11.1 | `s01-06` | — |
| Bổ đề 11.4 (chép tuần tự) | `s02-02` | ý tưởng chứng minh ba bước theo nhãn của ghi chú (cơ sở, nguồn đã được ghi, ký tự chép đúng), cột ghi khẳng định quy nạp; GIẢI-MÃ-LZ77 chạy trên ba bộ ba ở `s02-07` |
| Đ 11.5 (bộ ba) | `s02-03` | ví dụ $(3,4,\mathrm b)$ tại $p=3$, phi ví dụ $(3,4,\mathrm a)$ tại $p=2$ |
| ĐL 11.8 | `s02-09` | hai bất biến, bảng khởi tạo, duy trì, kết thúc theo nhãn bước |
| MĐ 11.9 | `s02-10`, `s02-11` | bảng chi phí; công thức bit có nhãn |
| ĐL 11.13, MĐ 11.14 | `s03-05`, `s03-06` | bất biến đồng bộ, quy nạp theo cặp; công thức bit có nhãn |
| MĐ 11.18, ĐL 11.19 | `s03-12` | đếm mục, mục chưa có, dạng chuỗi; ĐL 11.19 một dòng |
| MĐ 11.20 | `s03-13` | công thức có nhãn |
| MĐ 11.22 | `s04-01` | ý tưởng chứng minh một dòng (Dirichlet) |
| MĐ 11.24 | `s04-04` | ý tưởng chứng minh bốn bước (tổng cosine, tích hai hàng, đảo ngược, tổng bình phương) |
| MĐ 11.28 | (b) `s04-12`, (a) `s04-13` | (b) mã hệ số đọc lại đúng, bất biến của GHI-HỆ-SỐ; (a) lệch tối đa nửa bước, hàng *bất đẳng thức* |
| ĐL 11.29 | `s04-13` (phát biểu, chứng minh, thay số) | đẳng thức nhờ MĐ 11.24, bất đẳng thức nhờ MĐ 11.28(a), làm tròn thêm $\tfrac12$ |
| MĐ 11.30 | `s04-14` | bảng chi phí |
| MĐ 11.33 | `s05-03` | tính đúng một dòng (hai tổng lồng), công thức có nhãn |
| MĐ 11.35 | `s05-07` | bảng ba bước, hàng *bất biến* "$q$ đã thử đều vượt"; "Trực quan." nói duyệt giảm dần không cần đơn điệu, duyệt tăng dần thì cần |

## 5. Kế hoạch hình (NT25, NT29, NT30)

Bộ sinh hình: `tools/courses/ds-foundation-algorithms/2627-1/img/lec-11/generate_deck_svg.py` (thêm hàm cho bản `-slide` và các lớp `-run-k`; dữ liệu lấy từ gói mã `materials/lec-11/code/`). Mọi nhãn ≤ 5 âm tiết, mỗi nhãn một `<text>` riêng (không xếp chồng nhiều dòng trong một `<text>`), chữ ≥ 16 px khi deck rộng 390 px, `role="img"`, `<title>`, `alt` nêu khẳng định và số then chốt. Bản trang chiếu bỏ tiêu đề trong hình (tiêu đề và câu khẳng định đã ở mặt trang). Hình của ghi chú (`note-*.svg`) giữ nguyên.

| Tệp | Trang | Trạng thái | Nội dung |
|---|---|---|---|
| `hai-dac-ta-slide.svg` | `s01-06` | sửa (từ `note-hai-dac-ta.svg`); vòng 1: sửa nhãn; vòng 2: sửa | hàng "văn bản x" → hộp "bộ nén φ" → "dòng bit" → hộp "giải nén ψ" → "y = x", nhãn "đúng từng byte", "φ đơn ánh", dưới "dòng bit" nhãn "không ngắn mọi x"; hàng "khối ảnh P" … "P̃ = y", nhãn "RMS ≤ ε", cạnh hộp φ nhãn "không đơn ánh"; hai khối "hai khối gần nhau" cùng chỉ vào một dòng bit, nhãn "gộp: ngắn hơn" |
| `cum-lap-huffman-slide.svg` | `s01-07` | mới; vòng 1: sửa nhãn; vòng 2: sửa; vòng 3: sửa | 15 ô `aacaacabcabaaac`; dưới mỗi ô từ mã; chú giải "mã Huffman (Bài 10)", "a = 0", "b = 10", "c = 11"; hai cụm `aac` viền đậm, ngoặc "Huffman: 4 bit" dưới mỗi cụm; trên cụm thứ hai mũi tên lùi về cụm đầu, nhãn "lùi 3, chép 3". Dưới dải 15 ô nhãn "cả chuỗi: 21 bit". Khung bên phải, hai cặp thanh ngang. Cặp trên, nhãn "`aac`", "đồ chơi": thanh "Huffman 4"; thanh "tham chiếu 6", dưới thanh hai nhãn tách "lùi tới 6: 3 bit", "chép tới 4: 3 bit" (bộ đếm của `s01-02`). Cặp dưới, nhãn "258 ký tự", "DEFLATE": thanh dài "Huffman ≥ 258", nhãn phụ "≥ 1 bit mỗi ký tự"; thanh rất ngắn "tham chiếu 23", hai nhãn phụ "lùi tới 32 768: 15", "dài tới 258: 8". Cạnh khung hai nhãn chung "cụm ngắn: Huffman rẻ", "cụm dài, xa: tham chiếu". Mọi nhãn ≤ 5 âm tiết |
| `cau-truc-bai-11-slide.svg` | `s01-11` | sửa (từ `note-cau-truc-chuong-11.svg`); vòng 1: sửa nhãn; vòng 2: sửa; vòng 3: sửa | cột "chuỗi": "LZ77: lùi, chép" → nhãn "lặp quá xa" → "LZ78: mã cụm + ký tự", dưới nút nhãn "mọi khoảng cách" → nhãn "ký tự kèm: tốn bit" → "LZW: chỉ mã", dưới nút nhãn "nạp sẵn mọi byte". Cột "ảnh": "theo khối" kèm lưới nhỏ "một lớn, nhiều nhỏ", dưới lưới nhãn "làm tròn: nhiều 0"; từ "theo khối" tỏa hai mũi tên: tới "nhân ma trận", ba nhãn "8 192 nhân", "mỗi khối", "64 điểm", và tới "chọn q từng ảnh", hai nhãn "q chung: phí bit", "dò mọi q". Mũi tên nét đứt từ cột chuỗi sang cột ảnh, nhãn "ảnh ít lặp đúng". Không nhãn "mạch k" |
| `lz77-chep-chong-slide.svg` | `s02-02` | mới (vòng 1); vòng 2: sửa | hai hàng 8 ô sau `aac`, nhãn "lùi 3, chép 4" (ô 8 để trống; định nghĩa bộ ba ở `s02-03`). Hàng trên "từng ký tự": bốn mũi tên "y4 ← y1" … "y7 ← y4", mũi tên thứ tư viền đậm, nhãn "nguồn vừa ghi"; kết quả `aacaaca`. Hàng dưới "chép khối": ngoặc đọc cùng lúc ô 1–4 khi ô 4 còn trống, ô 7 ghi "?", nhãn "nguồn chưa có" |
| `lz77-cua-so-slide.svg` | `s02-03` | sửa (từ `note-lz77-cua-so.svg`); vòng 1: sửa nhãn; vòng 3: sửa | 15 ô, "p = 3", ngoặc "lịch sử" ô 1–3 kèm "≤ 6 ô", ngoặc "nhìn trước" ô 4–7 kèm "L = 4"; mũi tên `term-a` "d = 3", ngoặc `term-b` "ℓ = 4", ô 8 `term-c` "c = b"; nhãn "ô 7 ← ô 4". Phi ví dụ: cung lùi nét đứt xám từ ô 3 về ngoài dải ("ô 0"), nhãn "p = 2, d = 3", "nguồn x₀: sai", "(3, 4, a) không hợp lệ" |
| `lz77-ma-hoa-run-0..4.svg` | `s02-05` | mới; vòng 1: sửa nhãn; vòng 2: sửa; vòng 3: sửa | dải ký tự và thang cửa sổ. Lớp 0: dải 15 ô `aacaacabcabaaac`, đánh số 1–15. Mỗi lớp $k=1..4$ thêm một hàng mảnh dưới dải, nhãn đầu hàng "p = 0", "p = 1", "p = 3", "p = 8"; trên hàng: thanh nền "lịch sử" phủ cột $\max(1,p-W+1)..p$, thanh viền "nhìn trước" phủ $L$ cột sau con trỏ, vạch dọc ở con trỏ; các hàng xếp từ trên xuống nên cửa sổ dịch sang phải qua bốn hàng, không lớp nào tô chồng lên dải. Cung lùi vẽ trên dải, chỉ ở lớp của lượt mình. Lớp 1 "(0, 0, a)". Lớp 2 cung "d = 1", dưới cung hai dấu "a = a ✓", "c ≠ a ✗", nhãn "2 phép so", rồi "(1, 1, c)". Lớp 3 ba cung lùi mờ, mỗi cung hai nhãn tách: "ℓ = 0" và "1 phép so"; "ℓ = 1" và "2 phép so"; "ℓ = 4" và "chạm g, không hỏng"; cung $d=3$ viền đậm, "(3, 4, b)", ô 4 "nguồn chồng"; cạnh cung $d=2$ nhãn "(2, 1, a) cũng hợp lệ". Lớp 4 (*tiến con trỏ*): hàng "p = 8" có thanh lịch sử cột 3–8, nhãn "6 ô = W", hai ô gạch chéo cột 1–2, nhãn "ra khỏi cửa sổ", thanh nhìn trước cột 9–12, nhãn "L = 4", "thử d = 1..6". Mọi nhãn ≤ 5 âm tiết. Bố cục: bảng bên trái, hình bên phải |
| `lz77-chep-run-0..7.svg` | `s02-07` | mới (từ `note-lz77-chep-chong-lan.svg`); vòng 2: sửa; vòng 3: sửa | lớp 0 tám ô trống; lớp 1 "ℓ = 0: chỉ ghi a", ô 1 là a; lớp 2 nhãn "kiểm 1 ≤ d ≤ p", nhãn kiểm "1 ≤ 1 ≤ 1", "y2 ← y1"; lớp 3 ô 3 là c; lớp 4 nhãn kiểm "1 ≤ 3 ≤ 3", "y4 ← y1"; lớp 5 "y5 ← y2", "y6 ← y3"; lớp 6 "y7 ← y4", ô 4 viền đậm, nhãn "vừa ghi"; lớp 7 ô 8 là b, nhãn "= x[1..8]". Mọi nhãn ≤ 5 âm tiết |
| `lz77-khoang-cach-slide.svg` | `s03-01` | mới (vòng 1); vòng 2: sửa; vòng 3: sửa | 13 ô `aabaacabcabcb` đánh số 1–13; cung lùi từ ô 7–8 về ô 2–3, nhãn "d = 5"; cung lùi từ ô 10–12 về ô 7–9, nhãn "d = 3"; dải nền "W = 2" ngay trước ô 10, nhãn "ngoài W = 2"; nhãn "thô: 104 bit", "L = 4"; dải mờ thứ hai phủ cả hai cung, nhãn "W = 6: đủ ở đây", cạnh đó nhãn "cụm cách xa hơn?"; bên phải dải một khung nhỏ nét đứt, nhãn "lặp cách nhiều chương", mũi tên tới nhãn "W phải lớn theo". Mọi nhãn ≤ 5 âm tiết |
| `lz78-y-tuong-slide.svg` | `s03-02` | mới (vòng 1); vòng 2: sửa; vòng 3: sửa | trái, bảng nhỏ "0 \| rỗng", "1 \| a"; giữa, cặp "(1, b)" với mũi tên tới mục 1, nhãn "a + b", "không cần d, ℓ", dưới đó "bit theo số mục"; phải, cây 0 —a→ 1 —b→ 2, nhãn "cây từ điển (trie)", nút 2 viền đậm, nhãn "2 = ab", "(cha 1, b)", "đường gốc tới 2". Mọi nhãn ≤ 5 âm tiết |
| `lz78-cay-run-0..5.svg` | `s03-04` | mới (từ `note-lz78-cay.svg`); vòng 1: thêm lớp 5; vòng 2: sửa; vòng 3: sửa | gốc "0", nút "1 = a", "2 = ab", "3 = aa", "4 = c"; mỗi nút mới mang nhãn chỉ số đọc: "mới ở x₁" (nút 1), "mới ở x₃" (nút 2), "mới ở x₅" (nút 3), "mới ở x₆" (nút 4); cạnh 0→1 nhãn "x₂, x₄: xuống"; ở nút 1 hai nhánh cụt nét đứt "x₃ = b ✗", "x₅ = a ✗"; chú giải "✗: không có". Không viền đậm, không dấu "i = …", nên các lớp cộng dồn vẫn đọc được từng lượt. Lớp 5: dải "giải mã" dưới cây: "(0, a): a", "(1, b): a + b", "(1, a): a + a", "(0, c): c", rồi "y = aabaac"; đường từ nút 2 lên gốc viền đậm, nhãn "ĐỌC-CỤM(2)", "khi gặp mã 2", "đọc lên: b, a", "đảo: ab". Mọi nhãn ≤ 5 âm tiết |
| `lz78-hai-cay-slide.svg` | `s03-05` | mới (vòng 1); vòng 2: sửa | hai cây lúc nhận cặp 3, $(1,\mathrm a)$, đặt cạnh nhau, nhãn "bộ mã hóa", "bộ giải mã", dấu "=" ở giữa; nút 1 ở cây giải mã viền đậm, nhãn "i₃ = 1 có sẵn"; nút 3 nét đứt ở cả hai cây, nhãn "cùng thêm 3 = aa". Mọi nhãn ≤ 5 âm tiết |
| `lzw-cham-mot-muc-slide.svg` | `s03-07` | mới (vòng 1); vòng 2: sửa; vòng 3: sửa | cùng bố cục hai hàng với hình `s03-11`: hàng "mã hóa": đọc `a`, `b`, phát 97, thêm "256 = ab" ngay; hàng "giải mã": nhận 97, xuất `a`, ô thêm mục trống, nhãn "chưa có ký tự kế"; nhận 98, xuất `b`, thêm "256 = ab"; mũi tên chéo "chậm một mục" (cùng nhãn ở `s03-11`); nhãn "first: chữ đầu" cạnh ô thêm mục |
| `lzw-ma-hoa-run-0..4.svg` | `s03-09` | mới (vòng 1); vòng 2: sửa | dải 7 ô `abababa`; mỗi lớp thêm một ngoặc trên cụm vừa phát: [a] 97, [b] 98, [ab] 256, [aba] 258; dưới ngoặc [ab] nhãn "ab có: 256", dưới ngoặc [aba] nhãn "aba có: 258"; cụm cuối viền đậm, nhãn "dùng ngay" |
| `lzw-ma-chua-co-run-0..4.svg` | `s03-11` | mới (từ `note-lzw-ma-chua-co.svg`); vòng 2: sửa; vòng 3: sửa | hai hàng "mã hóa", "giải mã", bốn cột mã. Hàng mã hóa: "97 · thêm 256 = ab", "98 · thêm 257 = ba", "256 · thêm 258 = aba", "258". Hàng giải mã: "a", "b · thêm 256", "ab · thêm 257", rồi cột 4 "w = ab", ô "ab ?" có mũi tên cong từ "?" về chữ đầu "a" của chính ô, nhãn "chữ đầu của nó", "? = a", rồi "chưa có: aba", "thêm 258". Mũi tên chéo "chậm một mục" (cùng nhãn ở `s03-07`); cột 258 viền đậm. Mỗi nhãn ≤ 5 âm tiết (nhãn dài tách thành hai `<text>`) |
| `lzw-chi-s-slide.svg` | `s03-12` | mới (vòng 1); vòng 2: sửa | dải 7 ô `abababa` của `s03-09`; ngoặc "χ = a", "S = b" trên ô 3–4; ngoặc dưới ô 3–7 "χSχSχ"; hai ngoặc cụm phát "ab" (256) và "aba" (258) viền đậm, nhãn "w₃ = ab", "w₄ = aba"; nhãn "k₄ = 258 = next_code". Mọi nhãn ≤ 5 âm tiết |
| `lzw-cum-mau-slide.svg` | `s03-13` | mới (vòng 2); vòng 3: sửa | dải 13 ô `aabaacabcabcb`, ngoặc trên mười cụm phát: [a] 97, [a] 97, [b] 98, [aa] 256, [c] 99, [ab] 257, [ca] 260, [b] 98, [c] 99, [b] 98 (Ví dụ 11.12); bảy ngoặc một ô tô nhạt, ba nhãn "7 mã một ký tự", "chuỗi ngắn", "từ điển còn non"; trên dải hai nhãn cạnh nhau "LZ78: 6 × 12 = 72", "LZW: 10 × 9 = 90", giữa chúng ngoặc "mã rẻ hơn", "nhưng nhiều mã". Dưới dải một thước "n/τ: ký tự mỗi mã" từ 1 tới 3, ba vạch "1,125 (b = 9)", "1,5 (b = 12)", "2,625" kèm nhãn tách "LZ78, M = 4 096"; ngoặc nối vạch 1,5 với vạch 2,625, nhãn "cùng mã 12 bit"; chấm "mẫu 1,3" giữa vạch 1,125 và vạch 1,5; phần bên phải mỗi vạch tô nhạt, nhãn "có lợi". Mọi nhãn ≤ 5 âm tiết. Luận điểm của hình là dòng "Trực quan." |
| `dct-ham-co-so-slide.svg` | `s04-02` | sửa (từ `note-dct-ham-co-so.svg`); vòng 1: sửa nhãn; vòng 2: sửa | bốn mẫu $8\times8$ tô xám theo $T_{u\xi}T_{v\eta}$, nhãn "(0,0) phẳng", "(0,1) đổi ngang", "(1,0) đổi dọc", "(7,7) bàn cờ"; mỗi mẫu dạng tích ngoài: bên trái một cột cao theo hàng $u$ của $T$, nhãn "hàng u, dọc"; phía trên một hàng cao theo hàng $v$, nhãn "hàng v, ngang" |
| `nang-luong-khoi-slide.svg` | `s04-03` | mới; vòng 1: sửa nhãn | trái, khối $P$ $8\times8$ tô xám theo mức, nhãn "khối gần phẳng", "hàng 0: ví dụ RMS"; mũi tên "DCT"; phải, lưới $8\times8$ tô theo $F_{uv}^2$, ô $(0,0)$ "79,8 %", vùng $u+v\le2$ "84,9 %", vùng $u+v\ge8$ "4,6 %". Luận điểm của hình là dòng "Trực quan." |
| `duong-ong-slide.svg` | `s04-05` | sửa (từ `note-jpeg-duong-ong.svg`); vòng 2: sửa; vòng 3: sửa | trước ô DỊCH-MỨC một dải ảnh nhỏ, nhãn "chỉ nhớ 8 hàng", cắt thành ô vuông, nhãn "khối 8×8"; hàng nén DỊCH-MỨC → DCT-KHỐI → LƯỢNG-TỬ → GHI-HỆ-SỐ, dưới bốn ô bốn ảnh nhỏ của khối mẫu: "gần phẳng" (khối $P$), "dồn góc" (lưới năng lượng), "nhiều số 0" (30 ô khác 0), "dòng bit" (205 bit); hàng giải nén ĐỌC-HỆ-SỐ → GIẢI-LƯỢNG-TỬ → IDCT-KHỐI → CỘNG-128-LÀM-TRÒN-CẮT; ô LƯỢNG-TỬ viền đậm "mất dữ liệu". Mọi nhãn ≤ 5 âm tiết |
| `zigzag-ma-he-so-slide.svg` | `s04-07` | sửa (từ `zigzag-khoi-luong-tu-trang-chieu.svg`, chỉ đường đi); vòng 1: sửa nhãn; vòng 2: sửa; vòng 3: sửa | lưới $8\times8$ tô nền nhạt theo $F_{uv}^2$ của `s04-03` (cùng thang xám), nhãn "nhiều năng lượng" ở góc trên trái, "gần 0" ở góc dưới phải; đường zigzag đánh số ô 1–10, mũi tên dọc đường đi "số 0 dồn cuối"; nhãn "s chẵn: lên", "s lẻ: xuống" trên hai đường chéo, "DC = F₀₀" ở ô 1, "AC" ở ô 2; trong bảng, nhãn "4 bit" trên ô `0010`, "bit đầu 1: dương" trên ô `111110`, "bit đầu 0: âm" trên ô `011`, cạnh cột tiền tố hai nhãn "00: loạt", "01 hay 1: số". Mọi nhãn ≤ 5 âm tiết |
| `zigzag-khoi-run-0..3.svg` | `s04-09` | mới (từ `note-zigzag-khoi-luong-tu.svg`); vòng 1: sửa nhãn; vòng 2: sửa | lớp 0 khối $P$ tô xám, nhãn "khối gần phẳng"; lớp 1 lưới năng lượng của `s04-03`, ô $(0,0)$ "186"; lớp 2 30 ô khác 0 tô cam, hai khung trục số cạnh nhau: khung 1 quanh $-20$: vạch $-22{,}5$, $-17{,}5$, khoảng giữa tô nhạt, nhãn "nhiều–một"; chấm $-18$, nhãn "−18 ↦ −4", "lệch 2 ≤ 2,5"; chấm $-21$, nhãn "cũng ↦ −4"; khung 2 cho hệ số tần số cao $F_{76}=-6$: ô quanh 0 rộng 29, vạch $-14{,}5$, $14{,}5$, nhãn "Q = 29", "−6 ↦ 0". Lớp 3 đường zigzag; dưới lưới dải 15 ô theo thứ tự zigzag, hàng "h": 62, −4, 4, −1, −5, 2, −1, 3, −3, −1, 0, 0, 0, −1, 2; hàng "r": 0 ở vị trí 1–10, 1, 2, 3 ở vị trí 11–13, 0 ở 14–15; ngoặc trên vị trí 11–13 "r tăng", ô 14 viền đậm "ghi loạt 3"; sau "…", ô 55 viền đậm "vị trí 55", ô 56–64 có r = 1 … 9, nhãn "trả r = 9". Mọi nhãn ≤ 5 âm tiết |
| `dct-nhan-ma-tran-slide.svg` | `s05-01` | sửa (từ `note-dct-nhan-ma-tran.svg`); vòng 1: sửa nhãn; vòng 2: sửa; vòng 3: sửa | "A" · "Tᵀ" = "B", rồi "T" · "B" = "F"; hàng ξ của A và cột 0 của Tᵀ tô cam; cột 0 của B viền đậm, hàng $u$ của T tô nhạt, nhãn "× hàng u"; tám mũi tên từ cột 0 của B qua hàng đó tới $F_{00},\ldots,F_{70}$; cạnh tám mũi tên hai nhãn đối chiếu "tổng kép: tính 8 lần" (nét đứt, xám) và "hai tích: tính 1 lần" (viền đậm); dưới B nhãn "nhớ thêm 64 số"; "DCT từng hàng" dưới $A\cdot T^{\top}$, "DCT từng cột" dưới $T\cdot B$ (số $1\,024$ để trang tính đúng công bố). Mọi nhãn ≤ 5 âm tiết |
| `byte-rms-hai-anh-slide.svg` | `s05-04` | sửa (từ `note-cheetah-byte-rms.svg`); vòng 1: sửa nhãn; vòng 2: sửa; vòng 3: sửa | trục ngang RMS, trục đứng byte; tám chấm mỗi ảnh nối thành đường, nhãn "CHEETAH.GS", "CLOWN.GS"; "q = 1", "q = 25"; đường "ε = 10"; chấm của CHEETAH.GS ở "q = 4" viền đậm, nhãn "11 731"; chấm CLOWN.GS ở "q = 4" nhãn "9 674"; mũi tên mảnh dọc đường CHEETAH.GS, nhãn "q tăng"; vùng tô nhạt giữa chấm CLOWN.GS ở $q=4$ và đường $\varepsilon$, nhãn "còn dư" |
| `ba-bo-nen-run-0..2.svg` | `s06-01` | mới; vòng 1: thành lớp chạy tay; vòng 2: sửa; vòng 3: sửa | Lớp 0: khung hai nửa, chưa có thanh; nhãn đơn vị "bit" ở nửa trên, "byte" ở nửa dưới. Lớp 1, nửa trên trái: thanh bit trên `aabaacabcabcb`: "thô 104" nét đứt; "LZ77 70" kèm "5 × 14" và "W = 6, L = 4"; "LZ78 72" kèm "6 × 12" và "M = 8"; "LZW 90" kèm "10 × 9" và "b = 9"; thanh xám "Huffman 20" kèm ba nhãn tách "chưa kể bảng mã", "ngắn nhất ở đây", "thật: LZ77 rồi Huffman". Nửa trên phải: ba cặp chấm "ký tự mỗi mã" và vạch "hòa vốn", mỗi vạch ghi phép chia: LZ77 "2,6" với "14/8 = 1,75", LZ78 "2,17" với "12/8 = 1,5", LZW "1,3" với "9/8 = 1,125"; phần bên phải mỗi vạch tô nhạt, nhãn "ngắn hơn thô"; ngoặc dưới ba chấm, nhãn "cụm quá ngắn", "chưa thắng Huffman"; nhãn "7/10 mã một ký tự" cạnh LZW. Lớp 2, nửa dưới: hai cột chồng, mỗi đoạn một ảnh. Cột "q chung = 4": đoạn "CHEETAH" "11 731", đoạn "CLOWN" "9 674", đỉnh "= 21 405". Cột "mỗi ảnh một q": đoạn "CHEETAH, q = 4" "11 731", đoạn "CLOWN, q = 5" "8 636", đỉnh "= 20 367". Ngoặc giữa hai đỉnh "ít hơn 1 038". Trong đoạn CHEETAH của cột "mỗi ảnh một q", nhãn gạch ngang "q = 5: 10,9 > ε". Bên trái, cột thứ ba nét đứt "theo cận: q = 2": đoạn "18 367", "14 243", đỉnh "= 32 610"; ngoặc từ cột này tới cột "mỗi ảnh một q", nhãn "đo: ít hơn", "12 243". Trong từng đoạn một nhãn RMS: "RMS 9,9", "7,9"; "9,9", "8,6"; nhãn góc "đều ≤ ε = 10" (không vẽ đường ε trên trục byte). Mọi nhãn ≤ 5 âm tiết. Luận điểm của lớp 1 là dòng văn bản trên mặt trang (từ điển chỉ thắng khi cụm lặp dài; trên chuỗi mẫu 13 ký tự Huffman ngắn nhất), của lớp 2 là dòng ảnh (đo RMS từng ảnh cho ít byte hơn cả một $q$ chung lẫn $q$ mà cận bảo đảm) |
| `chon-phuong-phap-run-0..3.svg` | `s06-04` | mới (vòng 1); vòng 2: sửa; vòng 3: sửa | cây quyết định. Lớp 0: gốc "khôi phục đúng?". Lớp 1, đường của kho (i): "có" tới "cụm lặp dài?" ("không" tới lá "Huffman (Bài 10)", nhãn "như chuỗi mẫu"); "có" tới "hai phần khác?"; "không" tới "trong cửa sổ W?"; "có" tới lá "LZ77", nhãn "(i)"; "không" tới lá "LZW". Lớp 2, đường của kho (ii): "có" từ "hai phần khác?" tới lá "LZW, xóa từ điển", cung mang nhãn "hòa vốn thấp hơn LZ78", nhãn "(ii)". Lớp 3, đường của kho (iii): "không" từ gốc, cung mang nhãn "ngắn mọi ảnh: phải mất", tới lá "theo khối, chọn q" kèm "hai tích", nhãn "(iii)"; dưới lá một lá gạch chéo "LZ77 trên ảnh" kèm "32 000 × 24 bit", "2 điểm < 3". Mọi nhãn ≤ 5 âm tiết |
| `chep-2-9-e-run-0..3.svg` | `s07-02` | mới; vòng 1: thành lớp chạy tay; vòng 2: sửa | 14 ô; lớp 0 ô 1–4 `abcd` "có sẵn"; lớp 1 hai mũi tên lùi 2 "j = 1, 2" từ ô 3, 4, ô 5–6 ghi c, d; lớp 2 bảy mũi tên bậc thang "j = 3 … 9" viền đậm, nhãn "vừa ghi", ô 7–13 ghi ký tự vừa chép, số $j$ nhỏ phía trên mỗi ô đích, ô 14 "e"; lớp 3 khung nhỏ bên phải "chép khối": đọc ô 3–11 một lần, chỉ có `cd`, nhãn "thiếu 7 ô" |
| `lz77-vet-run-0..2.svg` | `s07-04` | mới (vòng 1); vòng 2: sửa; vòng 3: sửa | lớp 0 hai dải 15 ô trống. Lớp 1, dải trên "p = 8": nền "lịch sử" ô 3–8, ô 1–2 xám "ngoài cửa sổ", nền "nhìn trước" ô 9–12; cung "d = 3" từ ô 9–11 về ô 6–8 viền đậm; cung "d = 6" mờ, nhãn "ℓ = 2"; ô 12 "c = a". Lớp 2, dải dưới "p = 12": "lịch sử" ô 7–12, "nhìn trước" ô 13–15, ô 15 viền nét đứt, nhãn "ký tự kế"; nhãn "g = 2" dưới ô 13–14; cung "d = 1" viền đậm, hai nhãn "dừng ở g", "nguồn chồng"; ô 15 "c = c". Mọi nhãn ≤ 5 âm tiết |
| `lz78-cay-6-nut-slide.svg` | `s07-08` | mới (mở rộng `lz78-cay-run-4`); vòng 1: sửa nhãn; vòng 2: sửa | gốc 0; cạnh ghi ký tự; 1 = a, 4 = c dưới gốc; 2 = ab, 3 = aa dưới 1; 5 = abc dưới 2, 6 = abcb dưới 5, hai nút 5, 6 viền đậm nhãn "mới"; đường 6 → 0 nét đứt viền đậm, nhãn "đọc lên: bcba", "đảo: abcb"; đường 0 → 1 → 2 → 5 nét chấm, nhãn "tra con" (bộ mã hóa đi xuống, bộ giải mã đi lên trên cùng cây) |
| `lzw-cum-phat-slide.svg` | `s07-11` | mới; vòng 1: sửa nhãn; vòng 2: sửa; vòng 3: sửa | 15 ô `aacaacabcabaaac`; ngoặc trên mỗi cụm phát kèm mã (97, 97, 99, 256, 258, 98, 260, 256, 257); ngoặc nét đứt "χSχSχ" dưới ô 1–7 và ô 12–14, nhãn "cần, chưa đủ"; ở ô 1 nhãn "cụm: a", ở ô 12–13 nhãn "cụm: aa"; hai dải mờ phía trên đoạn cho hai cụm cần có "χS", "χSχ", nhãn "không đúng đầu"; trên ô 1–3 dải mờ "cần: aac", trên ô 4–7 "cần: aaca", ở ô 1 thêm "chỉ có một byte"; trên ô 12 "cần: a", trên ô 13–14 "cần: aa", ở ô 12–13 "256 = aa đã thêm". Bố cục: ngoặc cụm thật kèm mã ở trên dải ô, dải mờ "cần: …" ở dưới, so theo chiều dọc. Mọi nhãn ≤ 5 âm tiết |
| `toan-anh-theo-khoi-slide.svg` | `s07-13` | mới; vòng 1: sửa nhãn; vòng 2: sửa; vòng 3: sửa | bốn thanh ngang thang log. Thanh 1 "toàn ảnh, tổng kép" với ba nhãn tách "m hệ số", "× m số hạng", "× 2", rồi $2m^2$ và $8{,}2\cdot10^9$; thanh 2 "toàn ảnh, hai tích" với hai nhãn tách "tích 1: m × 200", "tích 2: m × 320", $3{,}3\cdot10^7$; thanh 3 "theo khối, tổng kép" với "m/64 khối", "× 8 192", rồi $128m$, $8{,}2\cdot10^6$; thanh 4 "theo khối, hai tích" với "m/64 khối", "× 1 024", rồi $16m$, $1{,}0\cdot10^6$; mỗi nhãn một `<text>`; ngoặc "×1 000" nối thanh 1 với thanh 3, "×32,5" nối thanh 2 với thanh 4. Cạnh thanh 3 nhãn nhỏ "khối mẫu: F₀₀ 79,8 %". Dải nhỏ bên dưới, nhãn "bộ nhớ (điểm)", hai thanh bộ nhớ "cả ảnh: 64 000", "dải: 2 560". Mọi nhãn ≤ 5 âm tiết |

Hình của ghi chú không lên deck: `note-hai-dac-ta.svg`, `note-cau-truc-chuong-11.svg` và các hình khác chỉ làm gốc cho bản `-slide`. Tám tệp `*-trang-chieu.svg` của deck cũ không dùng.

Mạch có hình (NT29): 1 (`s01-06`, `s01-07`, `s01-11`); 2 (`s02-02`, `s02-03`, `s02-05`, `s02-07`); 3 (`s03-01`, `s03-02`, `s03-04`, `s03-05`, `s03-07`, `s03-09`, `s03-11`, `s03-12`, `s03-13`); 4 (`s04-02`, `s04-03`, `s04-05`, `s04-07`, `s04-09`); 5 (`s05-01`, `s05-04`); 6 (`s06-01`, `s06-04`); 7 (`s07-02`, `s07-04`, `s07-08`, `s07-11`, `s07-13`). Tổng 30 trang có hình, 30 tệp hay bộ lớp (vòng 2; trang "Tính đúng:", "Ý tưởng chứng minh:" có hình vẫn trần 50, NT-DSFA-16 (c)).

## 6. Từng trang

Mỗi trang ghi: mạch và vị trí trong trình tự NT-DSFA-14; mục đích và việc của sinh viên; đầu vào và sản phẩm; loại nội dung NT30; mặt trang; hình; fragment (trang ▶ và ba trang ngoại lệ); ghi chú diễn giả; nguồn trong ghi chú; số đếm (đo, mục 10); `note-topic-id` và mục tiêu (NT34); quyết định (`thêm` cho mọi trang, vì deck dựng lại toàn bộ). Trang tiêu đề mạch ghi ít trường hơn.

### Mạch 1 — Mở đầu (`#/1`, 11 trang, 16 phút)

Khung NT11 (bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm) cộng bước 1–3 của NT-DSFA-14 cho hai bài toán: Định nghĩa 11.1 (`s01-06`); bài toán nén chuỗi có cụm lặp kèm ví dụ (`s01-07`); bài toán nén ảnh có ngưỡng sai số kèm bảng ba mức $q$ (`s01-08`); ví dụ tính tay của mạch cùng câu hỏi của mạch: tốc độ bit và sai số RMS trên CHEETAH.GS (`s01-09`); bảng ứng dụng của cả hai (`s01-10`); bản đồ "bài toán → thuật toán chính → cải tiến" (`s01-11`). Tiêu chí miễn ở vòng rà: Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán. Nguồn của bài toán và ứng dụng chỉ ở ghi chú diễn giả.

#### `lec11-s01-01` — Bìa

- **Chức năng; việc của sinh viên:** nêu luận đề của bài; đọc.
- **Mặt trang:** tiêu đề "Nén bằng từ điển và nén mất dữ liệu", "Bài 11"; luận đề "Văn bản nén đúng nhờ thay cụm lặp bằng tham chiếu; ảnh nén trong ngưỡng sai số nhờ làm tròn hệ số." (22 âm tiết ≤ 22, một câu, không `<br>`, `THESIS22`); tên học phần, học kỳ, trường.
- **Hình:** không.
- **Ghi chú diễn giả:** Hai loại dữ liệu, hai đặc tả: văn bản phải giải nén ra đúng từng byte, ảnh chụp chỉ cần sai số nhỏ. Với văn bản, LZ77, LZ78, LZW thay một cụm đã gặp bằng một tham chiếu; có lợi khi cụm lặp đủ dài và còn trong cửa sổ hay từ điển. Với ảnh, nén theo khối làm tròn hệ số DCT theo bước lượng tử; hệ số tần số cao vốn nhỏ nên phần lớn về 0, sai số khối không quá $\beta(q)+\tfrac12$. Nguồn: ghi chú, đoạn mở đầu, Tóm tắt chương.
- **Quyết định:** thêm; luận đề `outline.md` §4.2 ("bằng bỏ chi tiết nhỏ") đổi theo cổng (mục 15): vế văn bản nêu đặc tả khôi phục đúng và cơ chế chung của LZ77, LZ78, LZW (tham chiếu lùi hay mã từ điển); vế ảnh nêu đặc tả sai số trong ngưỡng và cơ chế LƯỢNG-TỬ (làm tròn mọi hệ số, không bỏ hệ số nào trước khi làm tròn); chỉ dùng từ sinh viên đã có ("tham chiếu", "hệ số" là từ thường).
- **Số đếm:** — (bìa). **note-topic-id:** —. **Mục tiêu:** —.

#### `lec11-s01-02` — Tiên quyết và quy ước

- **Chức năng; việc của sinh viên:** nhắc hai kết quả dùng ngay (Mệnh đề 10.2 cùng mã Huffman; số bit của một bộ đếm, có ví dụ) và ký hiệu chuỗi; ma trận trực chuẩn nhắc lại ở trang chứng minh của mạch 4 (`s04-04`), bảng băm ở listing LZ78 (`s03-03`).
- **Đầu vào; sản phẩm:** Bài 10, Bài 08; trả lời được câu ôn nhanh 1 (3 bit).
- **Loại NT30:** danh sách ngắn, không hình.
- **Mặt trang:**
  - "**Nhắc lại:** không mã nào rút ngắn mọi thông điệp (Mệnh đề 10.2)."
  - "**Nhắc lại:** $r+1$ giá trị: $\lceil\log_2(r+1)\rceil$ bit; $0..4$: 3 bit."
  - "**Ký hiệu:** $\Sigma$: 256 byte; $x=x_1\cdots x_n$; $x[i..j]$."
- **Hình:** không.
- **Ghi chú diễn giả:** Mệnh đề 10.2: mọi đơn ánh từ chuỗi $n$ bit vào chuỗi bit có một ảnh dài ít nhất $n$. Mã Huffman cho độ dài trung bình $H\le\bar\ell<H+1$ (Hệ quả 10.19). Độ dài khớp $\ell$ nhận $0,\ldots,4$ là 5 giá trị, cần $\lceil\log_25\rceil=3$ bit. $x[i..j]$ rỗng khi $i>j$; số thập phân viết dấu phẩy. Ví dụ thứ hai dùng ở mạch 2: sáu khoảng lùi $1..6$ cũng cần 3 bit, nên một tham chiếu với $W=6$, $L=4$ tốn $3+3=6$ bit. Mã Huffman (Bài 10) gán từ mã ngắn cho ký tự hay gặp; với chuỗi mẫu, $\mathrm a=0$, $\mathrm b=10$, $\mathrm c=11$. Nguồn: ghi chú, Kiến thức tiên quyết, Bảng ký hiệu.
- **Nguồn trong ghi chú:** Kiến thức tiên quyết; Bảng ký hiệu.
- **Quyết định:** thêm; $H\le\bar\ell<H+1$ xuống ghi chú diễn giả (công thức nội dòng hai quan hệ, `INLINEREL`); vòng 1: số bit của bộ đếm có ví dụ $\ell\in\{0,\ldots,4\}$ trên mặt trang; ma trận trực chuẩn chuyển sang `s04-04`, bảng băm sang `s03-03`, nơi dùng tới (báo cáo mạch 1, `s01-02`); vòng 2: ví dụ ghi $0..4$ thay $\ell$ chưa định nghĩa; khoảng lùi $1..6$ và nhắc Huffman ở ghi chú diễn giả, từ mã Huffman trên hình `s01-07`, để giữ trang ≤ 30 (báo cáo mạch 1, `s01-02`).
- **Số đếm:** 30 (trần 40). **note-topic-id:** `lec-11-topic-01`. **Mục tiêu:** 2, 4.

#### `lec11-s01-03` — Mục tiêu học tập

- **Chức năng:** sáu mục tiêu, mỗi dòng động từ cộng đối tượng, ≤ 12 âm tiết (NT34), theo sáu mục tiêu của ghi chú.
- **Loại NT30:** danh sách đánh số.
- **Mặt trang:**
  - "Tính tốc độ bit và sai số RMS" (7)
  - "Mã hóa, giải mã LZ77 và chứng minh khôi phục đúng" (11)
  - "Mã hóa, giải mã LZ78, LZW, kể cả mã chưa có" (11)
  - "Nén một khối $8\times8$, chặn sai số theo bước lượng tử" (11)
  - "Đếm phép nhân của DCT, chọn hệ số chất lượng" (10)
  - "Chọn phương pháp nén theo đặc tả, dữ liệu" (9)
- **Hình:** không.
- **Ghi chú diễn giả:** mỗi mục tiêu gắn mạch và bài tập theo mục 7: mục tiêu 1 ở mạch 1, Bài tập 11.1; 2 ở mạch 2, Bài tập 11.2, 11.7, 11.8; 3 ở mạch 3, Bài tập 11.3, 11.10, 11.11; 4 ở mạch 4, Bài tập 11.4, 11.12; 5 ở mạch 5, Bài tập 11.5, 11.12(c); 6 ở mạch 6, Bài tập 11.6. Mục tiêu 6 đủ ba yếu tố ở ghi chú: đặc tả khôi phục, dạng dư thừa, bộ nhớ.
- **Quyết định:** thêm; mục tiêu 6 rút "dạng dư thừa, bộ nhớ" thành "dữ liệu" để ≤ 12 âm tiết (đủ ở ghi chú diễn giả).
- **Số đếm:** 60 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** Mục tiêu học tập. **Mục tiêu:** cả sáu.

#### `lec11-s01-04` — Nội dung

- **Mặt trang:** danh sách đánh số khớp `#/N`:
  - "Mở đầu"
  - "Nén chuỗi có cụm lặp: nén cửa sổ trượt LZ77"
  - "Từ điển cụm LZ78 và từ điển nạp sẵn LZW"
  - "Nén ảnh có ngưỡng sai số: biến đổi cosine rời rạc và lượng tử hóa"
  - "Biến đổi cosine bằng nhân ma trận và chọn hệ số chất lượng"
  - "Tổng kết"
  - "Bài tập trên lớp"
- **Hình:** không.
- **Ghi chú diễn giả:** mạch 2–3 giải bài toán chuỗi, mạch 4–5 giải bài toán ảnh; mỗi cặp gồm thuật toán chính rồi hai cải tiến. Ghi chú bài giảng có cùng sáu mục.
- **Quyết định:** thêm; tên mạch nguyên văn tên mục `##` của ghi chú.
- **Số đếm:** 56 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** —. **Mục tiêu:** —.

#### `lec11-s01-05` — Vấn đề trung tâm

- **Chức năng:** nêu câu hỏi trung tâm của ghi chú dưới dạng hai kho dữ liệu: dữ liệu, đặc tả, giới hạn (NT11, NT-DSFA-5).
- **Việc của sinh viên:** đoán một tỷ lệ nén cho mỗi kho trước khi học.
- **Loại NT30:** bảng so sánh hai kho.
- **Mặt trang:**
  - "**Câu hỏi:** nén mỗi kho thế nào?"
  - bảng `Kho | Đặc tả | Dư thừa`: văn bản | đúng từng byte | cụm lặp ; $1\,000$ ảnh, 64 MB | RMS $\le10$ mức xám | lệch nhỏ khó thấy, ít lặp
- **Hình:** không.
- **Ghi chú diễn giả:** câu trả lời theo mạch, chỉ ở đây: mạch 2: LZ77 dùng lại cụm trong cửa sổ, trên `aacaacabcabaaac` năm bộ ba 70 bit so với 120 bit thô; mạch 3: LZ78, LZW nhớ cụm ở mọi khoảng cách; mạch 4: nén theo khối, khối CHEETAH.GS với $q=2$ còn 205 bit so với 512; mạch 5: chọn $q$ riêng cho mỗi ảnh, cả danh mục khoảng $11{,}7$ MB nếu mọi ảnh như CHEETAH.GS. Danh mục là $1\,000$ ảnh $320\times200$ điểm (Nelson và Gailly 1996, Chương 11). Kho văn bản là chuỗi byte; kho ảnh là $1\,000$ ảnh xám $320\times200$, 64 MB. Bộ nhớ: kho văn bản không được tăng theo $n$, kho ảnh chỉ giữ một dải 8 hàng. Nguồn: ghi chú, đoạn mở đầu, §1, Tình huống 11.1.
- **Quyết định:** thêm; khung NT11 mặc định (P5); vòng 1: ô bộ nhớ của kho văn bản "không tăng theo $n$", ô đặc tả ảnh có đơn vị "mức xám" (báo cáo mạch 1, `s01-05`); việc đoán tỷ lệ ở ghi chú diễn giả; vòng 2: cột "Dư thừa" thay cột "Bộ nhớ": văn bản có cụm lặp, ở ảnh mắt khó thấy lệch nhỏ và cụm ít lặp đúng từng byte (nhãn cầu "ảnh ít lặp đúng" ở hình `s01-11`) (báo cáo mạch 1, `s01-05`); ràng buộc bộ nhớ đã ở dòng "Đầu vào:" của `s01-07`, `s01-08` và ở ghi chú diễn giả, để trang giữ ≤ 30.
- **Số đếm:** 30 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** mở đầu ghi chú. **Mục tiêu:** —.

#### `lec11-s01-06` — Bộ nén và hai đặc tả khôi phục

- **Mạch / bước:** mạch 1, khung chung của hai bài toán (bước 1, phần định nghĩa).
- **Mục đích; việc của sinh viên:** định nghĩa tốc độ bit, sai số RMS, hai đặc tả; chỉ ra trên hình hàng nào đòi $\varphi$ đơn ánh.
- **Đầu vào; sản phẩm:** Mệnh đề 10.2; phát biểu đúng hai đặc tả, dùng ở `s01-07`, `s01-08`.
- **Loại NT30:** cấu trúc (hai đường đi của dữ liệu) → hình.
- **Mặt trang:**
  - $$y=\psi(\varphi(x)),\qquad R=\frac{\underbrace{\lvert\varphi(x)\rvert}_{(1)}}{\underbrace{m}_{(2)}},\qquad E_{\mathrm{RMS}}(x,y)=\sqrt{\frac1m\sum_{i=1}^{m}(x_i-y_i)^2}$$
  - `.formula-legend`: "(1) bit dòng nén · (2) số mẫu $m$"
  - "Tốc độ bit (bit rate), sai số RMS (root mean squared error)."
  - "Khôi phục đúng: $y=x$ (lossless); gần đúng: $E_{\mathrm{RMS}}\le\varepsilon$ (lossy)."
- **Hình:** `hai-dac-ta-slide.svg` (mục 5): hàng "văn bản x" → hộp "bộ nén φ" → "dòng bit" → hộp "giải nén ψ" → "y = x", nhãn "đúng từng byte", "φ đơn ánh", dưới "dòng bit" nhãn "không ngắn mọi x"; hàng "khối ảnh P" … "P̃ = y", nhãn "RMS ≤ ε", cạnh hộp φ nhãn "không đơn ánh"; hai khối "hai khối gần nhau" cùng chỉ vào một dòng bit, nhãn "gộp: ngắn hơn". Luận điểm của hình là dòng hai đặc tả trên mặt trang.
- **Ghi chú diễn giả:** $y=\psi(\varphi(x))$ là dữ liệu tái tạo; $\lvert\varphi(x)\rvert$ là số bit của dòng nén; $m$ là số mẫu: số byte của văn bản, số điểm của ảnh; với ảnh, $R$ đo bằng bit mỗi điểm ảnh. Khôi phục đúng là nén không mất dữ liệu, khôi phục gần đúng với $\varepsilon>0$ là nén mất dữ liệu. $E_{\mathrm{RMS}}=0$ khi và chỉ khi $x=y$, nên khôi phục đúng là trường hợp $\varepsilon=0$. Hàng trên của hình buộc $\varphi$ đơn ánh; hàng dưới cho phép hai khối chung một dòng bit. Nguồn: ghi chú Đ 11.1 và các câu sau.
- **Nguồn trong ghi chú:** §1.1, Định nghĩa 11.1.
- **Quyết định:** thêm; tên tiếng Anh "lossless", "lossy" đứng sau tên đặc tả để giữ trần 30; nhãn (1), (2) của $R$ theo NT31 (cổng, mục 15); tên $\varphi$, $\psi$ nằm trên hai hộp của hình; vòng 1: nhãn hình "φ đơn ánh", "hai khối gần nhau", "gộp: ngắn hơn", "P̃ = y" (báo cáo mạch 1, `s01-06`); dòng "Trực quan." không thêm vì trang ở trần 30 (mục 17); vòng 2: nhãn "không ngắn mọi x" (Mệnh đề 10.2) và "không đơn ánh" ở hàng ảnh mang ý trực quan thay dòng chữ (báo cáo mạch 1, `s01-06`).
- **Số đếm:** 29 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-02`. **Mục tiêu:** 1.

#### `lec11-s01-07` — Bài toán: nén chuỗi có cụm lặp

- **Mạch / bước:** mạch 1, bước 1–2 của bài toán chuỗi.
- **Mục đích; việc của sinh viên:** phát biểu bài toán; thấy mã Huffman trả cho lần lặp của một cụm đúng số bit như lần đầu.
- **Đầu vào; sản phẩm:** mã Huffman (`s01-02`); nhận ra "4 bit, rồi lại 4 bit".
- **Loại NT30:** dãy ký hiệu có đánh dấu → hình.
- **Mặt trang:**
  - "**Đầu vào:** chuỗi một lượt; nhớ không tăng theo $n$."
  - "**Đầu ra:** đúng từng byte, ít bit khi lặp nhiều."
  - "**Kết luận:** cụm càng dài, tham chiếu càng lợi."
- **Hình:** `cum-lap-huffman-slide.svg` (mục 5): 15 ô `aacaacabcabaaac`; dưới mỗi ô từ mã; chú giải "mã Huffman (Bài 10)", "a = 0", "b = 10", "c = 11"; hai cụm `aac` viền đậm, ngoặc "Huffman: 4 bit" dưới mỗi cụm; trên cụm thứ hai mũi tên lùi về cụm đầu, nhãn "lùi 3, chép 3". Dưới dải 15 ô nhãn "cả chuỗi: 21 bit". Khung bên phải, hai cặp thanh ngang. Cặp trên, nhãn "`aac`", "đồ chơi": thanh "Huffman 4"; thanh "tham chiếu 6", dưới thanh hai nhãn tách "lùi tới 6: 3 bit", "chép tới 4: 3 bit" (bộ đếm của `s01-02`). Cặp dưới, nhãn "258 ký tự", "DEFLATE": thanh dài "Huffman ≥ 258", nhãn phụ "≥ 1 bit mỗi ký tự"; thanh rất ngắn "tham chiếu 23", hai nhãn phụ "lùi tới 32 768: 15", "dài tới 258: 8". Cạnh khung hai nhãn chung "cụm ngắn: Huffman rẻ", "cụm dài, xa: tham chiếu". Mọi nhãn ≤ 5 âm tiết. Luận điểm của hình là dòng "Kết luận:".
- **Ghi chú diễn giả:** $x=$ `aacaacabcabaaac`, $n=15$, 120 bit thô; số lần xuất hiện a 9, c 4, b 2; Huffman bậc 0: $\mathrm a=0$, $\mathrm b=10$, $\mathrm c=11$. Mô hình bậc 0 gán cho $x_4$ cùng xác suất như $x_1$, nên mỗi lần lặp tốn số bit tỷ lệ với độ dài cụm. Thời gian xử lý mỗi ký tự không phụ thuộc $n$. Trên dữ liệu thật: tên "Jacob Ziv" lặp rải rác trong một cuốn sách, họ "Jones" ở nhiều dòng liên tiếp của một danh bạ (Nelson và Gailly 1996, Chương 9). Trên cụm `aac` ba ký tự, tham chiếu 6 bit còn đắt hơn 4 bit Huffman; lần lặp của cụm dài $\ell$ tốn số bit tỷ lệ với $\ell$, còn tham chiếu thì không (Ví dụ 11.1, Kết luận), nên cụm dài thì tham chiếu rẻ hơn. Cả chuỗi mẫu Huffman chỉ tốn 21 bit, ít hơn 70 bit của LZ77 ở mạch 2: chuỗi quá ngắn. Hai số 3 của cặp trên: lùi $1..6$ cần $\lceil\log_26\rceil=3$ bit, chép $0..4$ cần 3 bit. Cặp dưới dùng giới hạn của DEFLATE ở ghi chú §1.2: lùi tối đa $32\,768$ cần 15 bit, độ dài $3..258$ (256 giá trị) cần 8 bit, tổng 23 bit; mỗi từ mã Huffman dài ít nhất 1 bit, nên 258 ký tự tốn ít nhất 258 bit. Từ 24 ký tự trở lên, tham chiếu 23 bit rẻ hơn mọi mã Huffman; vì vậy gzip dùng cả hai: tham chiếu cho cụm dài, Huffman cho phần còn lại. Nguồn: ghi chú Đ 11.2, VD 11.1.
- **Nguồn trong ghi chú:** §1.2, Định nghĩa 11.2, Ví dụ 11.1.
- **Quyết định:** thêm; vòng 1: đầu ra, mô hình bộ nhớ theo Định nghĩa 11.2 và dòng "Kết luận:" so lần lặp với tham chiếu (báo cáo mạch 1, `s01-08` cũ); hình có từ mã và tham chiếu; vòng 2: dòng "Kết luận:" nói theo quy mô (Ví dụ 11.1, Kết luận) thay "lặp lại vẫn 4 bit", vì hình cho tham chiếu 6 bit > 4 bit; khung hai thanh 4 và 6 trên cụm `aac` cùng nhãn "cụm ngắn: Huffman rẻ", "cụm dài: tham chiếu rẻ" (báo cáo mạch 1, `s01-07`); cặp thanh cụm 258 ký tự (≈ 361 và 23 bit) không đưa vì số không có trong ghi chú (P1), xem mục 19; vòng 3: cặp thanh thứ hai cho "cụm dài" với giới hạn DEFLATE của ghi chú §1.2 (23 bit tính bằng công thức của `s01-02`; Huffman ≥ 1 bit mỗi ký tự theo định nghĩa từ mã, Bài 10); nhãn "lùi tới 6: 3 bit", "chép tới 4: 3 bit" nói nguồn của hai số 3; bỏ hai nhãn có $\ell$ chưa định nghĩa (báo cáo mạch 1 vòng 3).
- **Số đếm:** 29 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-03`. **Mục tiêu:** 2.

#### `lec11-s01-08` — Bài toán: nén ảnh có ngưỡng sai số

- **Mạch / bước:** mạch 1, bước 1 của bài toán ảnh (Định nghĩa 11.3) và dữ liệu của ví dụ `s01-09`.
- **Mục đích; việc của sinh viên:** phát biểu bài toán; nói vì sao ảnh được phép sai còn văn bản thì không; đọc bảng: số byte giảm khi $q$ tăng, sai số tăng.
- **Đầu vào; sản phẩm:** $R$, $E_{\mathrm{RMS}}$ (`s01-06`); bảng ba mức $q$, dùng ở `s01-09`.
- **Loại NT30:** bảng ba hàng.
- **Mặt trang:**
  - "**Đầu vào:** ảnh $m$ điểm; nhớ một dải 8 hàng."
  - "**Đầu ra:** $E_{\mathrm{RMS}}\le\varepsilon$, ít bit."
  - "Mắt bỏ qua lệch một hai mức."
  - bảng `Hệ số chất lượng $q$ (quality factor) | CHEETAH.GS: byte | RMS | CLOWN.GS: RMS`: 1 | $27\,809$ | $4{,}3$ | $3{,}7$ ; 2 | $18\,367$ | $6{,}9$ | $5{,}6$ ; 25 | $5\,094$ | $17{,}4$ | $14{,}1$
  - "$q$ lớn: làm tròn thô."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** hai ảnh CHEETAH.GS và CLOWN.GS, mỗi ảnh $320\times200$ điểm, được nén bằng chương trình DCT.C của Nelson và Gailly với tham số $q$; $q$ càng lớn nén càng mạnh. Biểu đồ tần suất (histogram) điểm ảnh gần phẳng nên mã thống kê ít lợi, nhưng mắt người không nhận ra vài điểm lệch một hai mức xám: đó là lý do đặc tả ảnh chỉ đòi sai số nhỏ. $q=1$: $3{,}48$ bit mỗi điểm; $q=25$: $0{,}64$ bit mỗi điểm. Từ $q=1$ tới $q=25$, số byte giảm khoảng $5{,}5$ lần, sai số tăng khoảng $4{,}0$ lần; không mức nào trả lại đúng ảnh gốc. Một dải 8 hàng là $2\,560$ điểm, $4\,\%$ ảnh; thời gian tỷ lệ với $m$. Bảng đủ tám $q$ của hai ảnh dùng ở mạch 5. $q$ là hệ số "chất lượng" nhưng $q$ lớn cho ảnh xấu hơn: bước làm tròn lớn dần theo $q$. Cùng một $q$, hai ảnh có sai số khác nhau: một $q$ chung phải đạt ngưỡng trên ảnh khó hơn, nên ảnh dễ tốn byte thừa. Nguồn: ghi chú §1 (danh mục ảnh), Đ 11.3, VD 11.2; Nelson và Gailly 1996, Hình 11.14.
- **Nguồn trong ghi chú:** §1.3, Định nghĩa 11.3, Ví dụ 11.2, Bài tập 11.1.
- **Quyết định:** thêm; vòng 1: câu "Mắt bỏ qua …" nêu lý do của đặc tả gần đúng (ghi chú §1, danh mục ảnh; báo cáo toàn bài, mục 1.1, báo cáo mạch 1); câu hỏi của mạch chuyển sang ví dụ `s01-09` theo thứ tự bài toán → ví dụ (báo cáo mạch 1); tên tiếng Anh của $q$ vào tiêu đề cột; vòng 2: dòng cuối nêu cơ chế của $q$ (làm tròn thô); bỏ "cho phép sai" vì dòng "Đầu ra:" đã nêu $E_{\mathrm{RMS}}\le\varepsilon$ (báo cáo mạch 1, `s01-08`); $m=64\,000$ ghi ở lời giải `s01-09`; vòng 3: cột RMS của CLOWN.GS (Ví dụ 11.2) cho thấy một $q$ chung phí bit; dòng cuối rút gọn vì bảng đã cho thấy byte giảm, RMS tăng (báo cáo mạch 1 vòng 3).
- **Số đếm:** 38 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-04`. **Mục tiêu:** 1.

#### `lec11-s01-09` — Ví dụ: tốc độ bit và sai số RMS trên CHEETAH.GS

- **Mạch / bước:** mạch 1, bước 2 (ví dụ tính tay của mạch, NT23) cho cả hai công thức của Định nghĩa 11.1; câu hỏi của mạch (NT33), lời giải hiện ở fragment (NT-DSFA-16 (c)).
- **Mục đích; việc của sinh viên:** chọn $q$ lớn nhất đạt ngưỡng trong bảng `s01-08`, tính tốc độ bit; trên một hàng 8 điểm ở $q=2$: lấy hiệu, bình phương, trung bình, khai căn; đọc kết luận về ngưỡng.
- **Đầu vào; sản phẩm:** công thức `s01-06`, bảng `s01-08`; $2{,}30$ bit mỗi điểm, $\sqrt{17}\approx4{,}12$.
- **Loại NT30:** bảng một hàng mỗi đại lượng, một phép tính mỗi dòng.
- **Mặt trang:**
  - "**Câu hỏi (theo Bài tập 11.1):** $\varepsilon=10$: trong bảng, $q$ lớn nhất và tốc độ bit?"
  - fragment: "**Lời giải:**" cùng công thức hiển thị $$q=2\ (6{,}9\le10):\quad R=\frac{\overbrace{8\cdot18\,367}^{(1)}}{\underbrace{320\cdot200}_{(2)\ m}}=\frac{146\,936}{64\,000}\approx2{,}30<8$$
  - bảng `Hàng 0 của khối $8\times8$, $q=2$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8`: gốc $x_i$ | 140 | 144 | 147 | 140 | 140 | 155 | 179 | 175 ; tái tạo $y_i$ | 142 | 143 | 155 | 141 | 133 | 154 | 179 | 179 ; hiệu | $-2$ | 1 | $-8$ | $-1$ | 7 | 1 | 0 | $-4$
  - fragment: $$\textstyle\sum_i(x_i-y_i)^2=4+1+64+1+49+1+0+16=136$$
  - fragment: $$E_{\mathrm{RMS}}=\sqrt{136/8}=\sqrt{17}\approx4{,}12$$
  - cùng fragment: "**Trực quan.** Lệch 8 mức góp 64 trong 136; hàng này trong ngưỡng."
- **Hình:** không (bảng). Cột điểm 3 (hiệu $-8$) viền đậm; số 64 trong dòng tổng viền đậm cùng kiểu.
- **Fragment:** bốn bước (NT-DSFA-16 (c), mạch mở đầu): (1) dòng "Lời giải:" cùng công thức $R$; (2) hàng "hiệu"; (3) dòng tổng 136; (4) dòng căn cùng "Trực quan.". Bảng gốc và tái tạo hiện từ đầu.
- **Ghi chú diễn giả:** câu hỏi: $q=25$ vượt ngưỡng ($17{,}4>10$), nên trong ba mức của bảng chỉ $q=1$ và $q=2$ đạt; $q=2$ lớn hơn, tốn $18\,367$ byte, tức $8\cdot18\,367$ bit cho $64\,000$ điểm. Phương án "$q=25$, ít byte nhất" bỏ qua ngưỡng. Hàng của bảng là hàng 0 của khối CHEETAH.GS ở mạch 4; hàng tái tạo do nén theo khối với $q=2$ sinh ra (Ví dụ 11.9). Bình phương làm điểm lệch lớn nặng hơn: một điểm lệch 8 góp 64, bảy điểm còn lại góp 72. Câu tự kiểm tra 1 của §1: cả khối lệch đều 2 mức và 4 điểm lệch 8 mức cùng cho RMS 2. Bài tập 11.1 làm cùng phép tính tốc độ bit cho $q=3,4,5$. Hàng này là hàng 0 của khối mẫu CHEETAH.GS mà mạch 4 sẽ nén; RMS của hàng là $4{,}12$, của cả ảnh ở $q=2$ là $6{,}9$; đặc tả đo trên cả ảnh. Gốc 8 bit mỗi điểm. (1) và (2) là hai thành phần của $R$ ở trang định nghĩa: bit dòng nén và số mẫu; $2{,}30$ bit mỗi điểm so với 8 bit mỗi điểm của ảnh gốc. Bảng chỉ có $q=1,2,25$; dò đủ tám $q$ (Ví dụ 11.11) thì CHEETAH.GS được $q=4$. Cả khối mẫu có RMS $4{,}21$. Nguồn: ghi chú ví dụ sau Đ 11.1, VD 11.2.
- **Nguồn trong ghi chú:** §1.1, ví dụ sau Định nghĩa 11.1; §1.3, Ví dụ 11.2, Bài tập 11.1.
- **Quyết định:** thêm; ví dụ tính tay duy nhất của mạch 1 (NT23); vòng 1: đặt sau hai bài toán, gộp câu hỏi tốc độ bit của mạch với ví dụ RMS (báo cáo mạch 1); câu hỏi đòi chọn $q$ theo ngưỡng trước khi tính (báo cáo toàn bài, mục 2.2); "Trực quan." nói kết luận về ngưỡng; vòng 2: câu hỏi ghi số Bài tập 11.1; lời giải có $m=64\,000$ trong công thức hiển thị; ô đầu bảng ghi "khối mẫu"; "Trực quan." nói "hàng này" để không hiểu thành cả ảnh; bốn fragment cho bốn bước tính; cột hiệu $-8$ và số 64 viền đậm (báo cáo mạch 1, `s01-09`; báo cáo toàn bài, mục 5.3); vòng 3: "trong bảng" và "theo Bài tập 11.1" khớp kết quả $q=4$ của mạch 5; $R$ trong công thức hiển thị có nhãn (1), (2) trùng định nghĩa, nguồn của $64\,000=320\cdot200$ và mốc 8 bit; tiêu đề bảng nêu khối và $q$ (báo cáo mạch 1 vòng 3).
- **Số đếm:** 38 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-02`. **Mục tiêu:** 1.

#### `lec11-s01-10` — Ứng dụng: nén chuỗi và nén ảnh trong định dạng thật

- **Mạch / bước:** mạch 1, bước 3 cho cả hai bài toán.
- **Mục đích; việc của sinh viên:** gắn mỗi thuật toán của bài với một hệ thống thật và vai trò của nó; đọc cột "Vai trò".
- **Loại NT30:** bảng so sánh.
- **Mặt trang:**
  - bảng `Hệ thống | Bài toán | Vai trò`: gzip, PNG, PDF | chuỗi | tham chiếu lùi, rồi Huffman ; GIF, `compress`, PDF | chuỗi | LZW: phát mã cụm từ điển ; JPEG, PDF | ảnh | làm tròn sau biến đổi khối $8\times8$ ; libjpeg-turbo | ảnh | thang 0–100 sinh bảng bước
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** DEFLATE nén bằng LZ77 rồi mã Huffman; tham chiếu lùi dài 3 tới 258 byte, cách tối đa $32\,768$ byte (RFC 1951, §2, §3.2.5). zlib, gzip, PNG chứa dữ liệu DEFLATE (RFC 1950, §2.2; RFC 1952, §2.3.1; PNG 1.2, Chương 5). PDF có bộ lọc `FlateDecode`, `LZWDecode` (ISO 32000-1, Bảng 6, §7.4.4) và `DCTDecode`, trong đó lượng tử hóa 64 hệ số của mỗi khối làm mất dữ liệu (§7.4.8). GIF dùng LZW (Library of Congress, fdd000133); chương trình `compress` của UNIX và chuẩn modem V.42bis cũng dùng LZW (Nelson và Gailly 1996, Chương 7, 9). JPEG là định dạng ảnh mất dữ liệu dựa trên biến đổi cosine rời rạc theo khối $8\times8$ (`jpeg.org`); `jpeg_set_quality` của libjpeg-turbo dựng bảng bước lượng tử từ thang 0–100 (`libjpeg.txt`). Thang chất lượng 0–100 của libjpeg-turbo ngược chiều $q$ của DCT.C: 100 là tốt nhất. Hệ số là trọng số của một mẫu cosine trong khối; bước là số chia trước khi làm tròn. Nguồn: ghi chú §1.2, §1.3.
- **Nguồn trong ghi chú:** §1.2 (danh sách ứng dụng chuỗi), §1.3 (danh sách ứng dụng ảnh).
- **Quyết định:** thêm; một bảng cho hai bài toán như Bài 13; vòng 1: cột "Vai trò" nêu việc thuật toán làm trong hệ thống (báo cáo mạch 1, `s01-10`; báo cáo toàn bài, lệch 2); tên bộ lọc PDF và zlib ở ghi chú diễn giả; mỗi ô ≤ 6 chữ (CELL6); vòng 2: ghi chú diễn giả nói thang 0–100 ngược chiều $q$ (báo cáo mạch 1, `s01-10`); vòng 3: hàng JPEG không dựa vào chữ "hệ số" trước trang bản đồ; bỏ "LZ77:" để giữ trần (báo cáo mạch 1 vòng 3).
- **Số đếm:** 40 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-03`, `-04`. **Mục tiêu:** 6.

#### `lec11-s01-11` — Mỗi bài toán: một thuật toán chính, hai cải tiến

- **Mạch / bước:** mạch 1, cầu sang mạch 2–5: bài toán nào dẫn tới thuật toán nào, vì sao (bài học rà Bài 03, 08, 09: tiêu chí "từ lý thuyết đến thuật toán" ở mạch mở đầu).
- **Mục đích; việc của sinh viên:** đọc bản đồ; nêu giới hạn mở mỗi cải tiến.
- **Loại NT30:** cấu trúc → hình.
- **Mặt trang:**
  - "Chuỗi: thay cụm đã gặp bằng một tham chiếu."
  - "Ảnh: đổi khối thành hệ số, làm tròn theo bước; hệ số nhỏ thành 0."
- **Hình:** `cau-truc-bai-11-slide.svg` (mục 5): cột "chuỗi": "LZ77: lùi, chép" → nhãn "lặp quá xa" → "LZ78: mã cụm + ký tự", dưới nút nhãn "mọi khoảng cách" → nhãn "ký tự kèm: tốn bit" → "LZW: chỉ mã", dưới nút nhãn "nạp sẵn mọi byte". Cột "ảnh": "theo khối" kèm lưới nhỏ "một lớn, nhiều nhỏ", dưới lưới nhãn "làm tròn: nhiều 0"; từ "theo khối" tỏa hai mũi tên: tới "nhân ma trận", ba nhãn "8 192 nhân", "mỗi khối", "64 điểm", và tới "chọn q từng ảnh", hai nhãn "q chung: phí bit", "dò mọi q". Mũi tên nét đứt từ cột chuỗi sang cột ảnh, nhãn "ảnh ít lặp đúng". Không nhãn "mạch k". Luận điểm của hình là hai dòng trên mặt trang.
- **Ghi chú diễn giả:** bài toán chuỗi có dư thừa là cụm lặp, nên thuật toán chính LZ77 thay cụm bằng tham chiếu lùi vào $W$ ký tự cuối; LZ78 nhớ cụm ở mọi khoảng cách; LZW bỏ ký tự thô của mỗi cặp. Bài toán ảnh cho phép sai số, và trên ảnh chụp năng lượng dồn vào vài hệ số DCT, nên thuật toán chính làm tròn hệ số theo bước lượng tử; nhân ma trận giảm phép nhân từ $8\,192$ xuống $1\,024$ mỗi khối; chọn $q$ riêng cho mỗi ảnh giảm số byte. Nguồn: ghi chú, đoạn mở đầu, hình cấu trúc chương ở §1.
- **Nguồn trong ghi chú:** §1, hình `note-cau-truc-chuong-11.svg`.
- **Quyết định:** thêm; trang không có ở `outline.md` §4.2 (mục 12), thay hình H2 (bảng byte–sai số dạng hình) vì bảng ở `s01-08` đã mang số; vòng 1: nút ghi cơ chế, nhãn mũi tên ghi giới hạn; hai cải tiến ảnh cùng xuất phát từ "theo khối"; cầu chuỗi–ảnh "khớp đúng ngắn" (báo cáo mạch 1, `s01-11`; báo cáo toàn bài, H1); vòng 2: nhãn mũi tên nói hạn chế bằng từ đã có ở mạch 1 ("lặp quá xa", "ký tự kèm: tốn bit", "8 192 nhân" "mỗi khối", "q chung: phí bit", "ảnh ít lặp đúng", "làm tròn: nhiều 0"), mỗi nhãn ≤ 5 âm tiết (báo cáo mạch 1, `s01-11`); vòng 3: nhãn cơ chế cho hai nút từ điển ("mọi khoảng cách", "nạp sẵn mọi byte"), mốc "64 điểm" cho 8 192 phép nhân, "dò mọi q" (báo cáo mạch 1 vòng 3).
- **Số đếm:** 24 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-02`. **Mục tiêu:** 2–5.

### Mạch 2 — Nén chuỗi có cụm lặp: nén cửa sổ trượt LZ77 (`#/2`, 13 trang, 24 phút)

Vòng đầy đủ của NT-DSFA-14 cho thuật toán chính của bài toán chuỗi: tính chất (`s02-01`) và chứng minh tính chất thứ ba (`s02-02`), ý tưởng và định nghĩa bộ ba (`s02-03`), listing mã hóa (`s02-04`) rồi chạy tay ▶ (`s02-05`), listing giải mã (`s02-06`) rồi chạy tay ▶ (`s02-07`), cài đặt (`s02-08`), tính đúng (`s02-09`), chi phí (`s02-10` thời gian, tốt nhất, xấu nhất; `s02-11` số bit, bộ nhớ), bài tập (`s02-12`). Giải mã là thuật toán phụ đi cùng mã hóa (`outline.md` §0).

#### `lec11-s02-00` — Nén chuỗi có cụm lặp: nén cửa sổ trượt LZ77 (trang tiêu đề mạch, điểm vào mạch 2)

- **Mặt trang:** "2." trong `span.strand-number`; `h2` "Nén chuỗi có cụm lặp: nén cửa sổ trượt LZ77"; `p.strand-keys` "tham chiếu lùi · chép tuần tự · bộ ba · tìm khớp dài nhất · điểm hòa vốn". Không có `p.strand-lead` (NT-DSFA-17).
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 85 âm tiết):** Ý cốt lõi: thay mỗi cụm vừa lặp bằng một bộ ba lùi, chép, viết; giải mã chép từng ký tự nên luôn đúng. mạch 1 để lại con số: mã Huffman trả 4 bit cho mỗi lần lặp của `aac`. LZ77 trả cho mỗi lần lặp một bộ ba cỡ cố định; mạch này chứng minh bộ giải mã dựng lại đúng chuỗi và đếm số phép so, số bit. Mạch 3 dùng giới hạn cửa sổ $W$ của nó.
- **Quyết định:** thêm; vòng 3: bỏ dòng dẫn, ý cốt lõi chuyển vào ghi chú diễn giả; dòng từ khóa liệt kê kiến thức của mạch bằng thuật ngữ của ghi chú, không số hay đối tượng của ví dụ (NT-DSFA-17, người dùng 2026-12-23). **Số đếm:** — (trang tiêu đề). **note-topic-id:** `lec-11-topic-05`. **Mục tiêu:** 2.

#### `lec11-s02-01` — Ba tính chất của bài toán chuỗi

- **Mạch / bước:** mạch 2, bước 4 (tính chất).
- **Mục đích; việc của sinh viên:** nêu ba tính chất, mỗi tính chất kèm một con số hay một lý do; nối mỗi tính chất với một dòng của listing ở `s02-04`, `s02-06`.
- **Đầu vào; sản phẩm:** Mệnh đề 10.2, số bit của bộ đếm (`s01-02`); ở `s02-04` chỉ đúng dòng *phát bộ ba*, ở `s02-06` dòng CHÉP-TUẦN-TỰ.
- **Loại NT30:** bảng hai cột.
- **Mặt trang:**
  - "**Nhắc lại:** mỗi `aac` tốn 4 bit Huffman."
  - bảng `Tính chất | Hệ quả`: chỉ nén dư thừa nhận ra | ở đây: cụm (phrase) lặp ; lệnh lùi $d\le W$, chép $\ell\le L$ | $W=6$, $L=4$: $\lceil\log_26\rceil+\lceil\log_25\rceil=6$ bit mọi $\ell$; Huffman tăng theo $\ell$ ; chép trên bản đang dựng | đúng cả khi $\ell>d$
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** tính chất 1 là Mệnh đề 10.2 đọc ngược: bộ nén khôi phục đúng chỉ rút ngắn chuỗi có dư thừa mà nó nhận ra, và dư thừa của Định nghĩa 11.2 là cụm lặp. Tính chất 2: $d\in\{1,\ldots,W\}$ cần $\lceil\log_2W\rceil$ bit, $\ell\in\{0,\ldots,L\}$ cần $\lceil\log_2(L+1)\rceil$ bit (Bài 08, Mục 1.3), không phụ thuộc $\ell$; 4 ký tự thô tốn 32 bit. Tính chất 3: khi $\ell>d$, một phần đoạn nguồn chưa có lúc bắt đầu chép, nên cần chứng minh. Nguồn: ghi chú §2.1.
- **Nguồn trong ghi chú:** §2.1, ba gạch đầu dòng.
- **Quyết định:** thêm; không câu dẫn sang trang sau (VP16): trang `s02-02` mở bằng giả thiết của bổ đề; vòng 1: dòng "Nhắc lại:" nối với mạch 1 và đặt $W$, $L$ trước con số $3+3$ bit; ô "cỡ cố định" so với $4\cdot8$ bit thô (báo cáo mạch 2, mục 4; báo cáo toàn bài, lệch 3); vòng 2: ô hệ quả của tính chất 2 ghi nguồn của 6 bit (bộ đếm, `s01-02`) và so với Huffman tăng theo $\ell$, bỏ "thay $4\cdot8$"; $W$, $L$ chuyển từ dòng "Nhắc lại:" vào ô; ô hệ quả của tính chất 1 thêm "ở đây:" ("chỉ" không thêm vì ô quá 6 chữ, CELL6) (báo cáo mạch 2, mục 5; báo cáo toàn bài, mục 5.3); vòng 3: ô tính chất 1 có nội dung của Mệnh đề 10.2: chỉ rút ngắn được dạng dư thừa bộ nén nhận ra (báo cáo mạch 2 vòng 3).
- **Số đếm:** 39 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-05`. **Mục tiêu:** 2.

#### `lec11-s02-02` — Ý tưởng chứng minh: chép tuần tự

- **Mạch / bước:** mạch 2, bước 4 (chứng minh tính chất thứ ba, Bổ đề 11.4).
- **Mục đích; việc của sinh viên:** đọc phát biểu; theo ba bước quy nạp; chỉ ra bước nào dùng $d\ge1$ và bước nào dùng $d\le p$.
- **Đầu vào; sản phẩm:** quy nạp (CTDL); câu tự kiểm tra 1 của §2 ($d=0$ đọc chính ô $y_{p+1}$).
- **Loại NT30:** bảng bước–lý do cộng hình hai hàng (chép từng ký tự, chép khối).
- **Mặt trang:**
  - "**Ký hiệu:** $y$ bản đang dựng, $p$ ký tự; lùi $d$, chép $\ell$."
  - "**Giả thiết:**" cùng công thức hiển thị $$x_{p+j}=x_{p+j-d}\ \ (1\le j\le\ell),\qquad 1\le d\le p,\qquad y[1..p]=x[1..p]$$
  - "**Bổ đề.** Gán $y_{p+j}\leftarrow y_{p+j-d}$ theo $j$ tăng cho $y[1..p+\ell]=x[1..p+\ell]$, kể cả khi $\ell>d$."
  - bảng `Quy nạp: $y[1..p+j]=x[1..p+j]$ | Lý do`: cơ sở, $j=0$ | giả thiết ; nguồn đã được ghi | $d\ge1$: nguồn trước $p+j$; $d\le p$: từ ô 1 ; ký tự chép đúng | $y_{p+j}$ nhận $x_{p+j-d}$, bằng $x_{p+j}$
- **Hình:** `lz77-chep-chong-slide.svg` (mục 5): hai hàng 8 ô sau `aac`, nhãn "lùi 3, chép 4" (ô 8 để trống; định nghĩa bộ ba ở `s02-03`). Hàng trên "từng ký tự": bốn mũi tên "y4 ← y1" … "y7 ← y4", mũi tên thứ tư viền đậm, nhãn "nguồn vừa ghi"; kết quả `aacaaca`. Hàng dưới "chép khối": ngoặc đọc cùng lúc ô 1–4 khi ô 4 còn trống, ô 7 ghi "?", nhãn "nguồn chưa có". Luận điểm của hình là phát biểu bổ đề ("theo $j$ tăng", "kể cả khi $\ell>d$").
- **Ghi chú diễn giả:** vị trí nguồn $p+j-d$ thỏa $p+j-d\le p+j-1$ vì $d\ge1$, và $p+j-d\ge j\ge1$ vì $d\le p$; theo giả thiết quy nạp, ô nguồn đã được ghi đúng. Phép gán thứ $j$ cho $y_{p+j}=x_{p+j-d}=x_{p+j}$. Nhầm lẫn thường gặp: cho rằng lệnh chép chỉ hợp lệ khi $\ell\le d$; bổ đề không cần điều kiện đó, nhưng cần chép theo $j$ tăng. Với $d=0$, phép gán đọc chính ô chưa ghi. Giả thiết quy nạp: sau $j$ phép gán, $y[1..p+j]=x[1..p+j]$. Nguồn: ghi chú Bổ đề 11.4 và chứng minh.
- **Nguồn trong ghi chú:** §2.1, Bổ đề 11.4, ví dụ và nhầm lẫn sau chứng minh.
- **Quyết định:** thêm; tiêu đề "Ý tưởng chứng minh: …" (trần 50); ba nhãn bước trùng ghi chú (GC29); dòng "Ký hiệu:" định nghĩa $y$, $p$, $d$, $\ell$ trước lần dùng đầu (cổng, mục 15); câu quy nạp vào tiêu đề cột của bảng; vòng 1: hình chép tuần tự so với chép khối gắn ba bước quy nạp với một trường hợp cụ thể (báo cáo mạch 2, mục 3); trần 50 giữ khi có hình (NT-DSFA-16 (c)); nhãn ≤ 5 âm tiết; vòng 2: thứ tự "Ký hiệu:", "Giả thiết:" cùng công thức, rồi "Bổ đề."; tiêu đề cột bảng nêu khẳng định quy nạp; hình gọi "lùi 3, chép 4" thay "bộ ba", vì bộ ba định nghĩa ở trang sau (báo cáo mạch 2, mục 4).
- **Số đếm:** 50 (mô phỏng `deck_lint`; trần 50). **note-topic-id:** `lec-11-topic-05`. **Mục tiêu:** 2.

#### `lec11-s02-03` — Thay cụm vừa lặp bằng lệnh lùi $d$, chép $\ell$, viết $c$

- **Mạch / bước:** mạch 2, bước 5 (ý tưởng) và định nghĩa bộ ba (Định nghĩa 11.5).
- **Mục đích; việc của sinh viên:** đọc trên hình con trỏ, lịch sử, vùng nhìn trước; kiểm $(3,4,\mathrm b)$ hợp lệ tại $p=3$.
- **Đầu vào; sản phẩm:** tính chất 2, 3 (`s02-01`, `s02-02`); kiểm được ba điều kiện của bộ ba.
- **Loại NT30:** dãy có con trỏ, mũi tên lùi → hình; điều kiện ở công thức hiển thị.
- **Mặt trang:**
  - "Cửa sổ trượt (sliding window): lịch sử $\le W$ ký tự cuối, vùng nhìn trước $\le L$."
  - "Bộ ba (token) $(\tA{d},\tB{\ell},\tC{c})$ hợp lệ khi:"
  - $$\ell\ge1:\ \ 1\le d\le\min(W,p),\quad x_{p+j}=x_{p+j-d}\ \ (1\le j\le\ell)$$
  - $$\ell=0:\ d=0;\qquad \ell\le\min(L,\,n-p-1),\qquad c=x_{p+\ell+1}$$
  - "$c$ giữ con trỏ luôn tiến."
- **Hình:** `lz77-cua-so-slide.svg` (mục 5): 15 ô, "p = 3", ngoặc "lịch sử" ô 1–3 kèm "≤ 6 ô", ngoặc "nhìn trước" ô 4–7 kèm "L = 4"; mũi tên `term-a` "d = 3", ngoặc `term-b` "ℓ = 4", ô 8 `term-c` "c = b"; nhãn "ô 7 ← ô 4". Phi ví dụ: cung lùi nét đứt xám từ ô 3 về ngoài dải ("ô 0"), nhãn "p = 2, d = 3", "nguồn x₀: sai", "(3, 4, a) không hợp lệ". Luận điểm của hình là dòng bộ ba trên mặt trang.
- **Ghi chú diễn giả:** lịch sử (search buffer) là $x[\max(1,p-W+1)..p]$, vùng nhìn trước (look-ahead buffer) là $x[p+1..\min(p+L,n)]$; $p$ là con trỏ (cursor). Bộ ba $(3,4,\mathrm b)$ tại $p=3$: $3+4+1=8\le15$; $1\le3\le\min(6,3)$; $x[4..7]=x[1..4]=$ `aaca`; $x_8=\mathrm b$. Ô 4 vừa là nguồn vừa nằm trong đoạn đang mã. Khi $\ell=0$ thì $d=0$; điều kiện $p+\ell+1\le n$ giữ cho bộ ba cuối có ký tự kế thật, nên không cần `EOS`. Ký tự $c$ đi kèm để bộ mã hóa luôn tiến, kể cả khi ký tự kế chưa từng xuất hiện. Phi ví dụ: $(3,4,\mathrm a)$ tại $p=2$ thỏa điều kiện đầu và cuối ($x_7=\mathrm a$) nhưng vi phạm $d\le p$, vì ô nguồn đầu tiên là $x_0$. Nguồn: ghi chú Đ 11.5, ví dụ, phi ví dụ.
- **Nguồn trong ghi chú:** §2.2, Định nghĩa 11.5, hình `note-lz77-cua-so.svg`.
- **Quyết định:** thêm; ý tưởng (bước 5) nằm ở tiêu đề dạng câu (13 âm tiết ≤ 16); vòng 1: đủ điều kiện của Định nghĩa 11.5 ở hai công thức hiển thị (gồm $\ell=0\Rightarrow d=0$, khớp với bộ ba $(0,0,\mathrm a)$ ở `s02-05`); quy tắc tham lam và vai trò của $c$ lên mặt trang; nhãn hình "≤ 6 ô", "ô 7 ← ô 4" (báo cáo mạch 2, mục 2; báo cáo toàn bài, mục 1.2); vòng 2: dòng đầu định nghĩa cả lịch sử và vùng nhìn trước, gốc của $W+L+1$ ở `s02-11`; "cả với ký tự mới" bỏ vì lớp 1 của `s02-05`, bộ ba $(0,0,\mathrm a)$, cho thấy ý đó (báo cáo mạch 2, mục 7); vòng 3: dòng bộ ba thành định nghĩa "hợp lệ khi" cho Định lý 11.8; quy tắc khớp dài nhất chỉ còn ở dòng "Tham lam" của listing; hình thêm phi ví dụ $(3,4,\mathrm a)$ tại $p=2$ (báo cáo mạch 2 vòng 3).
- **Số đếm:** 28 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-06`. **Mục tiêu:** 2.

#### `lec11-s02-04` — Thuật toán: mã hóa LZ77

- **Mạch / bước:** mạch 2, bước 6 (listing mã hóa).
- **Mục đích; việc của sinh viên:** đọc đủ bước; chỉ ra dòng chọn khoảng lùi (quy tắc tham lam) và dòng chừa ký tự kế.
- **Đầu vào; sản phẩm:** Định nghĩa 11.5; chạy được ba nhãn *tìm khớp*, *phát bộ ba*, *tiến con trỏ* ở `s02-05`.
- **Loại NT30:** listing một cột, hai thủ tục xếp chồng (6 + 8 = 14 dòng; dòng dài tới 46 ký tự không vừa cột hẹp).
- **Mặt trang:**
  - "Tham lam (greedy): khớp dài nhất, hòa thì $d$ nhỏ."
  - "**Đầu vào:** $x$, $n=\lvert x\rvert$, $W$, $L$."
  - "**Đầu ra:** dãy bộ ba."

```
MÃ-HÓA-LZ77(x, W, L)
  p ← 0
  trong khi p < n:
    (d, ℓ) ← TÌM-KHỚP-DÀI-NHẤT(x, p, W, L)  ▷ tìm khớp
    phát (d, ℓ, x[p+ℓ+1])  ▷ phát bộ ba
    p ← p + ℓ + 1  ▷ tiến con trỏ
```

```
TÌM-KHỚP-DÀI-NHẤT(x, p, W, L)
  g ← min(L, n − p − 1); d* ← 0; ℓ* ← 0
  với d = 1, …, min(W, p):
    ℓ ← 0
    trong khi ℓ < g và x[p+ℓ+1] = x[p+ℓ+1−d]:
      ℓ ← ℓ + 1
    nếu ℓ > ℓ*: (d*, ℓ*) ← (d, ℓ)
  trả (d*, ℓ*)
```

  - "$g$ chừa chỗ ký tự kế; không khớp: $d^*=0$."

- **Hình:** không (listing).
- **Ghi chú diễn giả:** mỗi lượt tăng $p$ ít nhất 1 và giữ $p\le n$ vì $\ell\le n-p-1$, nên vòng lặp dừng sau không quá $n$ lượt. Với $p=0$, TÌM-KHỚP-DÀI-NHẤT không thử khoảng lùi nào và trả $(0,0)$, nên bộ ba đầu là $(0,0,x_1)$. Gần cuối chuỗi $g=n-p-1$ chừa lại ký tự kế. So sánh chặt "ℓ > ℓ*" giữ $d$ nhỏ nhất khi hòa. Bộ giải mã chỉ đọc $d$ đã phát nên không cần biết quy tắc chọn. Hai phía dùng chung $W$; dòng bộ ba được đóng khung (Nhận xét 10.4). Khi nhiều $d$ cho cùng độ dài, bộ mã hóa giữ $d$ nhỏ nhất (phép so $>$). Nguồn: ghi chú Thuật toán 11.6.
- **Nguồn trong ghi chú:** §2.2, Thuật toán 11.6 và câu trước.
- **Quyết định:** thêm; vòng 1: dòng ngoài `<pre>` nói vì sao $g=\min(L,n-p-1)$ và vì sao bộ ba đầu là $(0,0,x_1)$; $n$ ở dòng "Đầu vào:" (báo cáo mạch 2, mục 7).
- **Số đếm:** 30 (mô phỏng `deck_lint`; trần 40; `<pre>` không tính). **note-topic-id:** `lec-11-topic-06`. **Mục tiêu:** 2.

#### `lec11-s02-05` — Ví dụ: mã hóa chuỗi `aacaacabcabaaac` ▶

- **Mạch / bước:** mạch 2, bước 6 (chạy tay ngay sau listing; ví dụ tính tay của mạch, NT23); câu hỏi của mạch (NT33) là số phép so của lượt 3.
- **Mục đích; việc của sinh viên:** chạy ba lượt; đếm phép so của mỗi lượt trước khi hàng hiện; thấy $\ell=4>d=3$.
- **Đầu vào; sản phẩm:** listing `s02-04`; ba bộ ba $(0,0,\mathrm a)$, $(1,1,\mathrm c)$, $(3,4,\mathrm b)$.
- **Loại NT30:** vết → bảng một hàng mỗi lượt cộng hình lớp.
- **Mặt trang:**
  - "$x=$ `aacaacabcabaaac`, $W=6$, $L=4$."
  - bảng `Lượt | $p$ | *tìm khớp* | *phát bộ ba* | Phép so | Cận $\min(W,p)(\ell+1)$`: 1 | 0 | — | $(\tA{0},\tB{0},\tC{\mathrm a})$ | 0 | $0$ ; 2 | 1 | $d=1$: $\ell=1$ | $(\tA{1},\tB{1},\tC{\mathrm c})$ | 2 | $1\cdot2$ ; 3 | 3 | $d=1,2,3$: $\ell=0,1,4$ | $(\tA{3},\tB{4},\tC{\mathrm b})$ | $1+2+4$ | $3\cdot5$
  - "**Câu hỏi:** tại $p=3$, thử $d=1,2,3$ tốn mấy phép so?"
  - "**Lời giải:** $1+2+4=7$; $\ell=4$ vượt $d$."
- **Hình:** `lz77-ma-hoa-run-0..4.svg` (mục 5): dải ký tự và thang cửa sổ. Lớp 0: dải 15 ô `aacaacabcabaaac`, đánh số 1–15. Mỗi lớp $k=1..4$ thêm một hàng mảnh dưới dải, nhãn đầu hàng "p = 0", "p = 1", "p = 3", "p = 8"; trên hàng: thanh nền "lịch sử" phủ cột $\max(1,p-W+1)..p$, thanh viền "nhìn trước" phủ $L$ cột sau con trỏ, vạch dọc ở con trỏ; các hàng xếp từ trên xuống nên cửa sổ dịch sang phải qua bốn hàng, không lớp nào tô chồng lên dải. Cung lùi vẽ trên dải, chỉ ở lớp của lượt mình. Lớp 1 "(0, 0, a)". Lớp 2 cung "d = 1", dưới cung hai dấu "a = a ✓", "c ≠ a ✗", nhãn "2 phép so", rồi "(1, 1, c)". Lớp 3 ba cung lùi mờ, mỗi cung hai nhãn tách: "ℓ = 0" và "1 phép so"; "ℓ = 1" và "2 phép so"; "ℓ = 4" và "chạm g, không hỏng"; cung $d=3$ viền đậm, "(3, 4, b)", ô 4 "nguồn chồng"; cạnh cung $d=2$ nhãn "(2, 1, a) cũng hợp lệ". Lớp 4 (*tiến con trỏ*): hàng "p = 8" có thanh lịch sử cột 3–8, nhãn "6 ô = W", hai ô gạch chéo cột 1–2, nhãn "ra khỏi cửa sổ", thanh nhìn trước cột 9–12, nhãn "L = 4", "thử d = 1..6". Mọi nhãn ≤ 5 âm tiết. Bố cục: bảng bên trái, hình bên phải.
- **Fragment:** bốn bước; bước $k\le3$ hiện hàng lượt $k$ của bảng và lớp $k$ của hình; câu hỏi đứng sẵn, dòng "Lời giải:" hiện cùng bước 3; bước 4 chỉ hiện lớp 4 (*tiến con trỏ* tới $p=8$, cửa sổ trượt). Tên bước theo nhãn *tìm khớp*, *phát bộ ba*, *tiến con trỏ*.
- **Ghi chú diễn giả:** lượt 2: $g=4$; $x_2=x_1=\mathrm a$, rồi $x_3=\mathrm c\ne x_2$: hai phép so, $\ell=1$, bộ ba $(1,1,x_3)$, $p=3$. Lượt 3, $g=4$: $d=1$ hỏng ngay ($x_4=\mathrm a\ne x_3=\mathrm c$), một phép so; $d=2$ khớp một ký tự rồi hỏng, hai phép so; $d=3$ khớp $x_4=x_1$, $x_5=x_2$, $x_6=x_3$, $x_7=x_4$ và dừng vì $\ell=g$, bốn phép so, không có phép so hỏng. Mỗi khoảng lùi tốn $\ell(d)+1$ phép so, trừ khi chạm $g$. Phương án "$d=3$ chỉ chép 3 ký tự vì $\ell\le d$" là nhầm lẫn đã nêu ở Bổ đề 11.4: nguồn chồng lên đích. Ba bộ ba mô tả $1+2+5=8$ ký tự; bộ ba thứ ba tốn cùng số bit như bộ ba đầu nhưng mô tả năm ký tự. Cả chuỗi cho năm bộ ba, 29 phép so; hai bộ ba cuối là Bài tập 11.8 (trên lớp). Cột "Cận" là $\min(W,p)(\ell+1)$ phép so: hàng 2 đạt đúng cận, hàng 3 dưới cận vì $d=3$ chạm $g=4$ mà không có phép so hỏng. Tại $p=8$ lịch sử đã đủ $W=6$ ô, ô 1–2 ra khỏi cửa sổ, nên $\min(W,p)$ bị $W$ chặn; hai lượt còn lại là Bài tập 11.8. Nguồn: ghi chú VD 11.3, Mệnh đề 11.9.
- **Nguồn trong ghi chú:** §2.2, Ví dụ 11.3.
- **Quyết định:** thêm; câu hỏi khác `outline.md` §4.2 (mục 12): câu cũ $(2,9,\mathrm e)$ là Bài tập 11.7 của recitation; vòng 1: câu hỏi đổi sang số phép so của lượt 3, vì hình `s02-03` đã vẽ $(3,4,\mathrm b)$ tại $p=3$ (báo cáo mạch 2, "câu hỏi lộ lời giải"); cột "Phép so" nối với cận ở `s02-10`; hình tô "lịch sử", "nhìn trước" ở mỗi lớp; không chạy lượt 4–5 vì đó là Bài tập 11.8 trên lớp (mục 17); vòng 2: thêm cột "Cận" và bước 4 *tiến con trỏ* tới $p=8$ để cửa sổ trượt và nhánh $\min(W,p)=W$ hiện ra; nhãn lớp 3 tách độ khớp và số phép so, có "chạm g, không hỏng"; bộ ba tô `\tA`, `\tB`, `\tC` (NT32); hai lượt cuối vẫn để cho Bài tập 11.8 (báo cáo mạch 2, mục 1, 7); vòng 3: hình thành dải cộng thang cửa sổ, các lớp không tô chồng nhau ở trạng thái cuối; lớp 2 là mẫu đếm phép so; nhãn $(2,1,\mathrm a)$ hợp lệ mà không tham lam; tiêu đề cột cận có công thức (báo cáo mạch 2 vòng 3).
- **Số đếm:** 29 (mô phỏng `deck_lint`; trần 30, khi mọi fragment đã hiện). **note-topic-id:** `lec-11-topic-06`. **Mục tiêu:** 2.

#### `lec11-s02-06` — Thuật toán: giải mã LZ77

- **Mạch / bước:** mạch 2, bước 6 (listing giải mã, thuật toán phụ).
- **Mục đích; việc của sinh viên:** thấy bộ giải mã không so khớp; chỉ ra dòng chép theo $j$ tăng.
- **Đầu vào; sản phẩm:** Bổ đề 11.4; chạy được *chép*, *ghi ký tự kế* ở `s02-07`.
- **Loại NT30:** listing một cột, hai thủ tục xếp chồng (6 + 5 = 11 dòng; dòng kiểm hỏng dài 48 ký tự).
- **Mặt trang:**
  - "Bộ giải mã không so khớp: chép, rồi viết ký tự kế."
  - "**Đầu vào:** dãy bộ ba."
  - "**Đầu ra:** chuỗi $y$."

```
GIẢI-MÃ-LZ77((dₜ, ℓₜ, cₜ), t = 1..τ)
  y ← chuỗi rỗng
  với t = 1, …, τ:
    CHÉP-TUẦN-TỰ(y, dₜ, ℓₜ)  ▷ chép
    nối cₜ vào cuối y  ▷ ghi ký tự kế
  trả y
```

```
CHÉP-TUẦN-TỰ(y, d, ℓ)
  p ← |y|
  nếu ℓ ≥ 1 và (d < 1 hoặc d > p): báo dòng hỏng
  với j = 1, …, ℓ theo thứ tự tăng:
    y[p+j] ← y[p+j−d]
```

- **Hình:** không (listing).
- **Ghi chú diễn giả:** bộ ba có $\ell_t=0$ chỉ ghi $c_t$. Khi $\ell_t>d_t$, các vị trí nguồn $p+j-d_t$ với $j>d_t$ là các ô vừa ghi trong cùng lần gọi CHÉP-TUẦN-TỰ. Dừng sau đúng $\tau$ lượt hoặc khi gặp bộ ba hỏng; dòng bộ ba được đóng khung và không hỏng trên đường truyền. Chi phí: $\sum_t\ell_t$ phép ghi khi chép và $\tau$ phép ghi ký tự kế. Nguồn: ghi chú Thuật toán 11.7.
- **Nguồn trong ghi chú:** §2.2, Thuật toán 11.7.
- **Quyết định:** thêm.
- **Số đếm:** 21 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-06`. **Mục tiêu:** 2.

#### `lec11-s02-07` — Ví dụ: giải mã ba bộ ba đầu của chuỗi mẫu ▶

- **Mạch / bước:** mạch 2, bước 6 (chạy tay giải mã ngay sau listing).
- **Mục đích; việc của sinh viên:** ghi bốn phép gán; chỉ ra phép gán đọc ô vừa ghi.
- **Đầu vào; sản phẩm:** Bổ đề 11.4 (`s02-02`), bộ ba của `s02-05`; `aacaacab` $=x[1..8]$.
- **Loại NT30:** trạng thái mảng đổi theo bước → hình lớp.
- **Mặt trang:**
  - "Dãy $(\tA{0},\tB{0},\tC{\mathrm a})$, $(\tA{1},\tB{1},\tC{\mathrm c})$, $(\tA{3},\tB{4},\tC{\mathrm b})$ của trang mã hóa."
  - "*chép:* $y_{3+j}\leftarrow y_j$, $j=1,\ldots,4$; phép $j=4$ đọc ô vừa ghi."
  - "*ghi ký tự kế:* $y=$ `aacaacab` $=x[1..8]$."
- **Hình:** `lz77-chep-run-0..7.svg` (mục 5): lớp 0 tám ô trống; lớp 1 "ℓ = 0: chỉ ghi a", ô 1 là a; lớp 2 nhãn "kiểm 1 ≤ d ≤ p", nhãn kiểm "1 ≤ 1 ≤ 1", "y2 ← y1"; lớp 3 ô 3 là c; lớp 4 nhãn kiểm "1 ≤ 3 ≤ 3", "y4 ← y1"; lớp 5 "y5 ← y2", "y6 ← y3"; lớp 6 "y7 ← y4", ô 4 viền đậm, nhãn "vừa ghi"; lớp 7 ô 8 là b, nhãn "= x[1..8]". Mọi nhãn ≤ 5 âm tiết.
- **Fragment:** bảy bước, mỗi bước một lớp hình, phần vừa ghi viền đậm: bộ ba 1 (nhánh $\ell=0$); bộ ba 2 (dòng kiểm hỏng, *chép*, *ghi ký tự kế*); bộ ba 3 (dòng kiểm, bốn phép *chép* trong ba bước, *ghi ký tự kế*).
- **Ghi chú diễn giả:** CHÉP-TUẦN-TỰ($y$, 3, 4) có $1\le d=3\le p=3$ nên không báo hỏng. Bốn phép gán $y_4\leftarrow y_1$, $y_5\leftarrow y_2$, $y_6\leftarrow y_3$, $y_7\leftarrow y_4$ cho `aacaaca`; phép cuối đọc $y_4$, ô vừa ghi ở phép đầu: đó là bước "nguồn đã được ghi" của Bổ đề 11.4. Một lệnh chép khối đọc cả ô nguồn $y_4$ trước khi ghi nó, nên sai. Gọi `ma_hoa_lz77` rồi `giai_ma_lz77` của gói mã trả lại đúng chuỗi. Nguồn: ghi chú VD 11.4, hình chép chồng lấn.
- **Nguồn trong ghi chú:** §2.2, Ví dụ 11.4, hình `note-lz77-chep-chong-lan.svg`.
- **Quyết định:** thêm; vòng 2: chạy GIẢI-MÃ-LZ77 trên cả ba bộ ba của `s02-05`, nên nhánh $\ell=0$ và dòng kiểm hỏng của listing đều được chạy, khép vòng mã hóa → giải mã trên cùng dữ liệu; bộ ba tô `\tA`, `\tB`, `\tC` (báo cáo mạch 2, mục 6, 7); vòng 3: nhãn "kiểm 1 ≤ d ≤ p" nói dãy số kiểm điều kiện nào (báo cáo mạch 2 vòng 3).
- **Số đếm:** 24 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-06`. **Mục tiêu:** 2.

#### `lec11-s02-08` — Cài đặt LZ77: điểm cần lưu ý

- **Mạch / bước:** mạch 2, bước 7 (cài đặt; không mã trên mặt trang, NT-DSFA-16 (e)).
- **Mục đích; việc của sinh viên:** nêu bốn chỗ dễ sai khi cài; đối chiếu với `lz77.py`.
- **Đầu vào; sản phẩm:** listing `s02-04`, `s02-06`; bốn điểm, kiểm bằng `check_practice.py`.
- **Loại NT30:** danh sách bốn mục.
- **Mặt trang:**
  - "Chỉ số từ 0: $x_{p+1}$ là `x[p]`."
  - "Chép từng ký tự; chép khối sai khi $\ell>d$."
  - "Dùng $>$: hòa giữ $d$ nhỏ nhất."
  - "DEFLATE băm 3 ký tự, có thể sót khớp dài nhất; tham chiếu hợp lệ."
- **Hình:** không.
- **Ghi chú diễn giả:** bốn hàm của `materials/lec-11/code/lz77.py`: `tim_khop_dai_nhat`, `ma_hoa_lz77`, `chep_tuan_tu`, `giai_ma_lz77`, cùng tên với thủ tục của listing. `chep_tuan_tu` nối từng ký tự vào cuối danh sách, theo thứ tự mà Bổ đề 11.4 yêu cầu; gói có hàm `chep_khoi` để thấy chép khối cho kết quả sai trên $(2,9,\mathrm e)$. Bộ nén DEFLATE thay bước *tìm khớp* bằng bảng băm chuỗi (chained hash table) khóa 3 byte và cắt danh sách dài; có thể bỏ sót khớp dài nhất nhưng mỗi tham chiếu vẫn hợp lệ, nên Định lý 11.8(b) vẫn áp dụng (RFC 1951, §4). LZSS ghi mỗi đơn vị bằng 1 bit cờ rồi một ký tự rời hay một cặp (khoảng lùi, độ dài) (Nelson và Gailly 1996, Chương 8); Bài tập 11.9. DEFLATE chỉ thử các vị trí có cùng mã băm của 3 ký tự kế. Nguồn: ghi chú §2.3, Nhận xét 11.10.
- **Nguồn trong ghi chú:** §2.3; Nhận xét 11.10.
- **Quyết định:** thêm; Nhận xét "Trong thực hành" của Mục 2 lên một dòng (dòng 4); vòng 1: dòng DEFLATE nói nó làm gì và vì sao bộ giải mã vẫn đúng (báo cáo mạch 2, mục 7); vòng 2: dòng DEFLATE nêu cái giá "có thể sót khớp dài nhất"; "chỉ thử vị trí cùng mã" xuống ghi chú diễn giả (báo cáo mạch 2, mục 7).
- **Số đếm:** 38 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-07`. **Mục tiêu:** 2.

#### `lec11-s02-09` — Tính đúng: LZ77

- **Mạch / bước:** mạch 2, bước 8 (bất biến, Định lý 11.8).
- **Mục đích; việc của sinh viên:** đọc hai bất biến; chỉ ra bước listing giữ mỗi bất biến.
- **Đầu vào; sản phẩm:** Bổ đề 11.4, Định nghĩa 11.5; giải thích vì sao bộ mã hóa không tham lam cũng dùng được cùng bộ giải mã.
- **Loại NT30:** bảng khởi tạo–duy trì–kết thúc.
- **Mặt trang:**
  - "**Định lý.** MÃ-HÓA-LZ77 chỉ phát bộ ba hợp lệ; mọi dãy hợp lệ, tham lam hay không, giải đúng $x$."
  - bảng `Bất biến | Khởi tạo | Duy trì | Kết thúc`: MÃ-HÓA-LZ77: bộ ba hợp lệ phủ $x[1..p]$ | $p=0$ | thử $d\le\min(W,p)$, $\ell\le g$; tăng $\ell$ chỉ khi khớp | $p=n$ ; GIẢI-MÃ-LZ77: trước bộ ba $t$, $y=x[1..p]$ | $y$ rỗng | Bổ đề chép tuần tự, nối $c_t$ | $y=x$
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** bất biến mã hóa: trước mỗi lượt, các bộ ba đã phát hợp lệ tại $p_1,\ldots$ và nối tiếp mô tả $x[1..p]$; TÌM-KHỚP-DÀI-NHẤT giữ $\ell\le g=\min(L,n-p-1)$, nên bộ ba thỏa ba điều kiện của Định nghĩa 11.5; vòng dừng khi $p=n$. Bất biến giải mã: trước lượt $t$, $y=x[1..p_t]$; nếu $\ell_t\ge1$, bộ ba hợp lệ cho $1\le d_t\le p_t$ nên CHÉP-TUẦN-TỰ không báo hỏng, và Bổ đề 11.4 cho $y=x[1..p_t+\ell_t]$; *ghi ký tự kế* nối $c_t=x_{p_t+\ell_t+1}$. Phần giải mã chỉ dùng tính hợp lệ của từng bộ ba, nên mọi bộ mã hóa phát bộ ba hợp lệ, kể cả bộ không tham lam, dùng được cùng bộ giải mã. Nguồn: ghi chú Định lý 11.8 và chứng minh.
- **Nguồn trong ghi chú:** §2.4, Định lý 11.8.
- **Quyết định:** thêm; tiêu đề "Tính đúng: …" (trần 50); vòng 1: ô "Duy trì" của mã hóa nêu hai điều kiện TÌM-KHỚP-DÀI-NHẤT giữ; định lý nói rõ bộ không tham lam cũng giải đúng (báo cáo mạch 2, mục 7); vòng 2: ô "Duy trì" của mã hóa thêm "tăng $\ell$ khi khớp" (báo cáo mạch 2, mục 7); vòng 3: "chỉ khi khớp" là nội dung của bất biến (báo cáo mạch 2 vòng 3).
- **Số đếm:** 50 (mô phỏng `deck_lint`; trần 50). **note-topic-id:** `lec-11-topic-08`. **Mục tiêu:** 2.

#### `lec11-s02-10` — Chi phí: LZ77, phép so và phép ghi

- **Mạch / bước:** mạch 2, bước 8 (chi phí, Mệnh đề 11.9(a)–(d)).
- **Mục đích; việc của sinh viên:** đọc bảng tốt nhất, xấu nhất, chuỗi mẫu; nói vì sao mỗi khoảng lùi tốn tối đa $\ell_t+1$ phép so và vì sao tổng là $nW$.
- **Đầu vào; sản phẩm:** listing; tính $nW=90$ và so với 29 phép so đếm được.
- **Loại NT30:** bảng chi phí.
- **Mặt trang:**
  - "**Mô hình:** phép so, phép ghi."
  - bảng `Đại lượng | Tốt nhất | Xấu nhất | Mẫu, 8 ký tự`: $\tau$ | $x=\mathrm a^n$: $1+\lceil(n-1)/(L+1)\rceil$ | không lặp: $n$, dài hơn gốc | $3=1+\lceil7/5\rceil$ ; phép so | — | $\le nW$ | $9\le0+2+15\le nW=48$ ; phép ghi | $n$ | $n$ | 8
  - "Mỗi $d$: $\le\ell_t$ khớp, 1 hỏng."
  - $$\min(W,p_t)\,(\ell_t+1)\le W(L+1),\qquad \sum_t\min(W,p_t)(\ell_t+1)\le W\sum_t(\ell_t+1)=nW$$
  - $$n\le\underbrace{1}_{t=1}+\underbrace{(\tau-1)(L+1)}_{t\ge2}\ \Rightarrow\ \tau\ge1+\Big\lceil\frac{n-1}{L+1}\Big\rceil$$
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** với mỗi khoảng lùi, mỗi phép so khớp tăng $\ell$ và $\ell$ không vượt $\ell_t$, nên có tối đa $\ell_t$ phép so khớp và một phép so hỏng; cộng theo $t$ với $\sum_t(\ell_t+1)=n$ được cận $nW$. Tốt nhất về số bộ ba: một ký tự lặp lại, 100 chữ A với $L=15$ cho $1+\lceil99/16\rceil=8$ bộ ba. Xấu nhất: mọi byte khác $W$ byte đứng trước nó, $\tau=n$, dòng nén dài hơn chuỗi gốc, và số phép so là $\sum_{p=0}^{n-2}\min(W,p)$, gần $nW$ khi $n\gg W$. Năm bộ ba của chuỗi mẫu tốn $0+2+7+11+9=29$ phép so (Bài tập 11.8(c)). Cột mẫu dùng ba lượt mã hóa đã chạy trên 8 ký tự đầu: $\tau=3$ đạt đúng cận dưới; phép so $0+2+7=9$, tổng cột "Cận" là $0+2+15=17$. Cả chuỗi: 5 bộ ba, 29 phép so $<nW=90$ (lời giải Bài tập 11.8). Trường hợp trung bình không có công thức; số trên chuỗi mẫu cho một mốc. Xấu nhất khi không có cụm lặp: $\tau=n$, dòng nén $14n>8n$ bit. Cận dưới của $\tau$: bộ ba đầu mô tả 1 ký tự, mỗi bộ ba sau tối đa $L+1$; chuỗi $\mathrm a^n$ và chuỗi mẫu đạt đúng cận. $17=0+2+15$ là tổng cột cận của ví dụ mã hóa. Ghi chú không cho cận trung bình; cột mẫu thay cho trường hợp trung bình. Nguồn: ghi chú Mệnh đề 11.9 và các câu sau.
- **Nguồn trong ghi chú:** §2.4, Mệnh đề 11.9(a)–(d).
- **Quyết định:** thêm; tách số bit sang `s02-11` để công thức trung tâm có chỗ cho nhãn, thay số và dòng "Trực quan." (NT31); vòng 1: bảng tốt nhất, xấu nhất, chuỗi mẫu và dòng lý do của cận $nW$ (báo cáo mạch 2, mục 5; báo cáo toàn bài, lệch 4); bộ nhớ sang `s02-11`; trung bình: ghi chú không có cận riêng, cột chuỗi mẫu thay số (ghi chú diễn giả); vòng 2: cột mẫu lấy số của ba lượt đã chạy (3 bộ ba, $9\le17$, 8 phép ghi) thay số của năm lượt chưa chạy; công thức hiển thị nêu cận mỗi lượt $W(L+1)$ mà Bài tập 11.2(c) cần, cùng $nW$; ô xấu nhất "dài hơn gốc"; 5 bộ ba và 29 phép so ở lời giải 11.8 (báo cáo mạch 2, mục 1, 2); vòng 3: số mẫu $9\le17$ khép với cột cận và với $nW=48$; dòng phép so nói lý do của $\ell_t+1$; công thức hiển thị cho lý do cận dưới $\tau$ (báo cáo mạch 2 vòng 3).
- **Số đếm:** 30 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-08`. **Mục tiêu:** 2.

#### `lec11-s02-11` — Chi phí: LZ77, số bit của một bộ ba

- **Mạch / bước:** mạch 2, bước 8 (công thức trung tâm của mạch, Mệnh đề 11.9(e)).
- **Mục đích; việc của sinh viên:** đọc ba số hạng; thay số $W=6$, $L=4$; tính điểm hòa vốn.
- **Đầu vào; sản phẩm:** số bit một bộ đếm (`s01-02`); 14 bit, 70 bit, $1{,}75$ ký tự.
- **Loại NT30:** công thức có nhãn số hạng (NT31).
- **Mặt trang:**
  - $$\underbrace{\tA{\lceil\log_2W\rceil}}_{(1)}+\underbrace{\tB{\lceil\log_2(L+1)\rceil}}_{(2)}+\underbrace{\tC{8}}_{(3)}$$
  - chú giải `.formula-legend`: "(1) ghi $d-1$; $\ell=0$: bỏ qua · (2) độ dài $0..L$ · (3) ký tự kế"
  - $$W=6,\ L=4:\quad 3+3+8=14\ \text{bit};\qquad 3\cdot14=42<8\cdot8=64;\qquad \tfrac83\approx2{,}7>1{,}75$$
  - "**Trực quan.** So với bit thô: lợi khi bộ ba mô tả hơn $1{,}75$ ký tự."
  - "**Bộ nhớ:** mã hóa $W+L+1$ ký tự, giải mã $W$."
- **Hình:** không.
- **Ghi chú diễn giả:** khi $\ell\ge1$, $d\in\{1,\ldots,W\}$ ghi dưới dạng $d-1$, cần $\lceil\log_2W\rceil$ bit; khi $\ell=0$ trường này ghi 0. Độ dài $\ell\in\{0,\ldots,L\}$ cần $\lceil\log_2(L+1)\rceil$ bit, ký tự cần 8 bit. Dòng nén ngắn hơn chuỗi gốc khi số bit mỗi bộ ba nhỏ hơn 8 nhân số ký tự trung bình một bộ ba mô tả. Chuỗi mẫu: năm bộ ba mô tả $15/5=3$ ký tự mỗi bộ ba. Bộ nhớ: bộ mã hóa giữ $W+L+1$ ký tự (lịch sử, vùng nhìn trước, ký tự kế), bộ giải mã giữ $W$ ký tự (Mệnh đề 11.9(d)). Tăng cửa sổ từ $4\,096$ lên $65\,536$ thêm 4 bit cho mọi bộ ba. Thay số dùng ba bộ ba đầu, phủ 8 ký tự đầu ($64$ bit thô); cả chuỗi 5 bộ ba, $5\cdot14=70<120$ bit, là lời giải Bài tập 11.8. $8\cdot8=64$ bit thô của ba bộ ba đầu (8 ký tự); $8/3$ ký tự mỗi bộ ba. DEFLATE ghép LZ77 với mã Huffman: tham chiếu cho cụm dài, Huffman cho các trường và ký tự, nên hai cách bổ sung cho nhau. Nguồn: ghi chú Mệnh đề 11.9(d), (e), đoạn sau chứng minh.
- **Nguồn trong ghi chú:** §2.4, Mệnh đề 11.9(e) và đoạn "Trên chuỗi của Ví dụ 11.3".
- **Quyết định:** thêm; ba trường tô `\tA`, `\tB`, `\tC` như hình `s02-03` (NT32), kèm nhãn (1)–(3), không dựa vào màu; vòng 1: chú giải (2) nói vì sao $L+1$ giá trị; thay số so chuỗi mẫu với điểm hòa vốn; dòng bộ nhớ (Mệnh đề 11.9(d)) từ `s02-10` (báo cáo mạch 2, mục 6; báo cáo toàn bài, đề xuất 15); vòng 2: chú giải (1) nói cách ghi $d$ khi $\ell=0$; thay số dùng ba bộ ba đã chạy; bỏ "Cỡ cố định:" ở "Trực quan." vì `s02-01` đã có (báo cáo mạch 2, mục 1, 3); vòng 3: dòng thay số nêu nguồn của 64 và $8/3$; chú giải (1) nói trường bị bỏ qua khi $\ell=0$ (báo cáo mạch 2 vòng 3); vòng 3: "Trực quan." nói mốc so sánh là bit thô, khác mốc Huffman của mạch 1 (báo cáo toàn bài vòng 3).
- **Số đếm:** 40 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-08`. **Mục tiêu:** 2.

#### `lec11-s02-12` — Bài tập: số bit của một bộ ba và điểm hòa vốn

- **Mạch / bước:** mạch 2, bước 10 (bài tập cuối mạch, Bài tập 11.2 của ghi chú).
- **Mục đích; việc của sinh viên:** dùng công thức `s02-11` cho hai cấu hình; so hai cận.
- **Loại NT30:** đề bài, danh sách ba câu.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 11.2):** cấu hình nhỏ $W=4\,096$, $L=15$; cấu hình lớn $W=65\,536$, $L=1\,023$."
  - "(a) Số bit một bộ ba của mỗi cấu hình."
  - "(b) Mỗi bộ ba phải mô tả trung bình hơn bao nhiêu ký tự để có lợi?"
  - "(c) Cận $W(L+1)$ mỗi lượt và cận $nW$ tăng bao nhiêu lần?"
- **Hình:** không.
- **Ghi chú diễn giả:** lời giải: (a) $12+4+8=24$ bit; $16+10+8=34$ bit. (b) $24<8\lambda$, $\lambda>3$; $34<8\lambda$, $\lambda>4{,}25$. (c) $\frac{65\,536\cdot1\,024}{4\,096\cdot16}=1\,024$ lần; $nW$ tăng 16 lần. Gợi ý: so số bit mỗi bộ ba với 8 nhân số ký tự trung bình. Hai cấu hình theo Nelson và Gailly 1996, Chương 8, 9. Nguồn: ghi chú Bài tập 11.2.
- **Nguồn trong ghi chú:** Bài tập 11.2 (cuối §2).
- **Quyết định:** thêm; đề chỉ trên mặt trang, lời giải ở ghi chú diễn giả (như Bài 13).
- **Số đếm:** 54 (mô phỏng `deck_lint`; trần 60, trang "Bài tập …" không có "Lời giải:"). **note-topic-id:** `lec-11-topic-08`. **Mục tiêu:** 2.

### Mạch 3 — Từ điển cụm LZ78 và từ điển nạp sẵn LZW (`#/3`, 15 trang, 26 phút)

Bước 9 (cải tiến) của NT-DSFA-14 cho bài toán chuỗi, theo hai cải tiến: LZ78 bỏ cửa sổ (`s03-01` đến `s03-06`), LZW bỏ ký tự thô (`s03-07` đến `s03-13`). Mỗi cải tiến mở bằng giới hạn có số của thuật toán trước, rồi ý tưởng, listing, chạy tay ▶, tính đúng, chi phí. Chuỗi chạy của mạch: `aabaacabcabcb` ($n=13$, 104 bit thô); chuỗi `abababa` cho nhánh mã chưa có.

#### `lec11-s03-00` — Từ điển cụm LZ78 và từ điển nạp sẵn LZW (trang tiêu đề mạch, điểm vào mạch 3)

- **Mặt trang:** "3." trong `span.strand-number`; `h2` "Từ điển cụm LZ78 và từ điển nạp sẵn LZW"; `p.strand-keys` "cây từ điển · đồng bộ từ điển · từ điển nạp sẵn · mã chưa có". Không có `p.strand-lead` (NT-DSFA-17).
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 85 âm tiết):** Ý cốt lõi: gọi cụm bằng mã thay cho khoảng lùi; hai phía tự dựng cùng một từ điển nên không phải gửi từ điển. mạch 2 để lại hai giới hạn của LZ77: cụm lặp xa hơn $W$ ký tự không được dùng lại, và mỗi bộ ba mang 8 bit ký tự thô. LZ78 bỏ cửa sổ, LZW bỏ ký tự thô. Mạch này chứng minh hai phía luôn có cùng từ điển và đếm số bit; giới hạn còn lại, khớp đúng từng byte, mở mạch 4.
- **Quyết định:** thêm; vòng 1: câu dẫn bỏ quan hệ nhân quả sai giữa "dựng cùng từ điển" và "mọi khoảng cách" (báo cáo mạch 3, ưu tiên 3); vòng 3: bỏ dòng dẫn, ý cốt lõi chuyển vào ghi chú diễn giả; dòng từ khóa liệt kê kiến thức của mạch bằng thuật ngữ của ghi chú, không số hay đối tượng của ví dụ (NT-DSFA-17, người dùng 2026-12-23). **Số đếm:** — (trang tiêu đề). **note-topic-id:** `lec-11-topic-09`. **Mục tiêu:** 3.

#### `lec11-s03-01` — LZ77: với tới cụm xa phải trả bit ở mọi bộ ba

- **Mạch / bước:** mạch 3, giới hạn của LZ77 có số (mở cải tiến LZ78).
- **Mục đích; việc của sinh viên:** đọc trên hình hai cụm lặp nằm ngoài $W=2$; đọc bảng; nói cái giá của việc tăng $W$.
- **Đầu vào; sản phẩm:** công thức số bit (`s02-11`); 120 bit > 104 bit.
- **Loại NT30:** khoảng cách trên dãy → hình; so sánh số → bảng.
- **Mặt trang:**
  - "Cụm cách $\tA{d}$ chỉ với tới được khi $W\ge\tA{d}$."
  - bảng `$W$ | Bộ ba | Bit mỗi bộ ba | Tổng`: 2 | 10 | $\tA{1}+\tB{3}+\tC{8}=12$ | 120 ; 6 | 5 | $\tA{3}+\tB{3}+\tC{8}=14$ | 70
  - "Tăng $W$: mọi bộ ba thêm bit; cận $nW$ phép so tăng theo $W$."
- **Hình:** `lz77-khoang-cach-slide.svg` (mục 5): 13 ô `aabaacabcabcb` đánh số 1–13; cung lùi từ ô 7–8 về ô 2–3, nhãn "d = 5"; cung lùi từ ô 10–12 về ô 7–9, nhãn "d = 3"; dải nền "W = 2" ngay trước ô 10, nhãn "ngoài W = 2"; nhãn "thô: 104 bit", "L = 4"; dải mờ thứ hai phủ cả hai cung, nhãn "W = 6: đủ ở đây", cạnh đó nhãn "cụm cách xa hơn?"; bên phải dải một khung nhỏ nét đứt, nhãn "lặp cách nhiều chương", mũi tên tới nhãn "W phải lớn theo". Mọi nhãn ≤ 5 âm tiết. Luận điểm của hình là dòng đầu mặt trang.
- **Ghi chú diễn giả:** với $W=2$, mọi cụm lặp ở khoảng cách 3 hoặc 5 nằm ngoài cửa sổ, nên LZ77 phát $(0,0,c)$ cho bảy trong mười đơn vị, và dòng nén 120 bit dài hơn 104 bit thô. Tăng $W$ thì bắt được cụm xa hơn, nhưng mỗi lần nhân đôi $W$ thêm 1 bit cho mọi bộ ba và thêm phép so: từ $4\,096$ lên $65\,536$ thêm 4 bit, cận $nW$ tăng 16 lần. LZ78 bỏ cửa sổ, giữ danh sách cụm đã gặp. Trên chuỗi mẫu mọi lần lặp cách lần trước không quá 5 ký tự, nên $W=6$ đủ và LZ77 vẫn ít bit hơn LZ78 (72) và LZW (90) (Ví dụ 11.12, Kết luận). Giới hạn chỉ hiện ra khi cụm nằm xa: LZ77 trả bit theo khoảng cách, LZ78 và LZW trả bit theo số mục từ điển. Nguồn: ghi chú mở đầu §3; `check_practice.py` cho hai dòng bảng.
- **Nguồn trong ghi chú:** §3, bảng mở đầu.
- **Quyết định:** thêm; tiêu đề dạng câu nêu giới hạn (thay nhãn "Giới hạn:" không có trong P3); vòng 1: tiêu đề nêu cái giá của cửa sổ lớn; dòng cuối lấy câu cuối §2 của ghi chú (thêm 4 bit, cận $nW$ gấp 16), trả lời câu "sao không tăng $W$" (báo cáo mạch 3, L1; báo cáo toàn bài, cầu 2→3); hình thay câu "lặp cách 3 hoặc 5"; cột $\ell=0$ xuống ghi chú diễn giả; vòng 2: dòng cuối không nêu số 16 để không lộ đáp án Bài tập 11.2(c) (báo cáo toàn bài P1); dòng đầu nêu điều kiện $W\ge\Delta$ thay câu hình đã nói; ba trường tô `\tA`, `\tB`, `\tC`; hình có dải "W = 6: đủ ở đây" (báo cáo mạch 3, E; báo cáo toàn bài H10); vòng 3: khoảng cách gọi là $d$ với màu khoảng lùi (NT32); "phép so" nói cận $nW$ đếm gì; khung "lặp cách nhiều chương" (ví dụ tên lặp rải rác trong một cuốn sách của ghi chú §2) cho thấy khi nào cửa sổ không đủ (báo cáo mạch 3 vòng 3).
- **Số đếm:** 30 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-09`. **Mục tiêu:** 3.

#### `lec11-s03-02` — LZ78: cụm gọi bằng mã trong từ điển

- **Mạch / bước:** mạch 3, bước 5 (ý tưởng, Định nghĩa 11.11).
- **Mục đích; việc của sinh viên:** đọc quy tắc kéo dài cụm và cặp; trên hình, nói cặp $(1,\mathrm b)$ mô tả chuỗi nào và thêm nút nào.
- **Đầu vào; sản phẩm:** bảng băm (`s01-02`); cặp, mục thêm, cây từ điển.
- **Loại NT30:** cấu trúc (từ điển, cặp, cây) → hình.
- **Mặt trang:**
  - "Kéo dài cụm khi còn trong từ điển; phát $(i,\tC{c})$: mã cụm, ký tự phá khớp."
  - "Hai phía cùng thêm $D[i]\,\tC{c}$: không gửi từ điển, mã không theo khoảng cách."
- **Hình:** `lz78-y-tuong-slide.svg` (mục 5): trái, bảng nhỏ "0 | rỗng", "1 | a"; giữa, cặp "(1, b)" với mũi tên tới mục 1, nhãn "a + b", "không cần d, ℓ", dưới đó "bit theo số mục"; phải, cây 0 —a→ 1 —b→ 2, nhãn "cây từ điển (trie)", nút 2 viền đậm, nhãn "2 = ab", "(cha 1, b)", "đường gốc tới 2". Mọi nhãn ≤ 5 âm tiết. Luận điểm của hình là hai dòng mặt trang.
- **Ghi chú diễn giả:** bộ mã hóa kéo dài cụm hiện tại chừng nào cụm còn trong danh sách; ký tự làm cụm ra khỏi danh sách được phát cùng mã của cụm. Bộ giải mã thêm đúng mục đó sau mỗi cặp, nên dựng lại cùng danh sách mà không cần truyền nó. Cụm của nút $j$ là dãy nhãn trên đường từ gốc tới $j$; cặp không cần trường độ dài vì mã $i$ xác định $D[i]$. Cặp cuối có thể là $(i,\texttt{EOS})$, mô tả $D[i]$ và không thêm mục. So với LZ77: tương tự ở chỗ mỗi đơn vị chỉ tới văn bản đã gặp, khác ở chỗ chỉ bằng mã mục chứ không bằng khoảng lùi. Nguồn: ghi chú §3.1, Định nghĩa 11.11.
- **Nguồn trong ghi chú:** §3.1, Định nghĩa 11.11 và đoạn trước.
- **Quyết định:** thêm; vòng 1: quy tắc tham lam "đi tiếp khi cụm còn trong từ điển" và điểm khác LZ77 (mã thay khoảng lùi, độ dài; nhãn hình) lên trang ý tưởng; nút lưu (cha, ký tự) như listing `s03-03` (báo cáo mạch 3, L2); ví dụ $D[1]$ vào hình; vòng 2: dòng 2 nêu vì sao không gửi từ điển và mã không phụ thuộc khoảng cách; "cây từ điển (trie)", "đường gốc tới 2" thành nhãn hình (báo cáo mạch 3, E); vòng 3: nhãn "bit theo số mục" đặt cạnh "không cần d, ℓ": từ điển trả bit theo $M$, cửa sổ trả theo $W$ (báo cáo mạch 3 vòng 3).
- **Số đếm:** 30 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-09`. **Mục tiêu:** 3.

#### `lec11-s03-03` — Thuật toán: LZ78

- **Mạch / bước:** mạch 3, bước 6 (listing mã hóa và giải mã, Thuật toán 11.12).
- **Mục đích; việc của sinh viên:** đọc đủ bước; chỉ ra dòng hai phía cùng gọi THÊM-NÚT.
- **Đầu vào; sản phẩm:** Định nghĩa 11.11; chạy được *tra con*, *phát cặp*, *thêm nút*, *đọc cụm* ở `s03-04`.
- **Loại NT30:** listing hai cột (mã hóa trái, giải mã và thủ tục phụ phải).
- **Mặt trang:**
  - "**Nhắc lại:** bảng băm tra kỳ vọng $O(1)$."
  - "**Đầu vào:** $x$; dãy cặp."
  - "**Đầu ra:** dãy cặp; $y$; `EOS`: hết dòng."
  - "**Giả thiết:** từ điển chưa đầy ($\tau+1\le M$)."

```
MÃ-HÓA-LZ78(x)
  D ← {0: rỗng}; i ← 0
  với c = x₁, …, xₙ:
    j ← TRA-CON(i, c)  ▷ tra con
    nếu có j: i ← j
    ngược lại:
      phát (i, c)  ▷ phát cặp
      THÊM-NÚT(i, c); i ← 0
  nếu i ≠ 0: phát (i, EOS)
TRA-CON(i, c)  ▷ H: bảng băm
  trả H[(i, c)] hoặc "không có"
THÊM-NÚT(i, c)  ▷ thêm nút
  j ← |D|; D[j] ← (i, c)
  H[(i, c)] ← j
```

```
GIẢI-MÃ-LZ78((iₜ, cₜ), t = 1..τ)
  D ← {0: rỗng}; y ← rỗng
  với t = 1, …, τ:
    nếu iₜ ≥ |D|: báo dòng hỏng
    w ← ĐỌC-CỤM(iₜ)  ▷ đọc cụm
    nếu cₜ = EOS: nối w; dừng
    nối w cₜ vào y
    THÊM-NÚT(iₜ, cₜ)  ▷ thêm nút
  trả y
ĐỌC-CỤM(i)
  s ← rỗng
  trong khi i ≠ 0:
    (i, c) ← D[i]; nối c vào s
  trả s đảo ngược
```

- **Hình:** không (listing).
- **Ghi chú diễn giả:** TRA-CON($i$, $c$) tra bảng băm $H$ khóa $(i,c)$ và trả mã con hoặc "không có"; THÊM-NÚT($i$, $c$) cấp mã $\lvert D\rvert$, lưu (cha $i$, ký tự $c$), ghi khóa vào bảng băm; ĐỌC-CỤM($i$) đi từ nút $i$ lên gốc theo mã cha, ghi các ký tự gặp, rồi đảo thứ tự. Hai phía gọi cùng THÊM-NÚT, nên cấp cùng mã cho cùng cụm. Ký tự chưa từng gặp luôn cho cặp $(0,c)$; khi chuỗi kết thúc ngay sau một cặp thường, $i=0$ và không có cặp `EOS`. Mã hóa dừng sau $n$ lượt; giải mã dừng ở cặp `EOS`, sau $\tau$ cặp, hoặc khi gặp mã không tồn tại. $D[j]\leftarrow(i,c)$: nút $j$ có cha $i$ và cạnh mang ký tự $c$. Nguồn: ghi chú Thuật toán 11.12.
- **Nguồn trong ghi chú:** §3.1, Thuật toán 11.12.
- **Quyết định:** thêm; listing đủ thân năm thủ tục theo NT-DSFA-14 (cổng, mục 15): cột trái MÃ-HÓA-LZ78 9, TRA-CON 2, THÊM-NÚT 3 dòng (14); cột phải GIẢI-MÃ-LZ78 9, ĐỌC-CỤM 5 dòng (14); thân ba thủ tục phụ theo ba gạch cuối Thuật toán 11.12; vòng 1: dòng "Nhắc lại:" bảng băm chuyển từ `s01-02` tới nơi dùng; hai dòng gọi THÊM-NÚT viền đậm ở bản dựng (báo cáo mạch 3, ưu tiên 3); vòng 2: dòng "Đầu ra:" giải nghĩa `EOS` (báo cáo mạch 3, ưu tiên 2); vòng 3: mỗi dòng ≤ 34 ký tự (quy định listing hai cột của điều phối viên, vòng 3): nhãn *thêm nút* đặt ở dòng tiêu đề THÊM-NÚT, $D[j]\leftarrow(i,c)$ với cha và ký tự ở ghi chú diễn giả, nhánh `EOS` rút gọn; vòng 3: giả thiết từ điển chưa đầy lên mặt trang; khi đầy: Nhận xét 11.21 ở ghi chú diễn giả của trang chi phí LZW (báo cáo mạch 3 vòng 3).
- **Số đếm:** 28 (mô phỏng `deck_lint`; trần 40; `<pre>` không tính). **note-topic-id:** `lec-11-topic-09`. **Mục tiêu:** 3.

#### `lec11-s03-04` — Ví dụ: LZ78 trên `aabaac` ▶

- **Mạch / bước:** mạch 3, bước 6 (chạy tay ngay sau listing); trạng thái cây đổi theo cặp.
- **Mục đích; việc của sinh viên:** chạy sáu lượt; điền cột *tra con*; vẽ nút mới sau mỗi cặp; ở bước cuối, đọc ĐỌC-CỤM(2) trên cây.
- **Đầu vào; sản phẩm:** listing `s03-03`; bốn cặp $(0,\mathrm a)$, $(1,\mathrm b)$, $(1,\mathrm a)$, $(0,\mathrm c)$.
- **Loại NT30:** vết → bảng một hàng mỗi lượt cộng hình lớp.
- **Mặt trang:**
  - bảng `$c$ | *tra con* | *phát cặp* | *thêm nút*`: a | (0, a): ✗ | $(0,\mathrm a)$ | 1 = `a` ; a | (0, a): 1 | — | — ; b | (1, b): ✗ | $(1,\mathrm b)$ | 2 = `ab` ; a | (0, a): 1 | — | — ; a | (1, a): ✗ | $(1,\mathrm a)$ | 3 = `aa` ; c | (0, c): ✗ | $(0,\mathrm c)$ | 4 = `c`
  - "Cả chuỗi 13 ký tự: 6 cặp."
- **Hình:** `lz78-cay-run-0..5.svg` (mục 5): gốc "0", nút "1 = a", "2 = ab", "3 = aa", "4 = c"; mỗi nút mới mang nhãn chỉ số đọc: "mới ở x₁" (nút 1), "mới ở x₃" (nút 2), "mới ở x₅" (nút 3), "mới ở x₆" (nút 4); cạnh 0→1 nhãn "x₂, x₄: xuống"; ở nút 1 hai nhánh cụt nét đứt "x₃ = b ✗", "x₅ = a ✗"; chú giải "✗: không có". Không viền đậm, không dấu "i = …", nên các lớp cộng dồn vẫn đọc được từng lượt. Lớp 5: dải "giải mã" dưới cây: "(0, a): a", "(1, b): a + b", "(1, a): a + a", "(0, c): c", rồi "y = aabaac"; đường từ nút 2 lên gốc viền đậm, nhãn "ĐỌC-CỤM(2)", "khi gặp mã 2", "đọc lên: b, a", "đảo: ab". Mọi nhãn ≤ 5 âm tiết.
- **Fragment:** năm bước: bốn bước mỗi bước một cặp (hiện các hàng tới hàng phát cặp đó và lớp cây kế); bước 5 là lớp ĐỌC-CỤM(2) của bộ giải mã cùng dòng "Cả chuỗi".
- **Ghi chú diễn giả:** cột *tra con* là khóa $(i,c)$ tra trong bảng băm; khi có con, $i$ đi xuống cây. Bộ giải mã *đọc cụm* rồi *thêm nút* và dựng cùng bốn nút: $(0,\mathrm a)$ xuất `a`, thêm 1 = `a`; $(1,\mathrm b)$ đọc $D[1]=$ `a`, xuất `ab`, thêm 2; $(1,\mathrm a)$ xuất `aa`, thêm 3; $(0,\mathrm c)$ xuất `c`, thêm 4; bản giải mã `aabaac` $=x[1..6]$. ĐỌC-CỤM(2) đi lên gốc, gặp b, a, đảo lại thành `ab`. Cả chuỗi 13 ký tự cho sáu cặp, thêm $(2,\mathrm c)$ và $(5,\mathrm b)$; phần còn lại là Bài tập 11.10 (trên lớp). Nguồn: ghi chú VD 11.5, hình cây từ điển.
- **Nguồn trong ghi chú:** §3.1, Ví dụ 11.5, hình `note-lz78-cay.svg`.
- **Quyết định:** thêm; bảng tách cột "Cặp phát", "Mục thêm" của ghi chú theo nhãn bước; vòng 1: bước 5 cho thấy ĐỌC-CỤM chạy một lần trên cây chung (báo cáo mạch 3, L3); "✗" thay "không" để giữ trần 30; dòng "Cả chuỗi … 6 cặp" làm chỗ dựa cho số 6 ở `s03-06`, không nêu hai cặp cuối (Bài tập 11.10 trên lớp); vòng 2: lớp 5 cho bộ giải mã chạy trọn bốn cặp và nói ĐỌC-CỤM(2) chạy khi gặp mã 2 (không lộ cặp 5 của Bài tập 11.10); dấu "i = …" trên cây thay cột "$i$ sau lượt" (báo cáo mạch 3, C); vòng 3: nhãn chỉ số đọc thay viền đậm và dấu "i = …", vì lớp chỉ cộng thêm và dấu cũ chồng lên nhau ở trạng thái cuối (báo cáo mạch 3 vòng 3).
- **Số đếm:** 29 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-09`. **Mục tiêu:** 3.

#### `lec11-s03-05` — Tính đúng: LZ78

- **Mạch / bước:** mạch 3, bước 8 (bất biến đồng bộ từ điển, Định lý 11.13).
- **Mục đích; việc của sinh viên:** đọc bất biến; chỉ ra vì sao mã $i_t$ luôn có trong từ điển của bộ giải mã.
- **Loại NT30:** bảng khởi tạo–duy trì–kết thúc cộng hình hai cây.
- **Mặt trang:**
  - "**Định lý.** Sau cặp $t$, hai từ điển trùng nhau và $y$ là đoạn $t$ cặp đầu mô tả; khi dừng, $y=x$."
  - bảng `Bước | Lý do`: khởi tạo, $t=0$ | chỉ có $D[0]$; $y$ rỗng ; duy trì: đoạn vừa đọc | $D[i_t]\,c_t$ ; duy trì: mã $i_t$ | có ở hai phía ; duy trì: từ điển | cùng THÊM-NÚT($i_t$, $c_t$) ; kết thúc | $t=\tau$: $y=x$
- **Hình:** `lz78-hai-cay-slide.svg` (mục 5): hai cây lúc nhận cặp 3, $(1,\mathrm a)$, đặt cạnh nhau, nhãn "bộ mã hóa", "bộ giải mã", dấu "=" ở giữa; nút 1 ở cây giải mã viền đậm, nhãn "i₃ = 1 có sẵn"; nút 3 nét đứt ở cả hai cây, nhãn "cùng thêm 3 = aa". Mọi nhãn ≤ 5 âm tiết. Luận điểm của hình là bước duy trì của định lý.
- **Ghi chú diễn giả:** $p_t$ là số ký tự mà $t$ cặp đầu mô tả. Quy nạp theo $t$. Bất biến của bộ mã hóa: $D[i]$ bằng đoạn đã đọc từ vị trí $p_{t-1}$, vì mỗi lần đi xuống cây nối đúng ký tự vừa đọc; nên đoạn $x[p_{t-1}+1..p_t]$ là $D[i_t]\,c_t$, hay $D[i_t]$ với cặp `EOS`. Theo giả thiết quy nạp, mã $i_t$ có trong từ điển của bộ giải mã với cùng cụm, nên phép kiểm $i_t\ge\lvert D\rvert$ không báo hỏng. Hai phía cùng thêm $D[i_t]\,c_t$ ở cùng mã. Nguồn: ghi chú Định lý 11.13 và chứng minh.
- **Nguồn trong ghi chú:** §3.1, Định lý 11.13.
- **Quyết định:** thêm; vòng 1: bỏ $p_t$ khỏi mặt trang ("đoạn vừa đọc"); ô giải mã nêu lý do mã $i_t$ có sẵn; hình hai cây cho bất biến nhìn được (báo cáo mạch 3, ưu tiên 2); trần 50 giữ khi có hình (NT-DSFA-16 (c)); vòng 2: bảng theo khung khởi tạo, duy trì (ba ý), kết thúc; "$y$ là đoạn $t$ cặp đầu mô tả" thay "phần đã mã"; hình chụp lúc nhận cặp 3 để thấy bước quy nạp (báo cáo mạch 3, ưu tiên 2).
- **Số đếm:** 50 (mô phỏng `deck_lint`; trần 50). **note-topic-id:** `lec-11-topic-09`. **Mục tiêu:** 3.

#### `lec11-s03-06` — Chi phí: LZ78

- **Mạch / bước:** mạch 3, bước 8 (Mệnh đề 11.14).
- **Mục đích; việc của sinh viên:** đọc chi phí; đọc hai số hạng (mã, ký tự kể cả `EOS`); thay số; tính điểm hòa vốn với $M=4\,096$.
- **Loại NT30:** công thức có nhãn số hạng cộng dòng chi phí.
- **Mặt trang:**
  - "**Mô hình:** băm đều; $M$ số mục tối đa."
  - "**Chi phí:** mã hóa, giải mã kỳ vọng $O(n)$."
  - $$\underbrace{\lceil\log_2M\rceil}_{(1)}+\underbrace{\tC{\lceil\log_2257\rceil}}_{(2)}$$
  - chú giải `.formula-legend`: "(1) mã cụm, $M$ giá trị · (2) ký tự, `EOS`"
  - $$M=8\ge6+1:\ 6\cdot(3+9)=72<104;\qquad M=4\,096:\ \tfrac{12+9}{8}=2{,}625$$
  - "**Trực quan.** Cặp có lợi khi mô tả hơn $2{,}625$ ký tự."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** giả thiết: băm đều, hệ số tải hằng, $\tau+1\le M$. Mỗi ký tự gây đúng một phép tra, mỗi cặp thường một phép thêm, nên mã hóa tốn thời gian kỳ vọng $O(n)$, so với cận $nW$ phép so của LZ77; nếu mỗi nút giữ danh sách con, một phép tra so với tối đa 256 con, xấu nhất $O(n\lvert\Sigma\rvert)$. ĐỌC-CỤM($i_t$) đi $\lvert D[i_t]\rvert$ bước, tổng phép ghi bằng $n$. Trường ký tự nhận 257 giá trị kể cả `EOS`, nên cần 9 bit. 72 bit không giữ văn bản nào, so với 120 bit của LZ77 với $W=2$. Với $M=4\,096$, 9 trong 21 bit là ký tự thô: $21/8=2{,}625$. Mô hình: băm đều, hệ số tải hằng, từ điển đủ $\tau+1\le M$ mục. (1) là mã của một trong $M$ mục; (2) chọn một trong 256 ký tự hoặc `EOS`, 257 giá trị. Sáu cặp cần sáu mục cộng gốc, tức 7 mục, nên $M=8$ và mã cụm 3 bit; 104 bit là 13 ký tự thô. Bộ nhớ không quá $M$ nút, không giữ văn bản. Mã hóa $n$ phép tra, $\tau$ phép thêm; giải mã $n$ phép ghi. Hòa vốn $2{,}625$: mỗi cặp 21 bit phải mô tả hơn $2{,}625$ ký tự. 9 trong 21 bit của một cặp là ký tự thô; LZW bỏ phần này. Trong $M=8\ge6+1$, số 1 là mục rỗng $D[0]$. Nguồn: ghi chú Mệnh đề 11.14 và đoạn sau.
- **Nguồn trong ghi chú:** §3.1, Mệnh đề 11.14 và đoạn sau chứng minh.
- **Quyết định:** thêm; dòng "Trực quan." (NT31, cổng mục 15) đồng thời là giới hạn mở LZW; hai dòng thay số thành một công thức hiển thị; trường ký tự gồm cả `EOS` ở ghi chú diễn giả; vòng 1: $M$ và số 9 (257 giá trị) trên công thức và chú giải; dòng chi phí thay bảng ba hàng, có kết luận $O(n)$ kỳ vọng (báo cáo mạch 3, L5, L7; báo cáo toàn bài, đề xuất 1); so với LZ77 ($nW$), danh sách con $O(n\lvert\Sigma\rvert)$, bộ nhớ $\le M$ nút ở ghi chú diễn giả; vòng 2: dòng "Mô hình:" gọi tên $M$; thay số nói vì sao $M=8$ và so với 104 bit thô; dòng "Chi phí:" có chi phí giải mã; "Trực quan." nói nghĩa của $2{,}625$ (báo cáo mạch 3, A; báo cáo toàn bài P4); vòng 3: "Trực quan." nói nghĩa của $2{,}625$ đúng như quyết định vòng trước; ý ký tự thô xuống ghi chú diễn giả (báo cáo mạch 3 vòng 3).
- **Số đếm:** 40 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-09`. **Mục tiêu:** 3.

#### `lec11-s03-07` — LZW: nạp sẵn 256 ký tự, chỉ phát mã cụm

- **Mạch / bước:** mạch 3, bước 5 của cải tiến thứ hai (ý tưởng, Định nghĩa 11.15, phi ví dụ).
- **Mục đích; việc của sinh viên:** đọc định nghĩa; trên hình, chỉ ra vì sao bộ giải mã chưa thêm được mục 256 khi nhận mã 97.
- **Đầu vào; sản phẩm:** LZ78 (`s03-02`); khái niệm mã kế tiếp, $\operatorname{first}(s)$.
- **Loại NT30:** định nghĩa cộng hình hai hàng (mã hóa, giải mã).
- **Mặt trang:**
  - "Nạp sẵn mã 0–255 cho mọi byte: không phát ký tự thô."
  - "$\texttt{next\_code}$: mã mục mới, từ 256."
  - "Ký tự phá khớp mở cụm kế: giải mã chậm một mục."
- **Hình:** `lzw-cham-mot-muc-slide.svg` (mục 5), cùng bố cục hai hàng với hình `s03-11`: hàng "mã hóa": đọc `a`, `b`, phát 97, thêm "256 = ab" ngay; hàng "giải mã": nhận 97, xuất `a`, ô thêm mục trống, nhãn "chưa có ký tự kế"; nhận 98, xuất `b`, thêm "256 = ab"; mũi tên chéo "chậm một mục" (cùng nhãn ở `s03-11`); nhãn "first: chữ đầu" cạnh ô thêm mục. Luận điểm của hình là dòng cuối mặt trang.
- **Ghi chú diễn giả:** LZW giữ cách dựng từ điển của LZ78 nhưng bỏ trường ký tự, nên bộ mã hóa chỉ phát mã cụm. Mỗi lần thêm mục $s$, hai phía gán $D[\texttt{next\_code}]\leftarrow s$ rồi tăng mã; mục mới có dạng $D[k]\,c$. Ký tự phá khớp không được phát mà trở thành ký tự đầu $\operatorname{first}(\cdot)$ của cụm kế; mục mới của bộ mã hóa cần ký tự đó, nên bộ giải mã chỉ biết mục đó khi đã đọc mã kế. Hai phía đồng bộ khi giữ cùng các mục ở cùng mã. Phi ví dụ: thêm $256=$ `a` nối ký tự kế ngay khi đọc mã 97 cần ký tự bộ giải mã chưa đọc tới. Mã mới bắt đầu từ $\texttt{next\_code}=256$ (hình: "256 = ab"). Nguồn: ghi chú §3.2, Định nghĩa 11.15 và phi ví dụ.
- **Nguồn trong ghi chú:** §3.2, Định nghĩa 11.15.
- **Quyết định:** thêm; vòng 1: $\operatorname{first}$ định nghĩa trên mặt trang; phi ví dụ "mã 97" vào hình hai hàng (báo cáo mạch 3, LZW mã hóa, `s03-07`); giới hạn "9 bit ký tự thô" là dòng "Trực quan." ngay trước ở `s03-06`; vòng 2: dòng đầu nêu mắt xích "nạp sẵn mọi byte nên không phát ký tự thô" (báo cáo mạch 3, ưu tiên 2); vòng 3: $\texttt{next\_code}$ lên trang ý tưởng; định nghĩa first thành nhãn hình (báo cáo mạch 3 vòng 3).
- **Số đếm:** 30 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-10`. **Mục tiêu:** 3.

#### `lec11-s03-08` — Thuật toán: mã hóa LZW

- **Mạch / bước:** mạch 3, bước 6 (listing, Thuật toán 11.16).
- **Mục đích; việc của sinh viên:** đọc đủ bước; so với MÃ-HÓA-LZ78: dòng *phát mã* không còn ký tự.
- **Đầu vào; sản phẩm:** Định nghĩa 11.15; chạy được *tra cụm*, *phát mã*, *thêm mục* ở `s03-09`.
- **Loại NT30:** listing hai cột.
- **Mặt trang:**
  - "**Đầu vào:** $x$, $n\ge1$."
  - "**Đầu ra:** dãy mã $k_1,\ldots,k_\tau$."
  - "So với LZ78: không phát ký tự; cụm kế bắt đầu từ $c$."
  - "**Giả thiết:** từ điển chưa đầy."

```
MÃ-HÓA-LZW(x)
  nạp sẵn D; next_code ← 256
  w ← x₁
  với c = x₂, …, xₙ:
    nếu TRA-CỤM(w, c) có:
      w ← w c
    ngược lại:
      phát mã của w  ▷ phát mã
      THÊM-MỤC(w, c)  ▷ thêm mục
      w ← c
  phát mã của w
```

```
TRA-CỤM(w, c)  ▷ tra cụm
  tra bảng băm, khóa (mã w, c)
  trả mã của w c hoặc "không có"

THÊM-MỤC(w, c)
  D[next_code] ← w c
  ghi khóa (mã của w, c)
  next_code ← next_code + 1
```

- **Hình:** không (listing).
- **Ghi chú diễn giả:** vòng *tra cụm* chạy $n-1$ lần; ký tự $c$ làm TRA-CỤM thất bại không được phát mà mở cụm kế, $w\leftarrow c$. Giả thiết: từ điển không đầy, dòng mã đóng khung bằng số mã $\tau$. Bộ mã hóa giữ `w` là mã của cụm hiện tại; bảng băm chứa các mục từ 256. Trên `aabaacabcabcb`, MÃ-HÓA-LZW phát 97, 97, 98, 256, 99, 257, 260, 98, 99, 98 và thêm 256 = `aa` tới 264 = `cb`. Nguồn: ghi chú Thuật toán 11.16, VD 11.6.
- **Nguồn trong ghi chú:** §3.2, Thuật toán 11.16.
- **Quyết định:** thêm; vòng 1: dòng so với LZ78; dòng `w ← c` viền đậm ở bản dựng (báo cáo mạch 3, ưu tiên 3); vòng 3: mỗi dòng ≤ 34 ký tự (vòng 3): nhãn *tra cụm* đặt ở dòng tiêu đề TRA-CỤM; thân TRA-CỤM viết lại hai dòng ngắn; vòng 3: giả thiết từ điển chưa đầy (báo cáo mạch 3 vòng 3).
- **Số đếm:** 28 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-10`. **Mục tiêu:** 3.

#### `lec11-s03-09` — Ví dụ: mã hóa LZW chuỗi `abababa` ▶

- **Mạch / bước:** mạch 3, bước 6 (chạy tay ngay sau listing).
- **Mục đích; việc của sinh viên:** chạy bốn lần phát mã; thấy mã 258 được dùng ngay ở lần phát sau khi thêm nó.
- **Đầu vào; sản phẩm:** listing `s03-08`; dãy 97, 98, 256, 258.
- **Loại NT30:** vết → bảng một hàng mỗi lần phát mã.
- **Mặt trang:**
  - "$\mathrm a=97$, $\mathrm b=98$; mỗi hàng một lần *phát mã*."
  - bảng `$w$ | $c$ | *phát mã* | *thêm mục*`: `a` | b | 97 | 256 = `ab` ; `b` | a | 98 | 257 = `ba` ; `ab` | a | 256 | 258 = `aba` ; `aba` | hết | 258 | —
  - "Mã 258 dùng ngay sau khi thêm."
- **Hình:** `lzw-ma-hoa-run-0..4.svg` (mục 5): dải 7 ô `abababa`; mỗi lớp thêm một ngoặc trên cụm vừa phát: [a] 97, [b] 98, [ab] 256, [aba] 258; dưới ngoặc [ab] nhãn "ab có: 256", dưới ngoặc [aba] nhãn "aba có: 258"; cụm cuối viền đậm, nhãn "dùng ngay". Luận điểm của hình là dòng cuối mặt trang.
- **Fragment:** bốn bước, mỗi bước một hàng bảng và một lớp hình.
- **Ghi chú diễn giả:** sau 97 và 98, $w=$ `a`; ký tự b cho `ab`, đã có (256), nên $w=$ `ab`; ký tự a cho `aba`, chưa có: phát 256, thêm 258 = `aba`, $w=$ `a`. Hai ký tự cuối b, a đưa $w$ qua `ab` tới `aba`, chính mục 258 vừa thêm; hết chuỗi, phát 258. Cột $c$ là ký tự làm TRA-CỤM thất bại. Cụm phát cuối là `aba` = mục vừa thêm sau lần phát trước: tình huống bộ giải mã chưa có mục. Nguồn: ghi chú VD 11.7, phần dữ kiện.
- **Nguồn trong ghi chú:** §3.2, Ví dụ 11.7 (dữ kiện); bảng dựng lại bằng `lzw.py`.
- **Quyết định:** thêm; ghi chú chỉ nêu kết quả mã hóa của `abababa`; bảng bốn hàng tính lại bằng `ma_hoa_lzw("abababa")` (mục 9); vòng 1: dải ô có ngoặc cụm làm nền cho đoạn $\chi S\chi S\chi$ ở `s03-12` (báo cáo mạch 3, ưu tiên 3; báo cáo toàn bài, H8); vòng 2: nhãn tra cụm thành công dưới hai ngoặc cho thấy vì sao $w$ dài ra (báo cáo mạch 3, ưu tiên 2).
- **Số đếm:** 30 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-10`. **Mục tiêu:** 3.

#### `lec11-s03-10` — Thuật toán: giải mã LZW

- **Mạch / bước:** mạch 3, bước 6 (listing, Thuật toán 11.17).
- **Mục đích; việc của sinh viên:** đọc ba nhánh; chỉ ra nhánh *mã chưa có* và vì sao mục thêm là $w\,\operatorname{first}(e)$.
- **Loại NT30:** listing.
- **Mặt trang:**
  - "**Đầu vào:** $k_1,\ldots,k_\tau$, $\tau\ge1$."
  - "**Đầu ra:** $y$."

```
GIẢI-MÃ-LZW(k₁, …, k_τ)
  nạp sẵn D; next_code ← 256
  w ← D[k₁]; y ← w
  với t = 2, …, τ:  k ← kₜ
    nếu k < next_code: e ← D[k]  ▷ mã đã có
    nếu k = next_code: e ← w first(w)  ▷ mã chưa có
    nếu k > next_code: báo dòng hỏng
    nối e vào y  ▷ xuất
    THÊM-MỤC(w, first(e)); w ← e  ▷ thêm mục
  trả y
```

  - "Bộ mã hóa đã thêm $w$ nối ký tự ngay sau $w$ trong $x$, tức $\operatorname{first}(e)$."

- **Hình:** không (listing).
- **Ghi chú diễn giả:** mã đầu luôn là một byte, vì cụm đầu của bộ mã hóa là $x_1$; mục đầu được thêm ở lượt $t=2$. Mục bộ giải mã thêm ở lượt $t$ là $w\,\operatorname{first}(e)$, đúng mục bộ mã hóa thêm sau lần phát trước: ký tự phá khớp là ký tự đầu của cụm vừa đọc. Dừng sau $\tau-1$ lượt hoặc khi gặp mã hỏng. Mỗi lượt ghi $\lvert e\rvert$ ký tự ra $y$; mục mới lưu dạng (mã của $w$, ký tự). Nguồn: ghi chú Thuật toán 11.17.
- **Nguồn trong ghi chú:** §3.2, Thuật toán 11.17.
- **Quyết định:** thêm; vòng 1: dòng lý do của *thêm mục* $w\,\operatorname{first}(e)$ (báo cáo mạch 3, LZW giải mã); vòng 2: "ký tự kế" viết rõ là ký tự ngay sau $w$, ký tự đầu của cụm kế (báo cáo mạch 3, ưu tiên 2).
- **Số đếm:** 23 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-10`. **Mục tiêu:** 3.

#### `lec11-s03-11` — Ví dụ: giải mã 97, 98, 256, 258 ▶

- **Mạch / bước:** mạch 3, bước 6 (chạy tay ngay sau listing; ví dụ tính tay của mạch, NT23); câu hỏi của mạch (NT33) ở lượt 4.
- **Mục đích; việc của sinh viên:** chạy bốn lượt; ở lượt 4 chọn $e$ trước khi hàng hiện.
- **Đầu vào; sản phẩm:** listing `s03-10`, dãy mã của `s03-09`; $y=$ `abababa`.
- **Loại NT30:** vết → hình hai hàng lớp (bộ mã hóa, bộ giải mã) cộng bảng.
- **Mặt trang:**
  - bảng `$k$ | $k$ so với $\texttt{next\_code}$ | $e$ | *thêm mục*`: 97 | — | `a` | — ; 98 | $98<256$ | `b` | 256 = `ab` ; 256 | $256<257$ | `ab` | 257 = `ba` ; 258 | $258=258$ | `aba` | 258 = `aba`
  - "**Câu hỏi:** mã 258, $\texttt{next\_code}=258$: $e=$ `ab`, `aba` hay báo hỏng?"
  - "**Lời giải:** `aba`, tức $w\,\operatorname{first}(w)$."
- **Hình:** `lzw-ma-chua-co-run-0..4.svg` (mục 5): hai hàng "mã hóa", "giải mã", bốn cột mã. Hàng mã hóa: "97 · thêm 256 = ab", "98 · thêm 257 = ba", "256 · thêm 258 = aba", "258". Hàng giải mã: "a", "b · thêm 256", "ab · thêm 257", rồi cột 4 "w = ab", ô "ab ?" có mũi tên cong từ "?" về chữ đầu "a" của chính ô, nhãn "chữ đầu của nó", "? = a", rồi "chưa có: aba", "thêm 258". Mũi tên chéo "chậm một mục" (cùng nhãn ở `s03-07`); cột 258 viền đậm. Mỗi nhãn ≤ 5 âm tiết (nhãn dài tách thành hai `<text>`).
- **Fragment:** bốn bước, mỗi bước một hàng bảng và một cột hình; câu hỏi đứng sẵn trước bước 4, dòng "Lời giải:" hiện cùng bước 4.
- **Ghi chú diễn giả:** sau mã 256, $w=$ `ab`, $\texttt{next\_code}=258$; bộ giải mã chưa có mục 258. Lời giải là $e=w\,\operatorname{first}(w)=$ `aba`. Phương án "báo hỏng" là nhầm lẫn: cho rằng bộ giải mã luôn có sẵn mục của mã vừa đọc. Phương án `ab` lặp lại cụm trước và cho `ababab` thiếu một ký tự. Nhánh *mã chưa có* đặt $e=$ `ab`·`a`, xuất `aba`, thêm 258 = `aba`; nối bốn giá trị $e$ được $y=$ `abababa`. Mã 258 đến khi bộ giải mã mới có tới mục 257 vì bộ mã hóa dùng mục 258 ngay lần phát sau khi thêm. `giai_ma_lzw([97, 98, 256, 258])` dùng nhánh `elif` ở mã 258. Câu tự kiểm tra 2 của §3: chuỗi `aaaa` cho 97, 256, 97, và mã 256 cũng rơi vào nhánh này. Nguồn: ghi chú VD 11.7, hình mã chưa có.
- **Nguồn trong ghi chú:** §3.2, Ví dụ 11.7, hình `note-lzw-ma-chua-co.svg`.
- **Quyết định:** thêm; câu hỏi của mạch 3 theo `outline.md` §4.2; vòng 1: cột so $k$ với $\texttt{next\_code}$ cho thấy phép so chọn nhánh (báo cáo mạch 3, ưu tiên 1); vòng 2: hình ghi đủ nội dung từng ô, có "w = ab" ở cột 4 thay cột $w$ của bảng; nhãn "chậm một mục" thống nhất với `s03-07` (báo cáo mạch 3, ưu tiên 2); vòng 3: hình "tự tham chiếu" cho $w\operatorname{first}(w)$ trước chứng minh (báo cáo mạch 3 vòng 3).
- **Số đếm:** 27 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-10`. **Mục tiêu:** 3.

#### `lec11-s03-12` — Ý tưởng chứng minh: mã chưa có chỉ ở một dạng

- **Mạch / bước:** mạch 3, bước 8 (Mệnh đề 11.18, Định lý 11.19).
- **Mục đích; việc của sinh viên:** theo ba bước *đếm mục*, *mục chưa có*, *dạng chuỗi*; tìm $\chi$, $S$ trên `abababa`.
- **Loại NT30:** bảng bước–lý do cộng hình dải ô.
- **Mặt trang:**
  - "**Mệnh đề.** $k_t\le\texttt{next\_code}$ của bộ giải mã; khi bằng, $w_t=w_{t-1}\operatorname{first}(w_{t-1})$, và $x$ chứa $\chi S\chi S\chi$."
  - bảng `Bước | Lý do`: *đếm mục* | mã hóa có tới mã $256+(t-2)$; giải mã: $\texttt{next\_code}=256+(t-2)$ ; *mục chưa có* | $w_t$ là mục $w_{t-1}c$ vừa thêm: $c=\operatorname{first}(w_t)=\operatorname{first}(w_{t-1})$ ; *dạng chuỗi* | $\chi=\operatorname{first}(w_{t-1})$, $w_{t-1}=\chi S$, $w_t=\chi S\chi$
  - "**Định lý.** Hai nhánh đều cho $e=w_t$: GIẢI-MÃ-LZW không báo hỏng, trả $y=x$."
- **Hình:** `lzw-chi-s-slide.svg` (mục 5): dải 7 ô `abababa` của `s03-09`; ngoặc "χ = a", "S = b" trên ô 3–4; ngoặc dưới ô 3–7 "χSχSχ"; hai ngoặc cụm phát "ab" (256) và "aba" (258) viền đậm, nhãn "w₃ = ab", "w₄ = aba"; nhãn "k₄ = 258 = next_code". Mọi nhãn ≤ 5 âm tiết. Luận điểm của hình là phát biểu mệnh đề.
- **Ghi chú diễn giả:** $w_t=D[k_t]$ là cụm bộ mã hóa phát lần thứ $t$. Trên `abababa`: $\chi=\mathrm a$, $S=\mathrm b$, đoạn `ababa` ở vị trí 3–7; $w_{t-1}$, $w_t$ liền nhau trong $x$. Bộ mã hóa thêm một mục sau mỗi lần phát trừ lần cuối, nên khi phát $k_t$ nó có mã $256,\ldots,254+t$; mọi mã nó dùng đều có trong từ điển của nó. Khi $k_t=254+t$, $w_t=w_{t-1}c$ bắt đầu bằng $w_{t-1}$, khác rỗng, nên $c=\operatorname{first}(w_{t-1})$. Định lý 11.19: quy nạp như Định lý 11.13 với từ điển của bộ giải mã chậm một mục; sau lượt $t$, $y=w_1\cdots w_t$, $w=w_t$; nhánh *mã chưa có* cho đúng $w_t$ theo mệnh đề. Hai nhánh của GIẢI-MÃ-LZW đều cho $e=w_t$: nhánh mã đã có đọc $D[k_t]$, nhánh mã chưa có dựng $w_{t-1}\operatorname{first}(w_{t-1})$. $w_t$ là cụm phát lần $t$ (nhãn hình). $S$ có thể rỗng: chuỗi `aaaa` cho mã 97, 256, 97, gặp mã chưa có ở lượt 2. Nguồn: ghi chú Mệnh đề 11.18, Định lý 11.19 và chứng minh.
- **Nguồn trong ghi chú:** §3.3, Mệnh đề 11.18, Định lý 11.19.
- **Quyết định:** thêm; tiêu đề "Ý tưởng chứng minh: …" (trần 50); vòng 1: ô *mục chưa có* nêu lý do "$w_t$ bắt đầu bằng $w_{t-1}$"; $256+(t-2)$ thay $254+t$; ký hiệu gộp vào mệnh đề; ví dụ `abababa` thành hình (báo cáo mạch 3, ưu tiên 2); vòng 2: mệnh đề nói $\texttt{next\_code}$ của bộ giải mã; hàng *đếm mục* có mã lớn nhất của bộ mã hóa; hàng *mục chưa có* có mắt xích $c=\operatorname{first}(w_t)$; định lý nối hai nhánh; "($\chi$ ký tự, $S$ chuỗi)" bỏ vì hình cho $\chi=\mathrm a$, $S=\mathrm b$ (báo cáo mạch 3, D); vòng 3: hàng *dạng chuỗi* định nghĩa $\chi$; dòng định lý nối hai nhánh với mệnh đề; "Với $w_t$ cụm phát lần $t$" chuyển xuống nhãn hình và ghi chú diễn giả để giữ trần 50 (báo cáo mạch 3 vòng 3).
- **Số đếm:** 48 (mô phỏng `deck_lint`; trần 50). **note-topic-id:** `lec-11-topic-11`. **Mục tiêu:** 3.

#### `lec11-s03-13` — Chi phí: LZW

- **Mạch / bước:** mạch 3, bước 8 (Mệnh đề 11.20; công thức trung tâm của mạch 3).
- **Mục đích; việc của sinh viên:** đọc hai vế; đọc $n/\tau$ là số ký tự mỗi mã; thay số trên chuỗi mẫu; so điểm hòa vốn với LZ78.
- **Đầu vào; sản phẩm:** `s03-06`; $1{,}125$ và $1{,}5$ so với $2{,}625$.
- **Loại NT30:** công thức có nhãn số hạng cộng hình dải cụm và thước hòa vốn.
- **Mặt trang:**
  - $$\underbrace{b}_{(1)}\,\underbrace{\tau}_{(2)}<\underbrace{8n}_{(3)}\iff\frac{n}{\tau}>\frac b8$$
  - chú giải `.formula-legend`: "(1) bit mỗi mã · (2) số mã · (3) bit thô"
  - "**Chi phí:** kỳ vọng $O(n)$; $\le2^b$ mục."
  - "**Trực quan.** Bỏ ký tự thô: hòa vốn $1{,}5$ thay $2{,}625$."
- **Hình:** `lzw-cum-mau-slide.svg` (mục 5): dải 13 ô `aabaacabcabcb`, ngoặc trên mười cụm phát: [a] 97, [a] 97, [b] 98, [aa] 256, [c] 99, [ab] 257, [ca] 260, [b] 98, [c] 99, [b] 98 (Ví dụ 11.12); bảy ngoặc một ô tô nhạt, ba nhãn "7 mã một ký tự", "chuỗi ngắn", "từ điển còn non"; trên dải hai nhãn cạnh nhau "LZ78: 6 × 12 = 72", "LZW: 10 × 9 = 90", giữa chúng ngoặc "mã rẻ hơn", "nhưng nhiều mã". Dưới dải một thước "n/τ: ký tự mỗi mã" từ 1 tới 3, ba vạch "1,125 (b = 9)", "1,5 (b = 12)", "2,625" kèm nhãn tách "LZ78, M = 4 096"; ngoặc nối vạch 1,5 với vạch 2,625, nhãn "cùng mã 12 bit"; chấm "mẫu 1,3" giữa vạch 1,125 và vạch 1,5; phần bên phải mỗi vạch tô nhạt, nhãn "có lợi". Mọi nhãn ≤ 5 âm tiết. Luận điểm của hình là dòng "Trực quan.".
- **Ghi chú diễn giả:** giả thiết: băm đều, hệ số tải hằng; từ điển tối đa $M=2^b$ mục. Mã hóa: $n-1$ phép tra cụm (12 trên chuỗi mẫu), $\tau-1$ phép thêm, thời gian kỳ vọng $O(n)$; giải mã: $O(n)$ phép ghi; $\tau\le n$. Trên `aabaacabcabcb`, MÃ-HÓA-LZW phát mười mã 97, 97, 98, 256, 99, 257, 260, 98, 99, 98, tức $9\cdot10=90$ bit với $b=9$. Bảy trong mười mã là một ký tự: chuỗi 13 ký tự quá ngắn để từ điển kịp có cụm dài, nên 90 bit vẫn dài hơn 72 bit của LZ78 với $M=8$; ở cùng cỡ từ điển, LZW có điểm hòa vốn thấp hơn ($1{,}5$ so với $2{,}625$ khi $M=4\,096$). Khi từ điển đầy: bộ lọc `LZWDecode` của PDF dùng mã 9 tới 12 bit, mã 256 xóa bảng, 257 kết thúc, mục mới từ 258 tới 4095 (ISO 32000-1, §7.4.4.2); `compress` xóa từ điển khi tỷ lệ nén xấu đi (Nelson và Gailly 1996, Chương 9). Giới hạn còn lại của ba bộ nén: chỉ dùng lại cụm khớp đúng từng byte; trên ảnh chụp, trong khoảng 20 điểm liền nhau thường có một hai điểm lệch một mức xám (Nelson và Gailly 1996, Chương 11). Từ điển đầy: Nhận xét 11.21 (xóa bảng khi tỷ lệ nén xấu đi, độ rộng mã tăng dần). Hòa vốn thấp hơn chỉ có lợi khi cụm đủ dài; trên chuỗi 13 ký tự từ điển chưa kịp lớn (Ví dụ 11.12). Nguồn: ghi chú Mệnh đề 11.20, Nhận xét 11.21, Ví dụ 11.6, 11.12, đoạn cuối §3.
- **Nguồn trong ghi chú:** §3.3, Mệnh đề 11.20, Nhận xét 11.21.
- **Quyết định:** thêm; công thức trung tâm của mạch 3 có ba nhãn, thay số, "Trực quan." (NT31); vòng 1: nghĩa của $n/\tau$ và $\tau=10$ (qua $13/10=1{,}3$, Ví dụ 11.12) trên mặt trang; dòng chi phí theo Mệnh đề 11.20(b)–(c); "Trực quan." so hòa vốn cùng cỡ từ điển (báo cáo mạch 3, L5, L8); bảng so LZ78–LZW cùng $M$ trên chuỗi mẫu chưa có số trong ghi chú: đề xuất ở mục 13; vòng 2: hình dải cụm và thước hòa vốn thay bảng $b$ và dòng "mẫu 13/10": nguồn của $\tau=10$, 7 mã một ký tự, vì sao 90 bit thua 72 bit của LZ78 trên mẫu; trang thành trang có hình, trần 30 (báo cáo mạch 3, B; báo cáo toàn bài P3); vòng 3: hình đặt 72 bit của LZ78 cạnh 90 bit của LZW và nói lý do: mã rẻ hơn nhưng nhiều mã trên chuỗi ngắn (báo cáo mạch 3 vòng 3).
- **Số đếm:** 28 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-11`. **Mục tiêu:** 3.

#### `lec11-s03-14` — Bài tập: LZW cho chuỗi `␣WED␣WE␣WEE␣WEB␣WET`

- **Mạch / bước:** mạch 3, bước 10 (Bài tập 11.3 của ghi chú).
- **Mục đích; việc của sinh viên:** chạy hai thuật toán trên chuỗi 19 ký tự; kiểm có lượt nào gặp mã chưa có.
- **Loại NT30:** đề bài, danh sách ba câu.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 11.3):** chuỗi 19 ký tự `␣WED␣WE␣WEE␣WEB␣WET`; mã byte $␣=32$, $\mathrm B=66$, $\mathrm D=68$, $\mathrm E=69$, $\mathrm T=84$, $\mathrm W=87$."
  - "(a) Chạy MÃ-HÓA-LZW: dãy mã và các mục thêm."
  - "(b) Giải mã bằng GIẢI-MÃ-LZW; lượt nào gặp mã chưa có?"
  - "(c) Số bit với mã 9 bit."
- **Hình:** không.
- **Ghi chú diễn giả:** lời giải: (a) mười hai mã 32, 87, 69, 68, 256, 69, 260, 261, 257, 66, 260, 84; mười một mục 256 = `␣W`, 257 = `WE`, 258 = `ED`, 259 = `D␣`, 260 = `␣WE`, 261 = `E␣`, 262 = `␣WEE`, 263 = `E␣W`, 264 = `WEB`, 265 = `B␣`, 266 = `␣WET`. (b) Không lượt nào gặp mã chưa có; mã 260 ở lượt 7 đã được thêm ở lượt 6. (c) $12\cdot9=108$ bit so với 152 bit thô. Gợi ý: mục 256 là `␣W`, dùng lại mỗi khi gặp `␣W`. Chuỗi theo Nelson và Gailly 1996, Chương 9. Nguồn: ghi chú Bài tập 11.3.
- **Nguồn trong ghi chú:** Bài tập 11.3 (cuối §3).
- **Quyết định:** thêm.
- **Số đếm:** 45 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** `lec-11-topic-11`. **Mục tiêu:** 3.

### Mạch 4 — Nén ảnh có ngưỡng sai số: biến đổi cosine rời rạc và lượng tử hóa (`#/4`, 16 trang, 27 phút)

Vòng đầy đủ của NT-DSFA-14 cho thuật toán chính của bài toán ảnh: ba tính chất (`s04-01`; `s04-02` đến `s04-04`: định nghĩa DCT, ví dụ năng lượng, rồi chứng minh giữ tổng bình phương), ý tưởng (`s04-05`), lượng tử hóa và mã hệ số (`s04-06`, `s04-07`), listing nén (`s04-08`) rồi chạy tay ▶ (`s04-09`, trả lời câu hỏi của `s04-06`), listing giải nén (`s04-10`), cài đặt (`s04-11`), tính đúng của mã hệ số (`s04-12`) và ý tưởng chứng minh cận sai số (`s04-13`), chi phí (`s04-14`), bài tập (`s04-15`). Khối chạy của mạch: khối CHEETAH.GS của Ví dụ 11.8, hàng 0 đã gặp ở `s01-09`.

#### `lec11-s04-00` — Nén ảnh có ngưỡng sai số: biến đổi cosine rời rạc và lượng tử hóa (trang tiêu đề mạch, điểm vào mạch 4)

- **Mặt trang:** "4." trong `span.strand-number`; `h2` "Nén ảnh có ngưỡng sai số: biến đổi cosine rời rạc và lượng tử hóa"; `p.strand-keys` "biến đổi cosine rời rạc · giữ tổng bình phương · bước lượng tử · mã loạt–biên độ · cận sai số". Không có `p.strand-lead` (NT-DSFA-17).
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 95 âm tiết):** Ý cốt lõi: ảnh chụp hiếm lặp đúng từng byte, nên làm tròn hệ số DCT và chứng minh sai số có cận. mạch 3 để lại giới hạn: ba bộ nén chuỗi chỉ dùng lại cụm khớp đúng từng byte, còn ảnh chụp có cụm khớp ngắn. Bài toán ảnh cho phép sai số $\varepsilon$. Mạch này đổi khối $8\times8$ thành 64 hệ số DCT, làm tròn mỗi hệ số theo bước $Q_{uv}$, chứng minh sai số khối không quá $\beta(q)+\tfrac12$ và đếm $8\,192$ phép nhân mỗi khối; con số này mở mạch 5.
- **Quyết định:** thêm; vòng 3: bỏ dòng dẫn, ý cốt lõi chuyển vào ghi chú diễn giả; dòng từ khóa liệt kê kiến thức của mạch bằng thuật ngữ của ghi chú, không số hay đối tượng của ví dụ (NT-DSFA-17, người dùng 2026-12-23). **Số đếm:** — (trang tiêu đề). **note-topic-id:** `lec-11-topic-12`. **Mục tiêu:** 4.

#### `lec11-s04-01` — Rút ngắn mọi ảnh buộc phải tái tạo sai

- **Mạch / bước:** mạch 4, bước 4 (tính chất thứ nhất, Mệnh đề 11.22).
- **Mục đích; việc của sinh viên:** đếm số ảnh và số chuỗi bit ngắn hơn; kết luận vì sao bài toán chỉ đòi sai số nhỏ.
- **Đầu vào; sản phẩm:** Mệnh đề 10.2 (`s01-02`); lý do của đặc tả khôi phục gần đúng.
- **Loại NT30:** phát biểu và một phép đếm (một dòng); tính chất thứ hai chuyển sang trang kế qua hình.
- **Mặt trang:**
  - "LZ77, 2 điểm mỗi bộ ba: ước $96\,000$ byte, gốc $64\,000$."
  - "**Mệnh đề.** $\varphi$ rút ngắn mọi ảnh $m$ điểm thì có $\psi(\varphi(x))\ne x$."
  - "$2^{8m}$ ảnh, $2^{8m}-1$ dòng ngắn hơn: hai ảnh chung dòng."
  - "**Kết luận:** chỉ đòi $E_{\mathrm{RMS}}\le\varepsilon$."
- **Hình:** không.
- **Ghi chú diễn giả:** có $2^{8m}$ ảnh nhưng chỉ $1+2+\cdots+2^{8m-1}=2^{8m}-1$ chuỗi bit ngắn hơn $8m$; theo nguyên lý Dirichlet, hai ảnh $x\ne x'$ có cùng $\varphi(x)$, và ảnh $\psi$ trả khác ít nhất một trong hai. Tính chất thứ hai đến từ dữ liệu: trên ảnh chụp, điểm kề nhau gần bằng nhau, nên một khối $8\times8$ gần với độ sáng trung bình cộng vài biến thiên chậm. Gọi năng lượng của khối $A$ là $\sum A_{\xi\eta}^2$; khi năng lượng dồn vào vài hệ số, các hệ số nhỏ ghi với bước lớn mà sai số vẫn nhỏ. Con số $96\,000$ giả định mỗi bộ ba mô tả 2 điểm ảnh (Tình huống 11.2); ảnh gốc $64\,000$ byte. Số dòng bit dài dưới $8m$ là $\sum_{k<8m}2^k=2^{8m}-1$. Nguồn: ghi chú Mệnh đề 11.22 và đoạn sau.
- **Nguồn trong ghi chú:** §4.1, Mệnh đề 11.22.
- **Quyết định:** thêm; vòng 1: dòng đầu nối giới hạn của nén từ điển trên ảnh (Tình huống 11.2) với mệnh đề; dòng "Kết luận:" nêu đặc tả gần đúng (báo cáo mạch 4, `s04-01`; báo cáo toàn bài, cầu 3→4); vòng 2: dòng đầu có mốc ảnh gốc và chữ "ước" (báo cáo toàn bài P2; báo cáo mạch 4, `s04-01`); vòng 3: dòng đầu nêu giả thiết của phép ước (Tình huống 11.2); ý "ít khớp đúng từng byte" đã ở ghi chú diễn giả của trang tiêu đề mạch (báo cáo toàn bài vòng 3).
- **Số đếm:** 38 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-12`. **Mục tiêu:** 4.

#### `lec11-s04-02` — Biến đổi cosine rời rạc (DCT) của một khối $8\times8$

- **Mạch / bước:** mạch 4, bước 4 (định nghĩa cần cho ví dụ `s04-03` và Mệnh đề 11.24, Định nghĩa 11.23; ý tưởng nén ở `s04-05`).
- **Mục đích; việc của sinh viên:** đọc định nghĩa; trên hình, nối hàng $u$ của $T$ với số lần đổi dấu; tính $F_{00}$ từ tổng khối.
- **Đầu vào; sản phẩm:** ma trận trực chuẩn (nhắc lại ở `s04-04`); $F_{00}=\tfrac18\sum A_{\xi\eta}$; tên DỊCH-MỨC, DCT-KHỐI, IDCT-KHỐI của listing `s04-08`.
- **Loại NT30:** cấu trúc (tám mẫu cosine) → hình; định nghĩa ở công thức.
- **Mặt trang:**
  - $$T_{u\xi}=\gamma(u)\cos\frac{(2\xi+1)u\pi}{16},\qquad F_{uv}=\sum_{\xi,\eta}\underbrace{A_{\xi\eta}}_{(1)}\,\underbrace{T_{u\xi}T_{v\eta}}_{(2)}$$
  - chú giải `.formula-legend`: "(1) điểm ảnh · (2) mẫu $(u,v)$"
  - "$\gamma(0)=1/\sqrt8$, $\gamma(u)=\tfrac12$ khi $u\ge1$; $F_{00}=\tfrac18\sum A_{\xi\eta}$."
  - "DỊCH-MỨC: $A=P-128$; DCT-KHỐI: $F=TAT^{\top}$; IDCT-KHỐI: $T^{\top}FT=A$."
  - "**Trực quan.** Khối giống mẫu $(u,v)$ thì $\lvert F_{uv}\rvert$ lớn."
- **Hình:** `dct-ham-co-so-slide.svg` (mục 5): bốn mẫu $8\times8$ tô xám theo $T_{u\xi}T_{v\eta}$, nhãn "(0,0) phẳng", "(0,1) đổi ngang", "(1,0) đổi dọc", "(7,7) bàn cờ"; mỗi mẫu dạng tích ngoài: bên trái một cột cao theo hàng $u$ của $T$, nhãn "hàng u, dọc"; phía trên một hàng cao theo hàng $v$, nhãn "hàng v, ngang". Luận điểm của hình là chú giải (2): $F_{uv}$ đo khối giống mẫu $(u,v)$ tới đâu.
- **Ghi chú diễn giả:** dịch mức (level shift) đưa điểm ảnh về $[-128;127]$. Biến đổi cosine rời rạc (discrete cosine transform, DCT): $F_{uv}=\sum_{\xi,\eta}T_{u\xi}A_{\xi\eta}T_{v\eta}$. Hàng 0 của $T$ là tám số $1/\sqrt8$, nên $F_{00}$ là tám lần độ sáng trung bình sau dịch mức. Hàng $u$ là mẫu cosine lấy tại tám điểm, đổi dấu $u$ lần. Phi ví dụ: bỏ $\gamma(u)$ cho các hàng vẫn vuông góc nhưng hàng 0 dài $\sqrt8$, và biến đổi không giữ tổng bình phương. Nguồn: ghi chú Định nghĩa 11.23, ví dụ, phi ví dụ, hình hàm cơ sở.
- **Nguồn trong ghi chú:** §4.1, Định nghĩa 11.23, hình `note-dct-ham-co-so.svg`.
- **Quyết định:** thêm; tên tiếng Anh xuống ghi chú diễn giả (tên mạch đã có "biến đổi cosine rời rạc"; bảng thuật ngữ mục 3 ghi lần đầu ở ghi chú diễn giả); vòng 1: tổng có nhãn số hạng cho biết $F_{uv}$ là gì (NT31; báo cáo mạch 4, `s04-02`); tên ba thủ tục của listing gắn với công thức; hình mẫu hai chiều thay tám cột một chiều; vòng 2: tiêu đề có "(DCT)"; IDCT-KHỐI viết $T^{\top}FT=A$; thêm "Trực quan." (ghi chú §4.1); hình dạng tích ngoài thay tám cột dưới mẫu, vì với $(0,1)$ cột hàng 0 phẳng mâu thuẫn nhãn "đổi ngang" (báo cáo mạch 4, `s04-02`; báo cáo toàn bài, mục 5.3).
- **Số đếm:** 26 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-12`. **Mục tiêu:** 4.

#### `lec11-s04-03` — Ví dụ: năng lượng của một khối CHEETAH.GS

- **Mạch / bước:** mạch 4, bước 2 của bài toán ảnh (ví dụ có số cho tính chất thứ hai, đứng trước chứng minh `s04-04`).
- **Mục đích; việc của sinh viên:** tính $F_{00}$ từ tổng điểm ảnh; đọc trên hình phần năng lượng của góc trên trái.
- **Đầu vào; sản phẩm:** Định nghĩa 11.23, Mệnh đề 11.24(c); $79{,}8\,\%$ ở một hệ số.
- **Loại NT30:** dữ liệu không gian → hình lưới.
- **Mặt trang:**
  - $$F_{00}=\frac{\sum P-64\cdot128}{8}=\frac{9\,680-8\,192}{8}=186$$
  - $$\textstyle\sum A_{\xi\eta}^2=\sum F_{uv}^2=43\,372;\qquad F_{00}^2=34\,596$$
  - "Một hệ số giữ $79{,}8\,\%$ năng lượng; 28 hệ số $u+v\ge8$ giữ $4{,}6\,\%$."
  - "**Trực quan.** Điểm kề gần bằng nhau: khối gần phẳng, năng lượng dồn vào $F_{00}$."
- **Hình:** `nang-luong-khoi-slide.svg` (mục 5): trái, khối $P$ $8\times8$ tô xám theo mức, nhãn "khối gần phẳng", "hàng 0: ví dụ RMS"; mũi tên "DCT"; phải, lưới $8\times8$ tô theo $F_{uv}^2$, ô $(0,0)$ "79,8 %", vùng $u+v\le2$ "84,9 %", vùng $u+v\ge8$ "4,6 %". Luận điểm của hình là dòng "Trực quan.".
- **Ghi chú diễn giả:** khối $P$ là khối của Nelson và Gailly 1996, Hình 11.9; hàng 0 là 140, 144, 147, 140, 140, 155, 179, 175. Tổng 64 điểm ảnh là $9\,680$. Hàng 0 của $F$ làm tròn: 186, $-18$, 15, $-9$, 23, $-9$, $-14$, $-19$; hàng 1: 21, $-34$, 26, $-9$, $-11$, 11, 14, 7. Sáu hệ số có $u+v\le2$ giữ $84{,}9\,\%$. 64 điểm ảnh gần ngang nhau thành một hệ số lớn và nhiều hệ số nhỏ. Nguồn: ghi chú VD 11.8.
- **Nguồn trong ghi chú:** §4.1, Ví dụ 11.8.
- **Quyết định:** thêm; ma trận $F$ đầy đủ chỉ ở ghi chú (64 số không đọc được ở cỡ chữ trang chiếu); hình mang thông điệp; vòng 1: ví dụ đứng trước chứng minh (báo cáo mạch 4, thứ tự ví dụ → tính chất); khối $P$ vẽ cạnh lưới năng lượng; dòng "Trực quan." nói vì sao năng lượng dồn (ghi chú, đoạn sau Mệnh đề 11.22); vòng 2: công thức ghi $\sum P$ để 9 680 có tên (báo cáo mạch 4, `s04-03`; báo cáo toàn bài, mục 5.3).
- **Số đếm:** 28 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-12`. **Mục tiêu:** 4.

#### `lec11-s04-04` — Ý tưởng chứng minh: DCT giữ tổng bình phương

- **Mạch / bước:** mạch 4, bước 4 (tính chất thứ hai, Mệnh đề 11.24), sau ví dụ `s04-03`.
- **Mục đích; việc của sinh viên:** theo bốn bước; chỉ ra bước nào dùng $\gamma(u)$.
- **Loại NT30:** bảng bước–lý do.
- **Mặt trang:**
  - "**Nhắc lại:** $X$ trực chuẩn: $XX^{\top}=I$; $\operatorname{tr}(XY)=\operatorname{tr}(YX)$; $\sum X_{ij}^2=\operatorname{tr}(XX^{\top})$."
  - "**Mệnh đề.** $TT^{\top}=I$; $T^{\top}FT=A$; $\sum F_{uv}^2=\sum A_{\xi\eta}^2$."
  - bảng `Bước | Lý do`: *tổng cosine* | $\sum_\xi\cos\frac{(2\xi+1)\mu\pi}{16}=0$, $1\le\mu\le15$ ; *tích hai hàng* | $\gamma(u)$ cho độ dài 1; hàng khác nhau vuông góc ; *đảo ngược* | $T^{\top}FT=(T^{\top}T)A(T^{\top}T)=A$ ; *tổng bình phương* | $\operatorname{tr}(FF^{\top})=\operatorname{tr}(AA^{\top}T^{\top}T)=\operatorname{tr}(AA^{\top})$
  - "**Kết luận:** lệch trên hệ số bằng lệch trên điểm ảnh."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** tổng cosine: nhân với $2\sin\theta$, $\theta=\mu\pi/16$, biến tích thành tổng, các số hạng giữa triệt tiêu, còn $\sin\mu\pi=0$. Tích hai hàng: $u=v=0$ cho $8\cdot\tfrac18=1$; $u=0<v$ cho tổng cosine bằng 0; $u,v\ge1$ dùng $2\cos\alpha\cos\beta=\cos(\alpha-\beta)+\cos(\alpha+\beta)$ với $2\le u+v\le14$. Với ma trận vuông, $TT^{\top}=I$ kéo theo $T^{\top}T=I$. Tổng bình phương dùng $\sum X_{ij}^2=\operatorname{tr}(XX^{\top})$ và $\operatorname{tr}(XY)=\operatorname{tr}(YX)$; cùng lập luận cho $T^{\top}GT$. DCT không mất thông tin và không rút ngắn khối: hệ số nằm trong $[-1\,024;1\,023]$, cần tới 11 bit (Nelson và Gailly 1996, Chương 11). Nguồn: ghi chú Mệnh đề 11.24 và chứng minh.
- **Nguồn trong ghi chú:** §4.1, Mệnh đề 11.24.
- **Quyết định:** thêm; bốn nhãn bước trùng ghi chú (GC29); vòng 1: "Nhắc lại:" ma trận trực chuẩn chuyển từ `s01-02` tới nơi dùng; dòng "Kết luận:" nói mệnh đề dùng vào đâu (báo cáo mạch 4, `s04-03` cũ); vòng 2: "Nhắc lại:" có $\sum X_{ij}^2=\operatorname{tr}(XX^{\top})$, mắt xích của bước *tổng bình phương* (báo cáo mạch 4, `s04-04`); vòng 3: hai đẳng thức viết tới vế cuối (báo cáo mạch 4 vòng 3).
- **Số đếm:** 45 (mô phỏng `deck_lint`; trần 50). **note-topic-id:** `lec-11-topic-12`. **Mục tiêu:** 4.

#### `lec11-s04-05` — Làm tròn thô hệ số tần số cao: nhiều số 0, ít bit

- **Mạch / bước:** mạch 4, bước 5 (ý tưởng của thuật toán nén theo khối: đường ống).
- **Mục đích; việc của sinh viên:** đọc đường ống; chỉ ra hàm duy nhất ở hàng dưới không đảo được hàm trên.
- **Đầu vào; sản phẩm:** DCT (`s04-02`); bốn hàm nén, bốn hàm giải nén, tên như listing.
- **Loại NT30:** quá trình → hình.
- **Mặt trang:**
  - "**Bit:** hệ số nhỏ thành 0, số 0 ghi gộp thành loạt."
  - "**Sai số:** hệ số lệch tối đa nửa bước; DCT giữ nguyên độ lệch."
- **Hình:** `duong-ong-slide.svg` (mục 5): trước ô DỊCH-MỨC một dải ảnh nhỏ, nhãn "chỉ nhớ 8 hàng", cắt thành ô vuông, nhãn "khối 8×8"; hàng nén DỊCH-MỨC → DCT-KHỐI → LƯỢNG-TỬ → GHI-HỆ-SỐ, dưới bốn ô bốn ảnh nhỏ của khối mẫu: "gần phẳng" (khối $P$), "dồn góc" (lưới năng lượng), "nhiều số 0" (30 ô khác 0), "dòng bit" (205 bit); hàng giải nén ĐỌC-HỆ-SỐ → GIẢI-LƯỢNG-TỬ → IDCT-KHỐI → CỘNG-128-LÀM-TRÒN-CẮT; ô LƯỢNG-TỬ viền đậm "mất dữ liệu". Mọi nhãn ≤ 5 âm tiết.
- **Ghi chú diễn giả:** mỗi hàm ở hàng dưới đảo ngược hàm đứng trên nó, trừ LƯỢNG-TỬ. So với nén chuỗi: tương tự ở chỗ dòng nén là dãy mã cỡ biến thiên, khác ở chỗ trước khi ghi, dữ liệu được biến đổi và làm tròn. Hệ số tần số cao vốn nhỏ và ít ảnh hưởng tới mắt, nên được chia cho bước lớn hơn và phần lớn thành 0 (Nelson và Gailly 1996, Chương 11). Nguồn: ghi chú §4.2, hình đường ống.
- **Nguồn trong ghi chú:** §4.2, đoạn mở đầu và hình `note-jpeg-duong-ong.svg`.
- **Quyết định:** thêm; ý tưởng nằm ở tiêu đề dạng câu (11 âm tiết); vòng 1: tiêu đề nêu ý tưởng; hai dòng nói nguồn tiết kiệm bit và nguồn sai số (báo cáo mạch 4, `s04-05`); tên hàm ở hình, $\tilde F=Q\hat F$ ở `s04-06`; vòng 2: hình có dải 8 hàng cắt thành khối (lý do chia khối là đề bài chỉ giữ một dải 8 hàng) và bốn ảnh nhỏ của khối mẫu; dòng "Sai số:" nói DCT giữ độ lệch, "mất dữ liệu" đã ở hình (báo cáo mạch 4, `s04-05`); vòng 3: nhãn "chỉ nhớ 8 hàng" nói vì sao xử lý theo dải và khối (ràng buộc bộ nhớ của bài toán ảnh) (báo cáo mạch 4 vòng 3).
- **Số đếm:** 26 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-13`. **Mục tiêu:** 4.

#### `lec11-s04-06` — Lượng tử hóa: chia cho bước rồi làm tròn

- **Mạch / bước:** mạch 4, Định nghĩa 11.25; câu hỏi của mạch (NT33).
- **Mục đích; việc của sinh viên:** đọc ba số hạng; dự đoán $\hat F_{01}$ với $q=2$ (lời giải ở bước *lượng tử* của `s04-09`); nói vì sao bước tăng theo $u+v$.
- **Đầu vào; sản phẩm:** $F$ (`s04-03`); câu hỏi của mạch, lời giải ở `s04-09`.
- **Loại NT30:** công thức cộng một phép tính mỗi dòng.
- **Mặt trang:**
  - $$\hat F_{uv}=\operatorname{round}\!\Big(\frac{\underbrace{F_{uv}}_{(1)}}{\underbrace{\tD{Q_{uv}}}_{(2)}}\Big),\qquad \tD{Q_{uv}}=1+(1+\underbrace{u+v}_{(3)})\,q,\qquad \tilde F_{uv}=\tD{Q_{uv}}\,\hat F_{uv}$$
  - `.formula-legend`: "(1) hệ số · (2) bước lượng tử · (3) tần số"
  - "**Trực quan.** Hệ số tần số cao vốn nhỏ, mắt ít thấy: bước lớn, phần lớn thành 0."
  - "**Câu hỏi:** $q=2$, $F_{01}=-18$: $\hat F_{01}$ là $-3$, $-4$ hay $-3{,}6$?"
- **Hình:** không.
- **Ghi chú diễn giả:** ma trận lượng tử (quantization matrix) có bước lượng tử $Q_{uv}$ tăng theo $u+v$, nên hệ số tần số cao chia cho bước lớn. Lượng tử hóa (quantization), giải lượng tử (dequantization). Phương án $-3$ là cắt cụt thương, như phép chia nguyên: $\tilde F_{01}=-15$, lệch 3, vượt nửa bước; phương án $-3{,}6$ không phải số nguyên nên không ghi được bằng mã hệ số. Mọi $F_{01}$ trong $(-22{,}5;-17{,}5]$, chẳng hạn $-18$ và $-21$, cho cùng $\hat F_{01}=-4$: lượng tử hóa là ánh xạ nhiều–một, bước làm mất dữ liệu. Câu tự kiểm tra 2 của §4: $F_{uv}=7$, $Q_{uv}=14$ cho $\hat F_{uv}=1$, lệch đúng nửa bước. Nguồn: ghi chú Định nghĩa 11.25, ví dụ, phi ví dụ.
- **Nguồn trong ghi chú:** §4.2, Định nghĩa 11.25 và hai đoạn sau.
- **Quyết định:** thêm; câu hỏi của mạch 4 theo `outline.md` §4.2; ba nhãn số hạng và dòng "Trực quan." theo NT31 (cổng, mục 15); $q$ đã có từ `s01-08`; vòng 1: lời giải chuyển sang bước *lượng tử* của ví dụ `s04-09` (NT33: câu hỏi là một bước của ví dụ, hiện ở bước kế); "Trực quan." nói vì sao bước tăng theo $u+v$ (ghi chú §4.2; báo cáo mạch 4, `s04-06`); quy tắc làm tròn nửa xa số 0 ở `s04-11`.
- **Số đếm:** 38 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-13`. **Mục tiêu:** 4.

#### `lec11-s04-07` — Thứ tự zigzag và mã loạt–biên độ

- **Mạch / bước:** mạch 4, Định nghĩa 11.26 (mã hệ số).
- **Mục đích; việc của sinh viên:** đọc đường zigzag trên hình; ghi mã của $62$, $-4$ và ba số 0.
- **Đầu vào; sản phẩm:** $\hat F$; ba mã 10, 7, 6 bit.
- **Loại NT30:** đường đi trên lưới → hình; mã ở bảng.
- **Mặt trang:**
  - bảng `Đoạn | $\kappa$ | Tiền tố | Biên độ | Bit`: $62=186/3$ | 6 | $\mathtt{1011}$ | $\mathtt{111110}$ | 10 ; $-4$ | 3 | $\mathtt{1000}$ | $\mathtt{011}$ | 7 ; $0,0,0$ | — | $\mathtt{00}$ | $\mathtt{0010}$ | 6
  - "Tiền tố $\kappa+1$ (3 bit) khi $\kappa<3$, $\kappa+5$ (4 bit) khi $\kappa\ge3$; số âm: $h+2^\kappa-1$."
  - "$\kappa$: số bit của $\lvert h\rvert$; loạt: `00`, rồi $r-1$."
- **Hình:** `zigzag-ma-he-so-slide.svg` (mục 5): lưới $8\times8$ tô nền nhạt theo $F_{uv}^2$ của `s04-03` (cùng thang xám), nhãn "nhiều năng lượng" ở góc trên trái, "gần 0" ở góc dưới phải; đường zigzag đánh số ô 1–10, mũi tên dọc đường đi "số 0 dồn cuối"; nhãn "s chẵn: lên", "s lẻ: xuống" trên hai đường chéo, "DC = F₀₀" ở ô 1, "AC" ở ô 2; trong bảng, nhãn "4 bit" trên ô `0010`, "bit đầu 1: dương" trên ô `111110`, "bit đầu 0: âm" trên ô `011`, cạnh cột tiền tố hai nhãn "00: loạt", "01 hay 1: số". Mọi nhãn ≤ 5 âm tiết.
- **Ghi chú diễn giả:** thứ tự zigzag (zigzag order) xếp 64 ô theo đường chéo $s=u+v$ tăng, $s$ chẵn đi từ dưới trái lên trên phải, $s$ lẻ đi ngược lại: $(0,0)$, $(0,1)$, $(1,0)$, $(2,0)$, $(1,1)$, $(0,2)$, …; $F_{00}$ là hệ số DC, 63 hệ số còn lại là hệ số AC. Loạt $r$ số 0, $1\le r\le16$. Số $h\ne0$ có $\kappa$ bit ở dạng nhị phân của $\lvert h\rvert$: tiền tố 3 bit của $\kappa+1$ khi $\kappa<3$, 4 bit của $\kappa+5$ khi $\kappa\ge3$; biên độ là $h$ khi $h>0$, $h+2^\kappa-1$ khi $h<0$: $-4+7=3$, `011`. Mã loạt bắt đầu bằng `00`, mã số $\kappa<3$ bằng `01`, mã số $\kappa\ge3$ bằng `1`, nên bộ đọc biết loại mã từ các bit đầu. Nguồn: ghi chú Định nghĩa 11.26 và ba ví dụ.
- **Nguồn trong ghi chú:** §4.2, Định nghĩa 11.26.
- **Quyết định:** thêm; quy tắc tiền tố đủ ở ghi chú diễn giả, mặt trang giữ ba ví dụ; vòng 1: quy tắc tiền tố, biên độ số âm và mã loạt lên mặt trang để sinh viên tự mã được (báo cáo mạch 4, `s04-07`: "không rút ra được"); cột $\kappa$ và $62=186/3$ nối với `s04-03`; vòng 2: nền lưới theo năng lượng và mũi tên "số 0 dồn cuối" cho thấy vì sao đi zigzag; nhãn "4 bit" cho biên độ của mã loạt (báo cáo mạch 4, `s04-07`; báo cáo toàn bài, mục 5.3); vòng 3: nhãn quy tắc đọc dấu và loại mã, nửa còn thiếu của Mệnh đề 11.28(b) (báo cáo mạch 4 vòng 3).
- **Số đếm:** 30 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-13`. **Mục tiêu:** 4.

#### `lec11-s04-08` — Thuật toán: nén ảnh theo khối

- **Mạch / bước:** mạch 4, bước 6 (listing nén, Thuật toán 11.27).
- **Mục đích; việc của sinh viên:** đọc đủ bước; chỉ ra bộ đếm loạt $r$ mang từ khối này sang khối sau.
- **Đầu vào; sản phẩm:** `s04-05` đến `s04-07`; chạy được *dịch mức*, *biến đổi*, *lượng tử*, *ghi hệ số* ở `s04-09`.
- **Loại NT30:** listing hai cột (8 và 8 dòng).
- **Mặt trang:**
  - "**Nhắc lại:** DCT-KHỐI: tổng kép; LƯỢNG-TỬ: $\operatorname{round}(F/Q)$."
  - "**Đầu vào:** ảnh $m_{\mathrm h}\times m_{\mathrm w}$, cạnh bội của 8; $q\ge1$."
  - "**Đầu ra:** dòng bit."

```
NÉN-ẢNH(x, q)
  ghi q, m_h, m_w; r ← 0
  với mỗi khối P, theo dải 8 hàng:
    A ← DỊCH-MỨC(P)  ▷ dịch mức
    F ← DCT-KHỐI(A)  ▷ biến đổi
    F̂ ← LƯỢNG-TỬ(F, q) ▷ lượng tử
    r ← GHI-HỆ-SỐ(F̂, r)
  nếu r > 0: GHI-LOẠT(r) ▷ cuối
```

```
GHI-HỆ-SỐ(F̂, r)  ▷ ghi hệ số
  với h theo zigzag:
    nếu h = 0: r ← r + 1
      nếu r = 16:
        GHI-LOẠT(16); r ← 0
    ngược lại:
      nếu r > 0:
        GHI-LOẠT(r); r ← 0
      ghi mã của h
  trả r
```

  - "GHI-LOẠT: `00` rồi 4 bit $r-1$."

- **Hình:** không (listing).
- **Ghi chú diễn giả:** DCT-KHỐI tính $F_{uv}$ theo tổng kép của Định nghĩa 11.23. Khối toàn số 0 không ghi gì riêng; 64 số 0 của nó chỉ tăng bộ đếm loạt. Dừng sau $m_{\mathrm h}m_{\mathrm w}/64$ khối. Bộ đếm loạt mang qua ranh giới khối, nên một loạt số 0 cuối khối nối với loạt đầu khối sau; sau khối cuối, nếu $r>0$, ghi một mã loạt. Nguồn: ghi chú Thuật toán 11.27.
- **Nguồn trong ghi chú:** §4.2, Thuật toán 11.27 (phần nén).
- **Quyết định:** thêm; tách nén và giải nén thành hai trang để mỗi cột ≤ 14 dòng (NT-DSFA-14, mật độ trang listing); vòng 1: dòng "Nhắc lại:" nối hai hàm với `s04-02`, `s04-06` (báo cáo mạch 4, `s04-08`); vòng 2: hàm con GHI-LOẠT có tên, trùng `ghi_loat` của gói mã (GC29); một dòng dưới listing nhắc mã loạt của trang zigzag; "ghi mã của $h$" giữ vì gói mã không có hàm riêng (báo cáo mạch 4, `s04-08`); vòng 3: mỗi dòng ≤ 34 ký tự (vòng 3): nhãn *ghi hệ số* ở dòng tiêu đề GHI-HỆ-SỐ, hai lệnh GHI-LOẠT xuống dòng riêng (cột phải 10 dòng).
- **Số đếm:** 26 (mô phỏng `deck_lint`; trần 40; `<pre>` không tính). **note-topic-id:** `lec-11-topic-13`. **Mục tiêu:** 4.

#### `lec11-s04-09` — Ví dụ: nén khối CHEETAH.GS với $q=2$ ▶

- **Mạch / bước:** mạch 4, bước 6 (chạy tay ngay sau listing; ví dụ tính tay của mạch, NT23).
- **Mục đích; việc của sinh viên:** chạy bốn nhãn; đếm ô khác 0; cộng số bit.
- **Đầu vào; sản phẩm:** $F$ (`s04-03`), $Q_{uv}=3+2(u+v)$; 205 bit.
- **Loại NT30:** trạng thái lưới đổi theo bước → hình lớp cộng bảng.
- **Mặt trang:**
  - bảng `Bước | Kết quả`: *dịch mức* | $A=P-128$, $A_{00}=12$ ; *biến đổi* | $F_{00}=186$, $F_{01}=-18$ ; *lượng tử* | $186/3=62$; $F_{01}$: $-18/5\mapsto-4$, lệch $2\le2{,}5$; cắt cụt: $-3$, lệch 3 ; *ghi hệ số* | 30 mã số 139 bit, 10 mã loạt 60 bit; trả $r=9$ ; tổng | thêm loạt 9: 205 bit, so với 512
- **Hình:** `zigzag-khoi-run-0..3.svg` (mục 5): lớp 0 khối $P$ tô xám, nhãn "khối gần phẳng"; lớp 1 lưới năng lượng của `s04-03`, ô $(0,0)$ "186"; lớp 2 30 ô khác 0 tô cam, hai khung trục số cạnh nhau: khung 1 quanh $-20$: vạch $-22{,}5$, $-17{,}5$, khoảng giữa tô nhạt, nhãn "nhiều–một"; chấm $-18$, nhãn "−18 ↦ −4", "lệch 2 ≤ 2,5"; chấm $-21$, nhãn "cũng ↦ −4"; khung 2 cho hệ số tần số cao $F_{76}=-6$: ô quanh 0 rộng 29, vạch $-14{,}5$, $14{,}5$, nhãn "Q = 29", "−6 ↦ 0". Lớp 3 đường zigzag; dưới lưới dải 15 ô theo thứ tự zigzag, hàng "h": 62, −4, 4, −1, −5, 2, −1, 3, −3, −1, 0, 0, 0, −1, 2; hàng "r": 0 ở vị trí 1–10, 1, 2, 3 ở vị trí 11–13, 0 ở 14–15; ngoặc trên vị trí 11–13 "r tăng", ô 14 viền đậm "ghi loạt 3"; sau "…", ô 55 viền đậm "vị trí 55", ô 56–64 có r = 1 … 9, nhãn "trả r = 9". Mọi nhãn ≤ 5 âm tiết.
- **Bố cục hình:** trái là bảng năm hàng; phải, trên cùng, khối $P$ nhỏ (lớp 0) rồi mũi tên "DCT" tới lưới hệ số $8\times8$; lớp 1 tô nền lưới theo năng lượng, lớp 2 tô cam 30 ô khác 0 và lớp 3 vẽ zigzag trên cùng lưới đó; hai khung trục số của lớp 2 xếp dọc cạnh lưới; dải 15 ô và đoạn "… 55 … 64" của lớp 3 dưới lưới. Miền điểm ảnh và miền hệ số không chồng nhau.
- **Fragment:** bốn bước theo nhãn listing: *dịch mức* (chỉ hàng bảng; lưới lớp 0 đứng sẵn), *biến đổi*, *lượng tử*, *ghi hệ số*, mỗi bước sau một hàng bảng và một lớp hình; hàng tổng hiện cùng bước 4.
- **Ghi chú diễn giả:** *dịch mức* cho $A=P-128$; $P_{00}=140$ nên $A_{00}=12$. $Q_{00}=3$, $Q_{01}=Q_{10}=5$, $Q_{11}=7$, $Q_{77}=31$. Thêm hai ô: $-34{,}09/7\approx-4{,}87\mapsto-5$; $-18{,}94/17\approx-1{,}11\mapsto-1$. Dãy zigzag mở đầu 62, $-4$, 4, $-1$, $-5$, 2, $-1$, 3, $-3$, $-1$, 0, 0, 0, $-1$, 2; số khác 0 cuối ở vị trí 55, sau nó 9 số 0, ghi khi khối sau mở bằng số khác 0. $205/64=3{,}20$ bit mỗi điểm. Ghi theo từng hàng tốn 199 bit: cùng 30 mã số, nhưng thứ tự hàng gom 34 số 0 thành 10 loạt, zigzag thành 11. 139 bit của 30 mã số cộng 10 mã loạt 6 bit trong khối cộng loạt cuối 9 số 0 (6 bit): $139+60+6=205$. Cắt cụt cho $-3$, lệch 3, vượt nửa bước $2{,}5$. Bước nhỏ ở tần số thấp giữ số, bước 29 ở $(7,6)$ đưa $-6$ về 0 (ghi chú Ví dụ 11.8, Định nghĩa 11.25). Trên khối này, ghi theo hàng tốn 199 bit, ít hơn zigzag 6 bit (ghi chú §4.2): zigzag tốt trên khối điển hình, không tốt trên mọi khối. Nguồn: ghi chú VD 11.9, hình zigzag.
- **Nguồn trong ghi chú:** §4.2, Ví dụ 11.9, hình `note-zigzag-khoi-luong-tu.svg`.
- **Quyết định:** thêm; vòng 1: bước *lượng tử* trả lời câu hỏi của `s04-06` (lệch so với nửa bước, khung trục số); ô *ghi hệ số* nói GHI-HỆ-SỐ trả $r=9$, hàng tổng nói mã loạt cuối (báo cáo mạch 4, `s04-09`; ghi chú VD 11.9, `ghi_he_so` phát 40 mã và trả 9); vòng 2: lớp 3 có vết $r$ từng vị trí zigzag tới "trả r = 9"; hàng *ghi hệ số* có số bit để cộng ra 205; hàng *lượng tử* có lời giải phương án cắt cụt; lớp 2 có điểm $-21$ cùng ảnh $-4$ (nhiều–một, ghi chú §4.2) và khung thứ hai $F_{76}=-6$, $Q_{76}=29$ (báo cáo mạch 4, `s04-09`; báo cáo toàn bài H5'); vòng 3: ghi rõ bố cục để không chồng miền điểm ảnh lên miền hệ số (báo cáo mạch 4 vòng 3).
- **Số đếm:** 29 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-13`. **Mục tiêu:** 4.

#### `lec11-s04-10` — Thuật toán: giải nén ảnh theo khối

- **Mạch / bước:** mạch 4, bước 6 (listing giải nén, thuật toán phụ, vòng rút gọn).
- **Mục đích; việc của sinh viên:** đọc đủ bước; chỉ ra mã loạt đặt $r$ mà chưa thêm số nào.
- **Đầu vào; sản phẩm:** `s04-08`, `s04-09`; khối mẫu đọc lại đúng $\hat F$.
- **Loại NT30:** listing một cột, hai thủ tục xếp chồng (7 + 7 = 14 dòng; dòng *giải lượng tử* dài 46 ký tự).
- **Mặt trang:**
  - "**Đầu vào:** dòng bit."
  - "**Đầu ra:** ảnh $y$."
  - "**Nhắc lại:** GIẢI-LƯỢNG-TỬ: $\tilde F=Q\hat F$; IDCT-KHỐI: $T^{\top}\tilde FT$; cắt về $[0;255]$."

```
GIẢI-NÉN-ẢNH(dòng bit)
  đọc q, m_h, m_w; r ← 0
  với mỗi khối:
    (F̂, r) ← ĐỌC-HỆ-SỐ(r)  ▷ đọc hệ số
    F̃ ← GIẢI-LƯỢNG-TỬ(F̂, q)  ▷ giải lượng tử
    Ã ← IDCT-KHỐI(F̃)  ▷ biến đổi ngược
    ghi CỘNG-128-LÀM-TRÒN-CẮT(Ã) vào y
```

```
ĐỌC-HỆ-SỐ(r)
  lặp tới khi đủ 64 số:
    nếu r > 0: thêm 0; r ← r − 1
    ngược lại: đọc một mã
      mã loạt: r ← độ dài loạt
      mã số: thêm số đó
  trả (F̂, r)
```

  - "Khối mẫu: sau vị trí 55, $r=9$: thêm 9 số 0."
- **Hình:** không (listing).
- **Ghi chú diễn giả:** GIẢI-LƯỢNG-TỬ cho $\tilde F=Q\hat F$; IDCT-KHỐI tính $T^{\top}\tilde FT$; CỘNG-128-LÀM-TRÒN-CẮT làm tròn $\tilde A_{\xi\eta}+128$ rồi cắt về $[0;255]$. Số 0 còn nợ $r$ chuyển sang lần gọi sau. Khối mẫu: hàng 0 của $\tilde F$ là 186, $-20$, 14, $-9$, 22, $-13$, $-15$, $-17$; hàng 0 của $\tilde P$ là hàng tái tạo ở `s01-09`. Sau làm tròn và cắt, $E_{\mathrm{RMS}}(P,\tilde P)=4{,}21$; điểm lệch nhiều nhất lệch 11 mức. Nguồn: ghi chú Thuật toán 11.27 (phần giải nén), VD 11.9 (giải nén, sai số).
- **Nguồn trong ghi chú:** §4.2, Thuật toán 11.27, Ví dụ 11.9.
- **Quyết định:** thêm; vòng 1: listing ghi rõ ảnh ra $y$ và tham số; dòng định nghĩa CỘNG-128-LÀM-TRÒN-CẮT; dòng chạy tay ĐỌC-HỆ-SỐ trên đuôi khối mẫu thay số $4{,}18$ (đã ở `s04-13`) (báo cáo mạch 4, `s04-10`); hàng thứ hai của vết đọc giả định không thêm (mục 17); vòng 3: dòng "Nhắc lại:" gọi lại GIẢI-LƯỢNG-TỬ, IDCT-KHỐI; CỘNG-128-LÀM-TRÒN-CẮT tự mang nghĩa qua tên, khoảng cắt ở dòng này; dòng chạy tay rút gọn, $r=0$ trả về ở ghi chú diễn giả (báo cáo toàn bài vòng 3).
- **Số đếm:** 28 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-13`. **Mục tiêu:** 4.

#### `lec11-s04-11` — Cài đặt nén theo khối: điểm cần lưu ý

- **Mạch / bước:** mạch 4, bước 7 (cài đặt; không mã trên mặt trang).
- **Mục đích; việc của sinh viên:** nêu bốn chỗ dễ sai; đối chiếu với `nen_anh.py`.
- **Loại NT30:** danh sách bốn mục.
- **Mặt trang:**
  - "Python: `round(2.5)` là 2; cần xa số 0."
  - "Bộ đếm loạt mang sang khối sau."
  - "Sau IDCT: làm tròn, cắt về $[0;255]$."
  - "Chia nguyên cắt cụt: lệch gần trọn bước."
- **Hình:** không.
- **Ghi chú diễn giả:** hàm `lam_tron` của gói mã làm tròn phần lẻ $\tfrac12$ xa số 0 như Định nghĩa 11.25; `round(2.5)` của Python trả 2. Bảng `ZIGZAG` liệt kê 64 ô theo thứ tự zigzag. `ghi_he_so` trên khối mẫu phát 40 mã và trả bộ đếm loạt 9; thêm mã loạt cuối được 205 bit, và `doc_he_so` đọc lại đúng $\hat F$. DCT.C của Nelson và Gailly lượng tử bằng phép chia nguyên (hàm `WriteDCTData`); khi đó Mệnh đề 11.28(a) chỉ cho $\lvert F_{uv}-\tilde F_{uv}\rvert<Q_{uv}$, và cận của Định lý 11.29 nhân đôi. JPEG ghi hệ số DC bằng hiệu với hệ số DC của khối trước, rồi nén các mã bằng mã Huffman hoặc mã số học (Nelson và Gailly 1996, Chương 11). `round` của Python làm tròn phần lẻ $\tfrac12$ về số chẵn. Nguồn: ghi chú §4.3, Nhận xét 11.31.
- **Nguồn trong ghi chú:** §4.3; Nhận xét 11.31.
- **Quyết định:** thêm; vòng 1: dòng 4 nêu hậu quả đo được của phép chia nguyên (Nhận xét 11.31; báo cáo mạch 4, `s04-11`).
- **Số đếm:** 30 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-14`. **Mục tiêu:** 4.

#### `lec11-s04-12` — Tính đúng: mã hệ số đọc lại đúng

- **Mạch / bước:** mạch 4, bước 8 (bảo đảm thứ nhất, Mệnh đề 11.28(b)).
- **Mục đích; việc của sinh viên:** theo bất biến qua năm hàng; chỉ ra hàng nào cần bộ đếm loạt mang qua khối.
- **Đầu vào; sản phẩm:** GHI-HỆ-SỐ, ĐỌC-HỆ-SỐ (`s04-08`, `s04-10`), mã hệ số (`s04-07`); ĐỌC-HỆ-SỐ trả đúng $\hat F$.
- **Loại NT30:** bảng khởi tạo–duy trì–kết thúc.
- **Mặt trang:**
  - "**Mệnh đề.** ĐỌC-HỆ-SỐ trả đúng $\hat F$ mọi khối."
  - "**Bất biến:** mã đã ghi cộng $r$ số 0 nợ bằng dãy đã duyệt."
  - bảng `Bước | Lý do`: khởi tạo | $r=0$ ; số 0 | $r$ tăng; 16: ghi loạt ; số khác 0 | ghi loạt $r$, mã số ; đọc lại | `00` loạt, `01`/`1` số; tiền tố: $\kappa$ ; qua khối | giữ $r$; cuối ảnh: ghi
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** mã đọc được: mã loạt bắt đầu bằng `00`, mã số $\kappa<3$ bằng `01`, mã số $\kappa\ge3$ bằng `1`; $\lvert\hat F_{uv}\rvert\le512$ nên $\kappa\le10$, tiền tố $\kappa+5\le15$ vừa 4 bit; số dương có bit biên độ đầu 1, số âm 0. Cả dòng: nối các dãy zigzag của $K$ khối thành $64K$ số; mỗi mã loạt khai triển thành $r$ số 0, và bộ đếm $r$ của ĐỌC-HỆ-SỐ mang loạt qua ranh giới khối như bộ đếm của GHI-HỆ-SỐ. Trên khối mẫu, GHI-HỆ-SỐ trả $r=9$; mã loạt 9 ghi khi khối sau mở bằng số khác 0 hoặc sau khối cuối. Nguồn: ghi chú Mệnh đề 11.28(b) và chứng minh.
- **Nguồn trong ghi chú:** §4.4, Mệnh đề 11.28(b).
- **Quyết định:** thêm; vòng 1: tách phần đọc lại đúng thành trang tính đúng riêng có bất biến của GHI-HỆ-SỐ (báo cáo mạch 4: bảng cũ trộn hai bảo đảm); trang cận sai số chuyển sang `s04-13`; vòng 2: hàng cuối nói $r$ mang qua khối và ghi ở cuối ảnh (báo cáo mạch 4, `s04-12`); vòng 3: hàng *đọc lại* nêu quy tắc tách loại mã, khớp nhãn hình của trang mã hệ số (báo cáo mạch 4 vòng 3).
- **Số đếm:** 49 (mô phỏng `deck_lint`; trần 50). **note-topic-id:** `lec-11-topic-15`. **Mục tiêu:** 4.

#### `lec11-s04-13` — Ý tưởng chứng minh: sai số khối không vượt $\beta(q)$

- **Mạch / bước:** mạch 4, bước 8 (bảo đảm thứ hai, công thức trung tâm của mạch: Mệnh đề 11.28(a), Định lý 11.29).
- **Mục đích; việc của sinh viên:** đọc hai vế của cận; thay số với $q=2$; nói bước nào cần làm tròn thay cắt cụt.
- **Loại NT30:** công thức có nhãn số hạng (NT31) cộng bảng bước–lý do.
- **Mặt trang:**
  - $$E_{\mathrm{RMS}}(A,\tilde A)=\underbrace{\sqrt{\tfrac1{64}\textstyle\sum_{u,v}(F_{uv}-\tilde F_{uv})^2}}_{(1)}\le\underbrace{\tfrac12\sqrt{\tfrac1{64}\textstyle\sum_{u,v}\tD{Q_{uv}}^2}}_{(2)}=\beta(q)$$
  - chú giải `.formula-legend`: "(1) sai số hệ số · (2) RMS nửa bước"
  - "$q=2$: $\beta(2)\approx9{,}10$, $4{,}18\le\beta(2)$; sau cắt $4{,}21\le9{,}60$."
  - bảng `Bước | Lý do`: *đẳng thức* | $A-\tilde A=T^{\top}(F-\tilde F)T$; $T$ trực chuẩn ; *bất đẳng thức* | làm tròn: lệch $\le\tD{Q_{uv}}/2$ ; *làm tròn và cắt* | thêm tối đa $\tfrac12$
  - "**Trực quan.** Hệ số lệch tối đa nửa bước; $\beta(q)+\tfrac12\le\varepsilon$: cả ảnh đạt."
- **Hình:** không (công thức, bảng).
- **Đầu vào; sản phẩm:** Mệnh đề 11.24 (`s04-04`), Định nghĩa 11.25 (`s04-06`); $4{,}18\le9{,}10$.
- **Ghi chú diễn giả:** giả thiết: $F=TAT^{\top}$ và $\tilde A=T^{\top}\tilde FT$ tính trên số thực, $Q_{uv}=1+(1+u+v)q$. Nửa bước: $\lvert z-\operatorname{round}(z)\rvert\le\tfrac12$ với $z=F_{uv}/Q_{uv}$; mỗi giá trị $h$ của $\hat F_{uv}$ ứng với đúng một khoảng dài $Q_{uv}$ quanh $hQ_{uv}$; $\hat F_{uv}=0$ khi $\lvert F_{uv}\rvert<Q_{uv}/2$. Đẳng thức: $A-\tilde A=T^{\top}(F-\tilde F)T$, và Mệnh đề 11.24(c) giữ tổng bình phương. Bất đẳng thức cần làm tròn, vì cắt cụt chỉ cho lệch dưới $Q_{uv}$. Làm tròn và cắt: cắt về $[0;255]$ không đưa điểm ảnh xa giá trị gốc hơn; làm tròn thêm tối đa $\tfrac12$ mỗi điểm, bất đẳng thức tam giác cho chuẩn Euclid của véc-tơ 64 sai số. $\beta(1)\approx4{,}78$, $\beta(3)\approx13{,}41$. Cận chỉ đạt khi mọi hệ số lệch đúng nửa bước; khối mẫu có sai số chưa bằng một nửa cận; sau làm tròn và cắt, $E_{\mathrm{RMS}}(P,\tilde P)=4{,}21$. Bình phương RMS của ảnh là trung bình bình phương RMS của các khối, nên cận cho mọi khối là cận cho ảnh. Mọi khối đạt ngưỡng thì cả ảnh đạt, vì RMS bình phương của ảnh là trung bình RMS bình phương của các khối. Nguồn: ghi chú Mệnh đề 11.28(a), Định lý 11.29 và chứng minh.
- **Nguồn trong ghi chú:** §4.4, Mệnh đề 11.28(a), Định lý 11.29.
- **Quyết định:** thêm; vòng 1: định lý và bảng bước–lý do gộp một trang "Ý tưởng chứng minh:" (trần 50, NT-DSFA-16 (c)), ba nhãn bước trùng ghi chú (GC29); "Trực quan." nói cận dùng vào ngưỡng $\varepsilon$ (báo cáo mạch 4, `s04-12`, `s04-13`); vòng 2: "Trực quan." nói cả ảnh đạt ngưỡng (RMS² của ảnh là trung bình RMS² các khối) (báo cáo mạch 4, `s04-13`); vòng 3: hàng *đẳng thức* nối dấu "=" với Mệnh đề 11.24 qua độ lệch; dòng số đưa cặp $4{,}21\le9{,}60$ lên trang; công thức $\beta(2)$ với $\sum Q_{uv}^2$ chờ ghi chú (mục 21) (báo cáo mạch 4 vòng 3).
- **Số đếm:** 48 (mô phỏng `deck_lint`; trần 50). **note-topic-id:** `lec-11-topic-15`. **Mục tiêu:** 4.

#### `lec11-s04-14` — Chi phí: nén theo khối

- **Mạch / bước:** mạch 4, bước 8 (Mệnh đề 11.30); giới hạn mở mạch 5.
- **Mục đích; việc của sinh viên:** đếm $64\cdot64\cdot2$; thay $m=64\,000$.
- **Loại NT30:** công thức có nhãn số hạng cộng danh sách chi phí.
- **Mặt trang:**
  - "**Mô hình:** phép nhân."
  - $$\underbrace{64}_{(1)}\cdot\underbrace{64}_{(2)}\cdot\underbrace{2}_{(3)}=8\,192;\qquad 128m=\tfrac m{64}\cdot8\,192=1\,000\cdot8\,192=8\,192\,000$$
  - chú giải `.formula-legend`: "(1) hệ số · (2) số hạng · (3) phép nhân"
  - bảng `Hàm | Mỗi khối`: DCT-KHỐI, IDCT-KHỐI | $8\,192$ ; LƯỢNG-TỬ | 64 phép chia ; GHI-HỆ-SỐ, ĐỌC-HỆ-SỐ | $O(64)$
  - "**Kết luận:** mọi khối như nhau."
- **Hình:** không (công thức, bảng).
- **Ghi chú diễn giả:** công thức đếm phép nhân của DCT-KHỐI: mỗi hệ số là tổng 64 số hạng $T_{u\xi}A_{\xi\eta}T_{v\eta}$, mỗi số hạng hai phép nhân. IDCT-KHỐI có cùng dạng, cùng $8\,192$ phép nhân. Ảnh có $m/64$ khối, nên $8\,192\cdot m/64=128m$; CHEETAH.GS có $1\,000$ khối, và con số này không phụ thuộc nội dung ảnh. Mã số dài nhất có tiền tố 4 bit và biên độ 10 bit. Bộ nén chỉ cần các hàng của dải đang xử lý: $8\cdot320=2\,560$ điểm. Mô hình đếm: phép nhân của tổng kép; mọi khối tốn như nhau, không phụ thuộc nội dung. CHEETAH.GS có $m=64\,000$ điểm, $1\,000$ khối; bộ nhớ một dải $8m_{\mathrm w}$ điểm. Tốt nhất bằng xấu nhất về thời gian; số bit tùy khối, mỗi mã số tối đa 14 bit (Mệnh đề 11.30(d)). Bộ nhớ: một dải $8m_{\mathrm w}$ điểm. Thời gian như nhau ở mọi khối; số bit tùy khối, mỗi mã số tối đa 14 bit. Nguồn: ghi chú Mệnh đề 11.30 và chứng minh.
- **Nguồn trong ghi chú:** §4.4, Mệnh đề 11.30.
- **Quyết định:** thêm; vòng 1: chi phí từng hàm thành bảng, cột ghi chi phí không phụ thuộc nội dung khối (báo cáo mạch 4, `s04-14`); độ dài mã tối đa 14 bit ở ghi chú diễn giả; vòng 2: dòng "Kết luận:" nói tốt nhất bằng xấu nhất về thời gian; $128m$ thành công thức hiển thị; bộ nhớ xuống ghi chú diễn giả để giữ ≤ 30 (báo cáo mạch 4, `s04-14`; báo cáo toàn bài P5); vòng 3: công thức nêu $m/64=1\,000$ khối; trần trang là 40, giữ ≤ 30 vì trung vị; hàng bộ nhớ và "số bit tùy khối" ở ghi chú diễn giả (mục 21) (báo cáo mạch 4 vòng 3).
- **Số đếm:** 29 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-15`. **Mục tiêu:** 5.

#### `lec11-s04-15` — Bài tập: một khối phẳng

- **Mạch / bước:** mạch 4, bước 10 (Bài tập 11.4 của ghi chú).
- **Mục đích; việc của sinh viên:** chạy cả đường ống trên một khối đơn giản; thấy sai số điểm ảnh bằng 0 dù sai số trên hệ số khác 0.
- **Loại NT30:** đề bài, danh sách ba câu.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 11.4):** khối $A$ có mọi phần tử bằng 10."
  - "(a) Tính $F=TAT^{\top}$."
  - "(b) $q=2$: $\hat F$, các mã GHI-HỆ-SỐ phát (bộ đếm loạt từ 0) và bộ đếm cuối khối."
  - "(c) Tính $\tilde A$ và $E_{\mathrm{RMS}}(P,\tilde P)$ với $P=A+128$."
- **Hình:** không.
- **Ghi chú diễn giả:** lời giải: (a) tổng hàng 0 của $T$ là $\sqrt8$, tổng hàng $u\ge1$ là 0, nên $F_{00}=80$, mọi hệ số khác 0. (b) $\hat F_{00}=\operatorname{round}(26{,}67)=27$, mã `1010` `11011`, 9 bit; ba loạt 16 số 0, mỗi loạt `001111`, 18 bit; 15 số 0 mang sang khối sau, bộ đếm loạt cuối khối là 15; khối tốn 27 bit cộng 6 bit khi loạt được ghi. (c) $\tilde F_{00}=81$, $\tilde A_{\xi\eta}=10{,}125$; cộng 128 và làm tròn được 138, nên $E_{\mathrm{RMS}}(P,\tilde P)=0$, dù $E_{\mathrm{RMS}}(A,\tilde A)=0{,}125$. Gợi ý: hàng $u\ge1$ của $T$ vuông góc với hàng 0. Nguồn: ghi chú Bài tập 11.4.
- **Nguồn trong ghi chú:** Bài tập 11.4 (cuối §4).
- **Quyết định:** thêm.
- **Số đếm:** 40 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** `lec-11-topic-15`. **Mục tiêu:** 4.

### Mạch 5 — Biến đổi cosine bằng nhân ma trận và chọn hệ số chất lượng (`#/5`, 9 trang, 15 phút)

Bước 9 (cải tiến) của NT-DSFA-14 cho bài toán ảnh, theo hai cải tiến vòng rút gọn: DCT bằng hai tích ma trận (`s05-01` đến `s05-03`), chọn $q$ riêng cho mỗi ảnh (`s05-04` đến `s05-07`); bài tập (`s05-08`). Mỗi cải tiến mở bằng giới hạn có số của mạch 4: $8\,192$ phép nhân mỗi khối; một $q$ chung phải đạt ngưỡng trên ảnh khó nhất.

#### `lec11-s05-00` — Biến đổi cosine bằng nhân ma trận và chọn hệ số chất lượng (trang tiêu đề mạch, điểm vào mạch 5)

- **Mặt trang:** "5." trong `span.strand-number`; `h2` "Biến đổi cosine bằng nhân ma trận và chọn hệ số chất lượng"; `p.strand-keys` "DCT dạng ma trận · dùng lại tổng trong · hệ số chất lượng · chọn hệ số theo ngưỡng". Không có `p.strand-lead` (NT-DSFA-17).
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 85 âm tiết):** Ý cốt lõi: một danh mục nhiều ảnh cần bớt phép nhân mỗi khối và bớt byte mỗi ảnh; DCT rẻ thì thử được nhiều $q$. mạch 4 để lại hai con số: DCT theo định nghĩa tốn $8\,192$ phép nhân mỗi khối, và một $q$ chung cho cả danh mục phải đạt ngưỡng trên ảnh khó nhất. Mạch này tính DCT bằng hai tích ma trận, $1\,024$ phép nhân, rồi chọn $q$ lớn nhất đạt ngưỡng cho từng ảnh, với chi phí tính bằng số lượt nén thử.
- **Quyết định:** thêm; vòng 2: dòng từ khóa nêu mối nối hai cải tiến: DCT rẻ nên thử được nhiều $q$ (báo cáo mạch 5, `s05-00`); vòng 3: bỏ dòng dẫn, ý cốt lõi chuyển vào ghi chú diễn giả; dòng từ khóa liệt kê kiến thức của mạch bằng thuật ngữ của ghi chú, không số hay đối tượng của ví dụ (NT-DSFA-17, người dùng 2026-12-23). **Số đếm:** — (trang tiêu đề). **note-topic-id:** `lec-11-topic-16`. **Mục tiêu:** 5.

#### `lec11-s05-01` — Tổng trong không phụ thuộc $u$: tính một lần

- **Mạch / bước:** mạch 5, giới hạn có số và ý tưởng của cải tiến thứ nhất.
- **Mục đích; việc của sinh viên:** chỉ ra trên công thức tổng trong theo $\eta$; trên hình, nối $B$ với tổng trong.
- **Đầu vào; sản phẩm:** chi phí `s04-14`; $B=AT^{\top}$, $F=TB$.
- **Loại NT30:** cấu trúc (hai tích) → hình.
- **Mặt trang:**
  - "**Nhắc lại:** hàng $u$ của $T$ là mẫu cosine đổi dấu $u$ lần."
  - $$F_{uv}=\sum_{\xi}T_{u\xi}\underbrace{\sum_{\eta}A_{\xi\eta}T_{v\eta}}_{B_{\xi v}},\qquad B=AT^{\top},\quad F=TB$$
  - "Theo tổng kép: $8\,192$ phép nhân mỗi khối; tổng trong lặp lại cho mọi $u$."
- **Hình:** `dct-nhan-ma-tran-slide.svg` (mục 5): "A" · "Tᵀ" = "B", rồi "T" · "B" = "F"; hàng ξ của A và cột 0 của Tᵀ tô cam; cột 0 của B viền đậm, hàng $u$ của T tô nhạt, nhãn "× hàng u"; tám mũi tên từ cột 0 của B qua hàng đó tới $F_{00},\ldots,F_{70}$; cạnh tám mũi tên hai nhãn đối chiếu "tổng kép: tính 8 lần" (nét đứt, xám) và "hai tích: tính 1 lần" (viền đậm); dưới B nhãn "nhớ thêm 64 số"; "DCT từng hàng" dưới $A\cdot T^{\top}$, "DCT từng cột" dưới $T\cdot B$ (số $1\,024$ để trang tính đúng công bố). Mọi nhãn ≤ 5 âm tiết. Luận điểm của hình là tiêu đề.
- **Ghi chú diễn giả:** tổng trong theo $\eta$ không phụ thuộc $u$, nên tính một lần cho mỗi $(\xi,v)$: đó là phần tử $(\xi,v)$ của nhân ma trận (matrix multiplication) $B=AT^{\top}$. So với tổng kép: tương tự ở chỗ cùng các số hạng, khác ở chỗ mỗi tổng trong được dùng lại cho tám giá trị $u$. Các ô tô cam là các hàng và cột dùng cho $F_{00}$. Nguồn: ghi chú §5.1, đoạn mở đầu và hình nhân ma trận.
- **Nguồn trong ghi chú:** §5.1, đoạn trước Thuật toán 11.32, hình `note-dct-nhan-ma-tran.svg`.
- **Quyết định:** thêm; ý tưởng nằm ở tiêu đề dạng câu; vòng 1: "Nhắc lại:" hàng của $T$; nhãn hình "dùng 8 lần" cho thấy chỗ tiết kiệm (báo cáo mạch 5, `s05-01`); vòng 2: hình cho thấy cột của $B$ được dùng lại bằng phép nhân với hàng $u$ của $T$, so số lần tính tổng trong của hai cách và bộ nhớ thêm của $B$ (báo cáo mạch 5, `s05-01`); vòng 3: nhãn nói thứ bị tính 8 lần; chi phí để dành cho trang tính đúng, hình nêu cách nhớ hàng rồi cột (báo cáo mạch 5 vòng 3).
- **Số đếm:** 28 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-16`. **Mục tiêu:** 5.

#### `lec11-s05-02` — Thuật toán: DCT bằng nhân ma trận ▶

- **Mạch / bước:** mạch 5, bước 6 (listing, Thuật toán 11.32, và chạy tay bằng `fragment` trên cùng trang, Ví dụ 11.10).
- **Mục đích; việc của sinh viên:** đọc ba thủ tục; tính cột 0 của $B$ từ tổng hàng; cộng ra $F_{00}$; so với `s04-03`.
- **Đầu vào; sản phẩm:** khối mẫu, $F_{00}=186$ (`s04-03`); $F_{00}=186$ lại bằng hai tích.
- **Loại NT30:** listing hai cột cộng bảng vết một hàng mỗi tích (toàn chiều ngang, dưới listing).
- **Mặt trang:**
  - "**Đầu vào:** khối $A$; $T$, $T^{\top}$ tính sẵn."
  - "**Đầu ra:** $F=TAT^{\top}$; IDCT-MA-TRẬN trả $T^{\top}\tilde FT$; thay DCT-KHỐI, IDCT-KHỐI."

```
DCT-MA-TRẬN(A)
  ▷ tích thứ nhất
  B ← NHÂN-MA-TRẬN(A, Tᵀ)
  ▷ tích thứ hai
  F ← NHÂN-MA-TRẬN(T, B)
  trả F
IDCT-MA-TRẬN(F̃)
  B′ ← NHÂN-MA-TRẬN(F̃, T)
  trả NHÂN-MA-TRẬN(Tᵀ, B′)
```

```
NHÂN-MA-TRẬN(X, Y)
  với i, j = 0..7:
    Z[i][j] ← Σₖ X[i][k] · Y[k][j]
  trả Z
```

  - bảng `Hàng $\xi$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7`: tổng hàng của $A$ | 196 | 193 | 235 | 208 | 175 | 178 | 151 | 152 ; *tích thứ nhất*: $B_{\xi0}$ | $69{,}30$ | $68{,}24$ | $83{,}09$ | $73{,}54$ | $61{,}87$ | $62{,}93$ | $53{,}39$ | $53{,}74$
  - $$B_{00}=\sum_\eta A_{0\eta}\,T_{0\eta}=\tfrac{196}{\sqrt8}\approx69{,}30,\qquad T_{0\eta}=\tfrac1{\sqrt8}$$
  - "*tích thứ hai:*"
  - $$F_{00}=\sum_{\xi}\tfrac1{\sqrt8}B_{\xi0}=\tfrac1{\sqrt8}\cdot\tfrac{1\,488}{\sqrt8}=186$$
  - "*dùng lại:* cột 0 của $B$ cho cả $F_{10},\ldots,F_{70}$; $F_{00}=186$ như tổng kép."
- **Hình:** không (listing, bảng). Bố cục: cột phải chỉ có NHÂN-MA-TRẬN cùng hai công thức *tích thứ nhất*, *tích thứ hai*; bảng vết trải toàn chiều ngang bên dưới.
- **Fragment:** ba bước: *tích thứ nhất* (hàng $B_{\xi0}$ của bảng cùng công thức $B_{00}$), *tích thứ hai* (công thức $F_{00}$), *dùng lại* (dòng cuối); trang mang `data-handrun="true"`.
- **Ghi chú diễn giả:** hai hàm này thay DCT-KHỐI và IDCT-KHỐI trong NÉN-ẢNH và GIẢI-NÉN-ẢNH; mọi khối thực $8\times8$ đều hợp lệ; `nhan_ma_tran`, `dct_ma_tran`, `idct_ma_tran` của gói mã cài ba thủ tục với $T$, $T^{\top}$ tính sẵn. Mỗi tích có 64 phần tử, mỗi phần tử 8 phép nhân: 512 phép nhân. Cột 0 của $T^{\top}$ gồm tám số $1/\sqrt8$, nên $B_{\xi0}$ là tổng hàng $\xi$ chia $\sqrt8$; hàng 0 của $T$ cũng là tám số $1/\sqrt8$. Tổng tám tổng hàng là $1\,488$. 64 hệ số của hai cách lệch nhau dưới $10^{-13}$. Nguồn: ghi chú Thuật toán 11.32, VD 11.10.
- **Nguồn trong ghi chú:** §5.1, Thuật toán 11.32, Ví dụ 11.10.
- **Quyết định:** gộp listing với trang chạy tay riêng của bản trước cổng theo đề xuất của cổng (mục 15), để mạch 6 có thêm trang "Bài tập về nhà" mà phần giảng giữ 72 trang; bảng chi phí hai hàng của listing bỏ vì `s05-03` (Tính đúng) mang công thức $2\cdot64\cdot8$ có nhãn. Không chữ Việt trong `\text{}` (NT32): nhãn *tích thứ hai* là dòng chữ đứng trước công thức; vòng 1: đầu ra nói hàm thay vào đâu; dòng cuối cho thấy cột $B$ dùng lại, nguồn của tám lần ít phép nhân (báo cáo mạch 5, `s05-02`); vòng 2: dòng "Đầu ra:" nêu cả IDCT-MA-TRẬN thay IDCT-KHỐI; *tích thứ nhất* có một lần NHÂN-MA-TRẬN chạy trên ô $B_{00}$, cho thấy vì sao tổng hàng chia $\sqrt8$ (báo cáo mạch 5, `s05-02`); vòng 3: bỏ ký hiệu $G$, $H$ chưa định nghĩa: IDCT-MA-TRẬN nhận $\tilde F$; ví dụ CHEETAH.GS đã ở hàng đầu bảng vết (báo cáo toàn bài vòng 3).
- **Số đếm:** 40 (mô phỏng `deck_lint`; trần 40; `<pre>` không tính). **note-topic-id:** `lec-11-topic-16`. **Mục tiêu:** 5.

#### `lec11-s05-03` — Tính đúng: DCT-MA-TRẬN

- **Mạch / bước:** mạch 5, bước 8 (Mệnh đề 11.33: tính đúng một dòng, chi phí có nhãn).
- **Mục đích; việc của sinh viên:** viết $(TB)_{uv}$ thành tổng kép; đếm ba thừa số.
- **Loại NT30:** công thức có nhãn số hạng.
- **Mặt trang:**
  - "**Mệnh đề.** DCT-MA-TRẬN trả $F=TAT^{\top}$ với $1\,024$ phép nhân mỗi khối."
  - $$(TB)_{uv}=\sum_\xi T_{u\xi}\sum_\eta A_{\xi\eta}T_{v\eta}=F_{uv}$$
  - $$\underbrace{2}_{(1)}\cdot\underbrace{64}_{(2)}\cdot\underbrace{8}_{(3)}=1\,024$$
  - chú giải `.formula-legend`: "(1) hai tích · (2) phần tử · (3) nhân mỗi phần tử"
  - $$\tfrac m{64}\cdot1\,024=16m<128m,\qquad \tfrac{64\,000}{64}\cdot1\,024=1\,024\,000<8\,192\,000$$
  - "**Trực quan.** Nhân $T_{u\xi}$ một lần cho cả tổng trong, rồi dùng lại tổng trong cho tám $u$."
  - "**Kết luận:** mọi khối như nhau; nhớ thêm $B$."
- **Hình:** không.
- **Ghi chú diễn giả:** với $B=AT^{\top}$, $B_{\xi v}=\sum_\eta A_{\xi\eta}T_{v\eta}$, nên $(TB)_{uv}$ là đúng tổng kép của Định nghĩa 11.23; phép nhân số thực có tính kết hợp, nên hai cách tính cho cùng $F$, chỉ lệch do làm tròn số máy. Ảnh có $m/64$ khối. Câu tự kiểm tra 1 của §5: khối $N\times N$ tốn $2N^4$ theo định nghĩa, $2N^3$ theo hai tích; $N=16$: $131\,072$ và $8\,192$. Số phép nhân như nhau với mọi khối, nên tốt nhất bằng xấu nhất; bộ nhớ thêm 64 số của $B$. Tổng kép tốn 2 phép nhân mỗi số hạng; chỉ nói "dùng lại 8 lần" thì ra $8\,192/8$ đúng số nhưng sai lý do. $B$ có 64 số. Nguồn: ghi chú Mệnh đề 11.33 và chứng minh.
- **Nguồn trong ghi chú:** §5.1, Mệnh đề 11.33.
- **Quyết định:** thêm; vòng 2: dòng cả ảnh thành công thức hiển thị cho thấy $16m$ từ đâu; "Trực quan." nói đúng hai nguồn tiết kiệm (báo cáo mạch 5, `s05-03`); vòng 3: số khối viết $64\,000/64$; "Kết luận:" nêu tốt nhất bằng xấu nhất và bộ nhớ thêm; chú giải rút gọn để giữ trần 50 (báo cáo mạch 5 vòng 3).
- **Số đếm:** 49 (mô phỏng `deck_lint`; trần 50). **note-topic-id:** `lec-11-topic-16`. **Mục tiêu:** 5.

#### `lec11-s05-04` — Chọn $q$ riêng: thử từ lớn tới nhỏ

- **Mạch / bước:** mạch 5, giới hạn có số và ý tưởng của cải tiến thứ hai.
- **Mục đích; việc của sinh viên:** đọc trên hình điểm phải nhất còn bên trái đường $\varepsilon=10$ của mỗi ảnh; nói vì sao thử từ $q$ lớn.
- **Đầu vào; sản phẩm:** bảng `s01-08`; CHEETAH.GS cần $q=4$, CLOWN.GS dùng được $q=5$.
- **Loại NT30:** dữ liệu so sánh → hình.
- **Mặt trang:**
  - "$q$ chung theo ảnh khó nhất: $q=4$, $21\,405$ byte."
  - "$q$ tăng: byte giảm, RMS tăng (trên bảng); cần $q$ lớn nhất đạt ngưỡng."
  - "Giải nén đọc $q$ ở đầu tệp."
- **Hình:** `byte-rms-hai-anh-slide.svg` (mục 5): trục ngang RMS, trục đứng byte; tám chấm mỗi ảnh nối thành đường, nhãn "CHEETAH.GS", "CLOWN.GS"; "q = 1", "q = 25"; đường "ε = 10"; chấm của CHEETAH.GS ở "q = 4" viền đậm, nhãn "11 731"; chấm CLOWN.GS ở "q = 4" nhãn "9 674"; mũi tên mảnh dọc đường CHEETAH.GS, nhãn "q tăng"; vùng tô nhạt giữa chấm CLOWN.GS ở $q=4$ và đường $\varepsilon$, nhãn "còn dư". Luận điểm của hình là dòng đầu mặt trang.
- **Ghi chú diễn giả:** bảng của Ví dụ 11.2 cho số byte và RMS của hai ảnh ở tám giá trị $q$. Đường của CLOWN.GS nằm dưới và bên trái, nên với cùng ngưỡng nó dùng được $q$ lớn hơn. Có hai cách chọn $q$: nhờ mắt người hoặc đo sai số (Nelson và Gailly 1996, Chương 11); CHỌN-HỆ-SỐ đo sai số. Khi $q$ lớn hơn 5, biên giữa các khối hiện thành ô vuông, hiện tượng khối (blocking artifacts), và RMS không thay được đánh giá bằng mắt. Trong libjpeg-turbo, `jpeg_set_quality` dựng bảng bước từ thang chất lượng 0–100 (`libjpeg.txt`). Nguồn: ghi chú §5.2, đoạn mở đầu, hình byte–RMS, Tình huống 11.1.
- **Nguồn trong ghi chú:** §5.2, đoạn mở đầu; hình `note-cheetah-byte-rms.svg`.
- **Quyết định:** thêm; tiêu đề dạng câu nêu giới hạn; vòng 1: tiêu đề nêu ý tưởng; chấm lớn "q = 5" bỏ để không lộ lời giải của `s05-06`; vùng "còn dư" cho thấy chỗ $q$ chung phí byte (báo cáo mạch 5, `s05-04`); vòng 2: dòng 2 nói đơn điệu là quan sát trên bảng và nối "$q$ lớn nhất" với "ít byte nhất", gỡ vẻ mâu thuẫn với `s05-07`; mũi tên "q tăng" trên hình (báo cáo mạch 5, `s05-04`); vòng 3: nhãn byte ở hai chấm $q=4$ cho thấy $21\,405$ từ đâu (báo cáo mạch 5 vòng 3).
- **Số đếm:** 30 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-17`. **Mục tiêu:** 5.

#### `lec11-s05-05` — Thuật toán: chọn hệ số chất lượng

- **Mạch / bước:** mạch 5, bước 6 (listing, Thuật toán 11.34).
- **Mục đích; việc của sinh viên:** đọc thứ tự duyệt; chỉ ra dòng trả kết quả.
- **Loại NT30:** listing.
- **Mặt trang:**
  - "**Đầu vào:** ảnh $x$, ngưỡng $\varepsilon$, tập $\mathcal Q$."
  - "**Đầu ra:** $(q,C)$."

```
CHỌN-HỆ-SỐ(x, ε, 𝒬)
  với q ∈ 𝒬 theo thứ tự giảm dần:
    C ← NÉN-ẢNH(x, q)  ▷ nén thử
    nếu ĐO-SAI-SỐ(x, GIẢI-NÉN-ẢNH(C)) ≤ ε:  ▷ đo sai số
      trả (q, C)

ĐO-SAI-SỐ(x, y)
  trả √( (1/m) Σᵢ (xᵢ − yᵢ)² )
```

  - "**Giả thiết:** có $q\in\mathcal Q$ đạt ngưỡng, chẳng hạn" cùng công thức hiển thị $$\underbrace{\beta(q)}_{(1)}+\underbrace{\tfrac12}_{(2)}\le\varepsilon$$
  - chú giải `.formula-legend`: "(1) cận mỗi khối, làm tròn · (2) điểm ảnh"
- **Hình:** không (listing).
- **Ghi chú diễn giả:** NÉN-ẢNH, GIẢI-NÉN-ẢNH dùng DCT-MA-TRẬN và IDCT-MA-TRẬN. Với bộ lượng tử làm tròn và $\varepsilon\ge\beta(1)+\tfrac12$, giá trị $q_\beta$ lớn nhất có $\beta(q)+\tfrac12\le\varepsilon$ luôn đạt ngưỡng: Định lý 11.29 chặn từng khối, và bình phương RMS của ảnh là trung bình bình phương RMS của các khối; đưa $q_\beta$ vào $\mathcal Q$ bảo đảm giả thiết. Hàm `chon_he_so` của gói mã nhận ba hàm của đường ống làm tham số. $C$ là dòng nén với $q$ đã chọn. $\beta(q)$ là cận RMS của khối khi lượng tử làm tròn hệ số (Định lý 11.29); $\tfrac12$ do làm tròn điểm ảnh khi giải nén. Mỗi khối đạt thì cả ảnh đạt, vì bình phương RMS của ảnh là trung bình bình phương RMS các khối. Chữ "làm tròn" ở (1) là làm tròn hệ số khi lượng tử, ở (2) là làm tròn điểm ảnh khi giải nén. Nguồn: ghi chú Thuật toán 11.34 và đoạn sau.
- **Nguồn trong ghi chú:** §5.2, Thuật toán 11.34.
- **Quyết định:** thêm; vòng 1: giả thiết kèm cách bảo đảm nó: mọi $q$ có $\beta(q)+\tfrac12\le\varepsilon$ đạt ngưỡng, nên đưa $q_\beta$ vào $\mathcal Q$ là đủ (ghi chú, đoạn sau Thuật toán 11.34; báo cáo mạch 5, `s05-05`); vòng 2: giả thiết có nhãn cho $\beta(q)$ và $\tfrac12$ (báo cáo mạch 5, `s05-05`); vòng 3: chú giải tách hai chữ "làm tròn": (1) mỗi khối, (2) điểm ảnh (báo cáo mạch 5 vòng 3).
- **Số đếm:** 28 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-17`. **Mục tiêu:** 5.

#### `lec11-s05-06` — Ví dụ: chọn $q$ cho CHEETAH.GS và CLOWN.GS ▶

- **Mạch / bước:** mạch 5, bước 6 (chạy tay ngay sau listing; ví dụ tính tay của mạch, NT23); câu hỏi của mạch (NT33).
- **Mục đích; việc của sinh viên:** thử $q$ giảm dần cho từng ảnh; dừng ở $q$ đầu tiên đạt ngưỡng; cộng số byte.
- **Đầu vào; sản phẩm:** bảng Ví dụ 11.2, listing `s05-05`; $q=4$, $q=5$; $20\,367$ byte.
- **Loại NT30:** vết → bảng một hàng mỗi lần thử.
- **Mặt trang:**
  - "$\varepsilon=10$, $\mathcal Q=\{1,2,3,4,5,10,15,25\}$; ô: RMS đo được."
  - bảng `$q$ | 25 | 15 | 10 | 5 | 4`: CHEETAH.GS | $17{,}4$ | $15{,}2$ | $13{,}6$ | $10{,}9$ ✗ | $9{,}9$ ✓ $11\,731$ byte ; CLOWN.GS | $14{,}1$ | $12{,}3$ | $10{,}9$ | $8{,}6$ ✓ $8\,636$ byte | —
  - "**Câu hỏi:** CLOWN.GS dừng ở $q$ nào, sau mấy lần thử?"
  - "**Lời giải:** $q=5$, 4 lần thử; $q\le4$: không thử."
  - "Tổng $20\,367$ byte; ít hơn $q$ chung $1\,038$ byte."
- **Hình:** không (bảng). Ô vượt ngưỡng nền xám kèm "✗" (cả các ô $q=25, 15, 10$), ô dừng viền đậm kèm "✓"; không chỉ dựa vào màu.
- **Fragment:** năm bước theo cột: $q=25$, $15$, $10$ (hai ô mỗi bước); $q=5$ (hai ô, byte của CLOWN.GS, dòng "Lời giải:"); $q=4$ (ô CHEETAH.GS, byte, dòng tổng). Trang mang `data-handrun="true"`.
- **Ghi chú diễn giả:** các số đo do DCT.C cắt cụt thương sinh ra, nên ví dụ không dùng $q_\beta$. CHEETAH.GS trả $q=4$ với $11\,731$ byte; CLOWN.GS trả $q=5$ với $8\,636$ byte. $1\,038/21\,405\approx4{,}8\,\%$. Phương án "dừng ở $q=4$" cho CLOWN.GS là nhầm lẫn khi tưởng mọi ảnh cần cùng $q$; phương án "$q=1$" là khi duyệt tăng dần mà không dừng ở $q$ lớn nhất. Nếu mọi ảnh của danh mục có số đo như CHEETAH.GS, cả kho còn khoảng $11{,}7$ MB so với 64 MB. Nguồn: ghi chú VD 11.11, Tình huống 11.1.
- **Nguồn trong ghi chú:** §5.2, Ví dụ 11.11.
- **Quyết định:** thêm; câu hỏi của mạch 5 khác `outline.md` §4.2 (mục 12): câu hỏi đếm lần thử thay cho câu hỏi tính phép nhân, vì phép đếm phép nhân đã có ở `s05-03`; vòng 1: fragment theo cột cho thấy thứ tự thử giảm dần của listing; hàng byte khi dừng; lời giải nói $q$ nhỏ hơn không được thử (báo cáo mạch 5, `s05-06`); vòng 3: ✓/✗ ở từng ô cho phép thử $\le\varepsilon$ của listing; số byte nằm trong ô dừng của đúng ảnh, bỏ hàng "byte khi dừng" (báo cáo mạch 5 vòng 3).
- **Số đếm:** 39 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-17`. **Mục tiêu:** 5.

#### `lec11-s05-07` — Tính đúng: CHỌN-HỆ-SỐ

- **Mạch / bước:** mạch 5, bước 8 (Mệnh đề 11.35).
- **Mục đích; việc của sinh viên:** giải thích vì sao không cần sai số tăng theo $q$; đếm phép nhân tối đa.
- **Loại NT30:** bảng bước–lý do cộng công thức có nhãn.
- **Mặt trang:**
  - "**Mệnh đề.** CHỌN-HỆ-SỐ trả $q$ lớn nhất đạt $\varepsilon$."
  - bảng `Bước | Lý do`: đạt ngưỡng | trả khi $\le\varepsilon$ ; bất biến | $q$ đã thử đều vượt ; dừng | giả thiết
  - $$32m\le N\le\underbrace{\lvert\mathcal Q\rvert}_{(1)}\cdot\underbrace{(16m+16m)}_{(2)}=32m\,\lvert\mathcal Q\rvert$$
  - chú giải `.formula-legend`: "(1) lần thử · (2) nén, giải nén"
  - $$m=64\,000:\quad 8\cdot(16m+16m)=16\,384\,000=1\cdot(128m+128m)\;<\;8\cdot(128m+128m)=131\,072\,000$$
  - "**Trực quan.** Giảm dần: không cần RMS đơn điệu; tăng dần, dừng ở $q$ đầu tiên vượt: cần."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** lập luận "lớn nhất" không cần sai số tăng theo $q$. Câu tự kiểm tra 2 của §5: duyệt tăng dần và dừng ở $q$ đầu tiên vượt ngưỡng chỉ đúng khi sai số tăng theo $q$; nếu một $q$ vượt ngưỡng còn một $q$ lớn hơn lại đạt, cách duyệt tăng dần bỏ sót $q$ lớn hơn đó. Mỗi lượt là một DCT-MA-TRẬN và một IDCT-MA-TRẬN trên $m/64$ khối. Tám lượt trên CHEETAH.GS tốn tối đa $16\,384\,000$ phép nhân, so với $131\,072\,000$ khi DCT tính theo định nghĩa; Ví dụ 11.11 dừng sau 5 lượt: $5\cdot32\cdot64\,000=10\,240\,000$. CHỌN-HỆ-SỐ chỉ bảo đảm ngưỡng RMS. Vế phải là tám lần thử theo tổng kép, $256m$ mỗi lần: cùng tám lượt, hai tích rẻ hơn tám lần, nên thử nhiều $q$ mới đáng. Tốt nhất một lần thử: $32m$. "Ít byte nhất" cần thêm điều quan sát trên bảng: byte giảm khi $q$ tăng; mệnh đề chỉ bảo đảm $q$ lớn nhất đạt ngưỡng. $N$ là số phép nhân. Thử 8 hệ số bằng hai tích tốn đúng bằng thử một hệ số theo tổng kép: hai cải tiến đi chung. Nguồn: ghi chú Mệnh đề 11.35, đoạn cuối §5.2.
- **Nguồn trong ghi chú:** §5.2, Mệnh đề 11.35.
- **Quyết định:** thêm; cột "Bước" chữ đứng: chứng minh Mệnh đề 11.35 của ghi chú không đặt nhãn bước in nghiêng (cổng, mục 15); vế trái "$N\le$" theo phát biểu của mệnh đề; dòng thay số hiển thị; dòng "Trực quan." (NT31); không chữ Việt trong `\text{}` (NT32); vòng 1: mệnh đề tách khỏi chi phí; thay số tám lượt so với DCT theo định nghĩa (ghi chú, đoạn cuối §5.2); "Trực quan." nói vì sao duyệt giảm dần (báo cáo mạch 5, `s05-07`); thay số CHEETAH.GS 5 lượt xuống ghi chú diễn giả; vòng 2: thay số mang cả hai vế, $131\,072\,000$ có cách tính trên mặt trang; công thức có vế tốt nhất $32m$; "Trực quan." nói vì sao duyệt giảm dần (báo cáo mạch 5, `s05-07`; báo cáo toàn bài P6); vòng 3: "Trực quan." nói duyệt tăng dần là cách nào; hàng bất biến có tên; chuỗi đẳng thức cho thấy 8 lượt hai tích bằng 1 lượt tổng kép; bù chữ ở mệnh đề và hàng *dừng* (báo cáo mạch 5 vòng 3).
- **Số đếm:** 50 (mô phỏng `deck_lint`; trần 50). **note-topic-id:** `lec-11-topic-17`. **Mục tiêu:** 5.

#### `lec11-s05-08` — Bài tập: chọn $q$ với ngưỡng 8

- **Mạch / bước:** mạch 5, bước 10 (Bài tập 11.5 của ghi chú).
- **Mục đích; việc của sinh viên:** chạy CHỌN-HỆ-SỐ với ngưỡng mới; so với $q$ chung; dùng cận $\beta(q)$.
- **Loại NT30:** đề bài, danh sách ba câu.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 11.5):** bảng dưới, $\varepsilon=8$, cùng $\mathcal Q$."
  - bảng `$q$ | 1 | 2 | 3 | 4 | 5 | 10 | 15 | 25`: CHEETAH.GS byte | $27\,809$ | $18\,367$ | $14\,084$ | $11\,731$ | $10\,232$ | $7\,167$ | $6\,074$ | $5\,094$ ; CHEETAH.GS RMS | $4{,}3$ | $6{,}9$ | $8{,}6$ | $9{,}9$ | $10{,}9$ | $13{,}6$ | $15{,}2$ | $17{,}4$ ; CLOWN.GS byte | $20\,835$ | $14\,243$ | $11\,323$ | $9\,674$ | $8\,636$ | $6\,355$ | $5\,513$ | $4\,811$ ; CLOWN.GS RMS | $3{,}7$ | $5{,}6$ | $6{,}9$ | $7{,}9$ | $8{,}6$ | $10{,}9$ | $12{,}3$ | $14{,}1$
  - "Đo khi chia cắt cụt; cận $\beta$ cần làm tròn."
  - "Dữ kiện: $\beta(1)\approx4{,}78$, $\beta(2)\approx9{,}10$."
  - "(a) $q$ và số lần thử cho từng ảnh."
  - "(b) So tổng số byte với khi dùng một $q$ chung."
  - "(c) Cận $\beta(q)+\tfrac12$ bảo đảm những $q$ nào?"
- **Hình:** không.
- **Ghi chú diễn giả:** lời giải: (a) CHEETAH.GS đạt ở $q=2$ ($6{,}9$) sau 7 lần thử, $18\,367$ byte; CLOWN.GS đạt ở $q=4$ ($7{,}9$) sau 5 lần thử, $9\,674$ byte. (b) Riêng $28\,041$ byte; chung $q=2$: $18\,367+14\,243=32\,610$ byte, nhiều hơn $4\,569$ byte ($16{,}3\,\%$). (c) $\beta(1)+\tfrac12\approx5{,}28\le8$, $\beta(2)+\tfrac12\approx9{,}60>8$: cận chỉ bảo đảm $q=1$ khi lượng tử hóa làm tròn. Gợi ý: một $q$ chung phải đạt ngưỡng trên cả hai ảnh. Nguồn: ghi chú Bài tập 11.5.
- **Nguồn trong ghi chú:** Bài tập 11.5 (cuối §5).
- **Quyết định:** thêm; vòng 1: dữ kiện $\beta(1)$, $\beta(2)$ để câu (c) làm được trên lớp (báo cáo mạch 5, `s05-08`); không thêm câu (d) vì đề phải trùng Bài tập 11.5; vòng 2: bảng đủ tám $q$ của Ví dụ 11.2 để làm được trên lớp; dòng nói số đo do DCT.C cắt cụt (Nhận xét 11.31) (báo cáo mạch 5, `s05-08`); vòng 3: bỏ tên chương trình DCT.C chưa gặp trên trang; nối với dòng chia cắt cụt của trang cài đặt (báo cáo toàn bài vòng 3).
- **Số đếm:** 60 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** `lec-11-topic-17`. **Mục tiêu:** 5.

### Mạch 6 — Tổng kết (`#/6`, 8 trang, 12 phút)

Khung NT15 và NT-DSFA-10: vấn đề trung tâm trả lời trước hai bảng (bài học Bài 13), bằng hình ba lớp có điểm hòa vốn; bảng thuật toán (ý tưởng, bảo đảm, vì sao đúng) rồi bảng số bit, cận, chi phí (vòng 1); so sánh bằng cây quyết định và bảng ba kho, câu hỏi tự kiểm tra, bài tập tổng hợp cùng bảng bài tập về nhà, tài liệu tham khảo là trang cuối. Không khái niệm mới. Tiêu chí miễn ở vòng rà: Hiểu trực quan thuật toán.

#### `lec11-s06-00` — Tổng kết (trang tiêu đề mạch, điểm vào mạch 6)

- **Mặt trang:** "6." trong `span.strand-number`; `h2` "Tổng kết"; `p.strand-keys` "chọn phương pháp nén · điểm hòa vốn · bảo đảm khôi phục · cận sai số · chi phí". Không có `p.strand-lead` (NT-DSFA-17).
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 75 âm tiết):** Ý cốt lõi: chọn bộ nén theo đặc tả khôi phục, dạng dư thừa và bộ nhớ, kèm bảo đảm và chi phí. mạch 2–5 cho sáu thuật toán, mỗi thuật toán một bảo đảm và một chi phí. Mạch này trả lời câu hỏi trung tâm cho hai kho, gom kết quả vào hai bảng và nêu khi nào chọn phương pháp nào.
- **Quyết định:** thêm; vòng 3: bỏ dòng dẫn, ý cốt lõi chuyển vào ghi chú diễn giả; dòng từ khóa liệt kê kiến thức của mạch bằng thuật ngữ của ghi chú, không số hay đối tượng của ví dụ (NT-DSFA-17, người dùng 2026-12-23). **Số đếm:** — (trang tiêu đề). **note-topic-id:** `lec-11-topic-18`. **Mục tiêu:** 6.

#### `lec11-s06-01` — Vấn đề trung tâm

- **Mạch / bước:** mạch 6, trả lời câu hỏi trung tâm có điều kiện (NT15); hình mang dòng kết quả của Ví dụ 11.12 (ba bộ nén trên cùng chuỗi), không phải ví dụ tính tay mới: mạch 6 không có khái niệm mới nên không có ví dụ tính tay riêng (NT23).
- **Mục đích; việc của sinh viên:** đọc hai câu trả lời; trên hình, so số ký tự mỗi đơn vị mã với điểm hòa vốn của từng bộ nén; nói vì sao thanh Huffman ngắn nhất mà không mâu thuẫn với câu trả lời; so hai cột byte của kho ảnh.
- **Đầu vào; sản phẩm:** mạch 2–5; câu trả lời có điều kiện cho hai kho.
- **Loại NT30:** so sánh số → hình thanh ba lớp (`figure.handrun-stack`).
- **Mặt trang:**
  - "**Câu hỏi:** nén văn bản và ảnh thế nào?"
  - fragment: "Văn bản: từ điển khi cụm lặp dài, Huffman khi ngắn; $y=x$."
  - fragment: "Ảnh: theo khối, mỗi ảnh một $q$: $20\,367$ byte."
- **Hình:** `ba-bo-nen-run-0..2.svg` (`figure.handrun-stack`, mục 5). Lớp 0: khung hai nửa, chưa có thanh; nhãn đơn vị "bit" ở nửa trên, "byte" ở nửa dưới. Lớp 1, nửa trên trái: thanh bit trên `aabaacabcabcb`: "thô 104" nét đứt; "LZ77 70" kèm "5 × 14" và "W = 6, L = 4"; "LZ78 72" kèm "6 × 12" và "M = 8"; "LZW 90" kèm "10 × 9" và "b = 9"; thanh xám "Huffman 20" kèm ba nhãn tách "chưa kể bảng mã", "ngắn nhất ở đây", "thật: LZ77 rồi Huffman". Nửa trên phải: ba cặp chấm "ký tự mỗi mã" và vạch "hòa vốn", mỗi vạch ghi phép chia: LZ77 "2,6" với "14/8 = 1,75", LZ78 "2,17" với "12/8 = 1,5", LZW "1,3" với "9/8 = 1,125"; phần bên phải mỗi vạch tô nhạt, nhãn "ngắn hơn thô"; ngoặc dưới ba chấm, nhãn "cụm quá ngắn", "chưa thắng Huffman"; nhãn "7/10 mã một ký tự" cạnh LZW. Lớp 2, nửa dưới: hai cột chồng, mỗi đoạn một ảnh. Cột "q chung = 4": đoạn "CHEETAH" "11 731", đoạn "CLOWN" "9 674", đỉnh "= 21 405". Cột "mỗi ảnh một q": đoạn "CHEETAH, q = 4" "11 731", đoạn "CLOWN, q = 5" "8 636", đỉnh "= 20 367". Ngoặc giữa hai đỉnh "ít hơn 1 038". Trong đoạn CHEETAH của cột "mỗi ảnh một q", nhãn gạch ngang "q = 5: 10,9 > ε". Bên trái, cột thứ ba nét đứt "theo cận: q = 2": đoạn "18 367", "14 243", đỉnh "= 32 610"; ngoặc từ cột này tới cột "mỗi ảnh một q", nhãn "đo: ít hơn", "12 243". Trong từng đoạn một nhãn RMS: "RMS 9,9", "7,9"; "9,9", "8,6"; nhãn góc "đều ≤ ε = 10" (không vẽ đường ε trên trục byte). Mọi nhãn ≤ 5 âm tiết. Luận điểm của lớp 1 là dòng văn bản trên mặt trang (từ điển chỉ thắng khi cụm lặp dài; trên chuỗi mẫu 13 ký tự Huffman ngắn nhất), của lớp 2 là dòng ảnh (đo RMS từng ảnh cho ít byte hơn cả một $q$ chung lẫn $q$ mà cận bảo đảm).
- **Fragment:** hai bước (mạch Tổng kết, NT-DSFA-16 (c)): dòng văn bản cùng lớp 1; dòng ảnh cùng lớp 2.
- **Ghi chú diễn giả:** kho văn bản: bộ nén từ điển bảo đảm $y=x$ (Định lý 11.8, 11.13, 11.19) và chỉ rút ngắn khi mỗi đơn vị mã mô tả hơn điểm hòa vốn. Trên `aabaacabcabcb`, LZ77 ($W=6$, $L=4$) mô tả $2{,}6$ ký tự mỗi bộ ba so với $1{,}75$; LZ78 ($M=8$) $2{,}17$ so với $1{,}5$; LZW (9 bit) $1{,}3$ so với $1{,}125$: cả ba đều trên điểm hòa vốn. Mã Huffman $\mathrm a\mapsto0$, $\mathrm b\mapsto10$, $\mathrm c\mapsto11$ chỉ tốn 20 bit, chưa kể bảng mã: chuỗi mẫu 13 ký tự quá ngắn để cụm lặp dài; LZW tốn nhiều nhất vì bảy trong mười mã là một ký tự. Chọn LZ77 khi cụm lặp gần, LZW khi cụm lặp xa (trang so sánh). Kho ảnh: nén theo khối với DCT hai tích, $q$ chọn bằng CHỌN-HỆ-SỐ; hai ảnh còn $20\,367$ byte so với $21\,405$ khi dùng $q=4$ chung. Nếu mọi ảnh của danh mục có số đo như CHEETAH.GS, cả kho còn khoảng $11{,}7$ MB so với 64 MB, tốn tối đa $1{,}6\cdot10^{10}$ phép nhân. Khi $q$ lớn hơn 5, biên khối hiện thành ô vuông (Nelson và Gailly 1996, Chương 11). Huffman thắng ở đây vì chuỗi mẫu quá ngắn: mọi lần lặp cách lần trước không quá 5 ký tự và cụm lặp ngắn, nên tham chiếu không kịp rẻ hơn từ mã (Ví dụ 11.12). Hòa vốn ở hình so với chuỗi thô 8 bit mỗi ký tự; muốn thắng Huffman, mỗi đơn vị mã phải mô tả nhiều ký tự hơn nữa, vì Huffman tốn ít hơn 8 bit mỗi ký tự, nên chuỗi mẫu ngắn chưa đủ. Cột theo cận: $\beta(2)+\tfrac12\approx9{,}60\le10$ còn $\beta(3)>10$, nên cận chỉ bảo đảm $q=2$, hai ảnh $32\,610$ byte; đo thật cho $q=4$ và $q=5$ (CHEETAH.GS ở $q=5$ có RMS $10{,}9>10$). Nguồn: ghi chú VD 11.11, VD 11.12, Tình huống 11.1.
- **Nguồn trong ghi chú:** §6, Ví dụ 11.12; Tình huống 11.1.
- **Quyết định:** thêm; vòng 1: hình ba lớp có hòa vốn và tham số của từng thanh, thanh Huffman kèm "chưa kể bảng mã" (báo cáo mạch 6, `s06-01`); dòng văn bản nêu điều kiện có lợi, dòng ảnh mang phép so hai cột byte; vòng 2: dòng văn bản nêu điều kiện "cụm dài hơn hòa vốn"; hình ghi tham số W, L, M, b, phép chia của từng vạch hòa vốn, lý do Huffman ngắn ("cụm quá ngắn", ghi chú Ví dụ 11.12), tên ảnh và q của từng đoạn cột, RMS trong đoạn thay đường ε trên trục byte (báo cáo mạch 6, `s06-01`); vòng 3: dòng văn bản so cụm lặp với Huffman, không chỉ với hòa vốn so với thô (mâu thuẫn với thanh Huffman 20); câu hỏi không dùng chữ "kho" trước `s06-04`; nhãn "cụm quá ngắn" chuyển xuống ba chấm; nhãn $q=5$ của CHEETAH.GS và cột "theo cận" nối $\beta$ với CHỌN-HỆ-SỐ, số từ Ví dụ 11.2 và lời giải 11.5 (báo cáo mạch 6 vòng 3).
- **Số đếm:** 30 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-18`, `-20`. **Mục tiêu:** 6.

#### `lec11-s06-02` — Bảng tổng kết

- **Mạch / bước:** mạch 6, bảng thuật toán (NT15, bài nhiều thuật toán): mỗi hàng kể đủ một thuật toán: ý tưởng, bảo đảm, bước làm nó đúng.
- **Mục đích; việc của sinh viên:** đọc mỗi hàng thành một câu: thuật toán làm gì, bảo đảm gì, nhờ bước nào; với mỗi hàng, nêu giả thiết mà bỏ đi thì bảo đảm sai.
- **Loại NT30:** bảng.
- **Mặt trang:**
  - bảng `Thuật toán | Ý tưởng | Bảo đảm | Vì sao đúng`: LZ77 | lùi $\tA{d}$, chép $\tB{\ell}$ | $y=x$ | chép tuần tự ($\ell>d$) ; LZ78 | mã cụm, ký tự | $y=x$ | từ điển trùng ; LZW | nạp 256, phát mã | $y=x$ | chưa có: $w\operatorname{first}(w)$ ; theo khối | dồn vài hệ số, làm tròn | $E_{\mathrm{RMS}}\le\beta(q)+\tfrac12$ | lệch $\le\tD{Q_{uv}}/2$; $T$ giữ $\sum A^2$; $\tfrac12$: làm tròn ; hai tích | dùng lại tổng trong | cùng $F$ | kết hợp ; CHỌN-HỆ-SỐ | thử giảm dần | lớn nhất đạt $\varepsilon$ | lớn hơn vượt
- **Hình:** không (bảng). Ba ô $y=x$ gộp một ô (`rowspan`); một vạch ngăn giữa ba hàng văn bản và ba hàng ảnh; hai cặp hàng cải tiến lùi vào một bậc: LZ78, LZW dưới LZ77; "hai tích", CHỌN-HỆ-SỐ dưới "theo khối".
- **Ghi chú diễn giả:** ý tưởng: LZ77 lùi $d$, chép $\ell$, viết ký tự kế; LZ78 phát mã của cụm đã có cùng ký tự phá khớp; LZW nạp sẵn 256 byte và chỉ phát mã; nén theo khối làm tròn hệ số DCT theo bước $Q_{uv}$; hai tích dùng lại tổng trong cho tám giá trị $u$; CHỌN-HỆ-SỐ thử $q$ giảm dần. Bỏ giả thiết thì sai: chép khối khi $\ell>d$ đọc ô chưa ghi (Bổ đề 11.4); hai phía không cùng thêm mục thì mã đọc sai cụm (Định lý 11.13); bỏ nhánh *mã chưa có* thì `abababa` và `aaaa` báo hỏng (Mệnh đề 11.18); cắt cụt thay làm tròn cho lệch dưới $Q_{uv}$, cận nhân đôi (Nhận xét 11.31); bỏ $\gamma(u)$ thì $T$ không trực chuẩn, DCT không giữ tổng bình phương; hai tích lệch tổng kép dưới $10^{-13}$ do làm tròn số máy (Ví dụ 11.10); không $q$ nào đạt ngưỡng thì CHỌN-HỆ-SỐ hết $\mathcal Q$, và đưa $q_\beta$ vào $\mathcal Q$ bảo đảm giả thiết khi $\varepsilon\ge\beta(1)+\tfrac12$. Nguồn đã ghi: CHÉP-TUẦN-TỰ đọc ô $p+j-d$ sau khi ô đó đã được ghi. Từ điển trùng: hai phía cùng thêm một mục sau mỗi cặp. $\beta(q)=\tfrac12\sqrt{\sum Q_{uv}^2/64}$; $\tfrac12$ do làm tròn điểm ảnh khi giải nén. Ô LZW: $w$ là cụm vừa giải mã; mã mới nhất chưa có trong từ điển của bộ giải mã thì mục đó là $w\operatorname{first}(w)$, như mã 258 = `aba` trên `abababa`. Nén theo khối: năng lượng dồn vào vài hệ số tần số thấp, phần lớn hệ số còn lại làm tròn thành 0 nên mã ngắn. $\beta(q)=\tfrac12\sqrt{\sum Q_{uv}^2/64}$. Nguồn: ghi chú Tóm tắt chương; Định lý 11.8, 11.13, 11.19, 11.29; Mệnh đề 11.18, 11.33, 11.35.
- **Nguồn trong ghi chú:** Tóm tắt chương; Định lý 11.8, 11.13, 11.19, 11.29; Mệnh đề 11.18, 11.33, 11.35.
- **Quyết định:** thêm; vòng 1: bảng đổi thành bảng thuật toán `Thuật toán | Ý tưởng | Bảo đảm | Vì sao đúng` (báo cáo mạch 6: bảng kết quả cũ trùng cột "Vì sao đúng"; ý tưởng lên mặt trang); "giả thiết không được bỏ" xuống ghi chú diễn giả; số bit, cận và chi phí sang `s06-03`; vòng 2: cột "Ý tưởng" nêu ý chính (dồn năng lượng rồi làm tròn; LZW nạp sẵn 256 mục nên chỉ phát mã); cột "Vì sao đúng" nêu bước làm thuật toán đúng và nguồn của $\tfrac12$; $y=x$ gộp ô, hai hàng cải tiến lùi vào (báo cáo mạch 6, `s06-02`); vòng 3: ô LZ77 gọi tên CHÉP-TUẦN-TỰ và trường hợp $\ell>d$; ô theo khối nói năng lượng dồn vào vài hệ số; LZ78, LZW lùi vào dưới LZ77 như hai cải tiến của ảnh (báo cáo mạch 6 vòng 3).
- **Số đếm:** 60 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** `lec-11-topic-21`. **Mục tiêu:** 2–5.

#### `lec11-s06-03` — Bảng tổng kết (tiếp)

- **Mạch / bước:** mạch 6, bảng số (NT15): mỗi hàng nêu số bit hoặc cận sai số, một thay số của bài và chi phí của thuật toán.
- **Mục đích; việc của sinh viên:** với mỗi hàng, đọc công thức, thay số và chi phí; nói đơn vị mã của bộ nén văn bản phải mô tả bao nhiêu ký tự để có lợi.
- **Loại NT30:** bảng.
- **Mặt trang:**
  - bảng `Thuật toán | Số bit hoặc cận | Thay số | Chi phí`: LZ77 | $\tA{\lceil\log_2W\rceil}+\tB{\lceil\log_2(L+1)\rceil}+\tC{8}$ | $W=4\,096$, $L=15$: 24 bit, hòa vốn $3$ | $\le nW$ phép so; giải mã $n$ phép ghi ; LZ78 | $\lceil\log_2M\rceil+\tC{\lceil\log_2257\rceil}$ | $M=4\,096$: hòa vốn $2{,}625$ | kỳ vọng $O(n)$ ; LZW | $b$ bit mỗi mã | $b=12$: hòa vốn $1{,}5$ | kỳ vọng $O(n)$ ; theo khối | $\beta(q)=\tfrac12\sqrt{\sum\tD{Q_{uv}}^2/64}$ | $\beta(2)+\tfrac12\approx9{,}60\le10$ | tổng kép $128m$, mọi ảnh ; hai tích | — | $1\,024$ thay $8\,192$ mỗi khối | $16m$ ; CHỌN-HỆ-SỐ | $\le\lvert\mathcal Q\rvert$ lần, mỗi lần nén và giải nén | $m=64\,000$, $\lvert\mathcal Q\rvert=8$: $16\,384\,000$ | $32m\text{–}32m\lvert\mathcal Q\rvert$
  - "Kỳ vọng: băm đều; $m$: số điểm ảnh."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** điểm hòa vốn là số ký tự mà một đơn vị mã phải mô tả để dòng nén ngắn hơn chuỗi gốc: bit mỗi đơn vị chia 8. LZ77 với $W=6$, $L=4$: $3+3+8=14$ bit; LZ78 với $M=4\,096$: $12+9=21$ bit; LZW với $b=12$: 12 bit; với $b=9$ điểm hòa vốn là $1{,}125$. Cột "Chi phí" là cận xấu nhất (LZ77, nén theo khối, hai tích, CHỌN-HỆ-SỐ) hay kỳ vọng dưới giả thiết băm đều và hệ số tải hằng (LZ78, LZW); không cột nào là số đo, nên không so tốc độ thực từ bảng. $\beta(q)$ là nửa RMS của 64 bước; $\beta(1)\approx4{,}78$, $\beta(2)\approx9{,}10$; sai số ảnh không quá $\beta(q)+\tfrac12$. Mã hệ số dài tối đa 14 bit. Ba hàng đầu là nén chuỗi có cụm lặp, ba hàng sau là nén ảnh có ngưỡng sai số. Số 9 của LZ78 là 8 bit ký tự cộng ký hiệu `EOS`, tức $\lceil\log_2257\rceil$. $32m=16m+16m$: một lần nén và một lần giải nén bằng hai tích. $M$ và $b$ ở đây là cỡ thực tế; trên chuỗi mẫu 13 ký tự dùng $M=8$, $b=9$, cùng quy tắc "bit chia 8". Vòng tham số thực: LZ77 $W=4\,096$, $L=15$ tốn $12+4+8=24$ bit, hòa vốn 3; LZ78 bỏ trường độ dài, hòa vốn $2{,}625$; LZW bỏ ký tự thô, hòa vốn $1{,}5$: mỗi trường bỏ đi hạ điểm hòa vốn. $257$ là 256 byte cộng `EOS`. $\beta(2)+\tfrac12\le10$ còn $\beta(3)+\tfrac12>10$: cận bảo đảm $q=2$ trước khi đo; CHỌN-HỆ-SỐ đo thật và có thể chọn $q$ lớn hơn. Chi phí CHỌN-HỆ-SỐ: tốt nhất một lần thử $32m$, xấu nhất $32m\lvert\mathcal Q\rvert$. Nguồn: ghi chú bảng Mục 6, Tóm tắt chương, Mệnh đề 11.9, 11.14, 11.20, 11.30, 11.33, 11.35, Định lý 11.29.
- **Nguồn trong ghi chú:** §6, bảng; Tóm tắt chương.
- **Quyết định:** thêm; vòng 1: bảng đổi thành bảng số bit, cận và chi phí (báo cáo mạch 6, `s06-02`: thiếu hòa vốn và $\beta(q)$; `s06-03`: ghi rõ "tổng kép", chi phí giải mã LZ77, giả thiết băm đều); `\tD` tô bước lượng tử như `s04-06` (NT32); vòng 2: thay số LZ77 ghi $W$, $L$; hàng CHỌN-HỆ-SỐ ghi "mỗi lần nén và giải nén" và $m$; ô chi phí theo khối ghi "mọi ảnh"; ba số hạng LZ77 tô `\tA`, `\tB`, `\tC` như `s02-11`; bỏ câu cũ trùng (báo cáo mạch 6, `s06-03`); vòng 3: LZ77 thay số theo tham số thực (24 bit, hòa vốn 3, Tình huống 11.2) để ba hàng văn bản cùng thang và là nguồn của $96\,000$ ở `s06-04`; $\lceil\log_2257\rceil$ giải thích số 9; $\beta(2)+\tfrac12\le10$ nói vai trò của cận; chi phí có cả tốt nhất (báo cáo mạch 6 vòng 3).
- **Số đếm:** 60 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** `lec-11-topic-21`. **Mục tiêu:** 2–5.

#### `lec11-s06-04` — So sánh: chọn phương pháp nén

- **Mạch / bước:** mạch 6, chọn phương pháp (mục tiêu 6, §6, Bài tập 11.6).
- **Mục đích; việc của sinh viên:** đi theo cây từ gốc để chọn bộ nén cho mỗi kho của bảng; nêu câu hỏi nào trên cây loại các lá còn lại.
- **Loại NT30:** quyết định nhiều bước → hình cây; áp dụng cho ba kho → bảng.
- **Mặt trang:**
  - "Chọn theo đặc tả, rồi độ dài và khoảng cách cụm lặp."
  - bảng `Kho | Chọn | Bộ nhớ`: (i) nhật ký, dòng liền lặp | LZ77 | $W$ lịch sử, $L+1$ nhìn trước ; (ii) tệp thực thi hai phần | LZW, xóa khi đổi phần | $\le M$ mục ; (iii) $1\,000$ ảnh xám | theo khối, CHỌN-HỆ-SỐ | một dải 8 hàng
  - "LZ77 trên CHEETAH.GS: ước $96\,000$ byte, gấp $1{,}5$ ảnh gốc."
- **Hình:** `chon-phuong-phap-run-0..3.svg` (`figure.handrun-stack`, mục 5): cây quyết định. Lớp 0: gốc "khôi phục đúng?". Lớp 1, đường của kho (i): "có" tới "cụm lặp dài?" ("không" tới lá "Huffman (Bài 10)", nhãn "như chuỗi mẫu"); "có" tới "hai phần khác?"; "không" tới "trong cửa sổ W?"; "có" tới lá "LZ77", nhãn "(i)"; "không" tới lá "LZW". Lớp 2, đường của kho (ii): "có" từ "hai phần khác?" tới lá "LZW, xóa từ điển", cung mang nhãn "hòa vốn thấp hơn LZ78", nhãn "(ii)". Lớp 3, đường của kho (iii): "không" từ gốc, cung mang nhãn "ngắn mọi ảnh: phải mất", tới lá "theo khối, chọn q" kèm "hai tích", nhãn "(iii)"; dưới lá một lá gạch chéo "LZ77 trên ảnh" kèm "32 000 × 24 bit", "2 điểm < 3". Mọi nhãn ≤ 5 âm tiết. Luận điểm của hình là dòng đầu mặt trang.
- **Fragment:** ba bước (mạch Tổng kết, NT-DSFA-16 (c)): bước $k$ hiện lớp $k$ của cây cùng hàng $k$ của bảng (`<tr class="fragment">`).
- **Ghi chú diễn giả:** Bài tập 11.6: ba kho (i) nhật ký văn bản của một máy chủ, dòng liền nhau lặp cùng tên dịch vụ; (ii) tệp thực thi, phần mã lệnh rồi phần dữ liệu; (iii) danh mục $1\,000$ ảnh xám. Lời giải theo cây: (i) phải đúng từng byte, cụm lặp gần nhau: LZ77, Định lý 11.8; (ii) đúng từng byte, cụm lặp xa và nội dung đổi giữa hai phần: LZW xóa từ điển khi tỷ lệ nén xấu đi, như `compress`, Định lý 11.19 cho từng đoạn giữa hai lần xóa; (iii) cho phép sai số: nén theo khối với DCT hai tích, $q$ chọn bằng CHỌN-HỆ-SỐ, Định lý 11.29. Loại: nén mất dữ liệu cho (i), (ii), vì một byte sai làm hỏng nhật ký hay chương trình; từ điển không xóa cho (ii); nén bằng từ điển cho (iii): trên ảnh chụp cụm hiếm khi lặp đúng từng byte, và LZ77 với $W=4\,096$, $L=15$, nếu mỗi bộ ba mô tả 2 điểm, tốn $96\,000$ byte (Tình huống 11.2). Huffman (Bài 10) hợp khi dư thừa chỉ ở tần suất ký tự. LZW thay LZ78 vì không phát ký tự thô nên hòa vốn thấp hơn ($1{,}5$ so với $2{,}625$ ở cỡ thực tế). Kho (ii) có hai phần với thống kê khác nhau (Nhận xét 11.21): xóa từ điển khi đổi phần. Con số $96\,000$ giả định mỗi bộ ba mô tả 2 điểm ảnh: $32\,000$ bộ ba. Cung "không" ở gốc: không bộ nén nào rút ngắn mọi ảnh mà vẫn khôi phục đúng (Mệnh đề 11.22), nên nén ngắn mọi ảnh buộc phải mất dữ liệu. Kho (ii) theo lời giải 11.6 chọn LZW vì hai phần có thống kê khác nhau (Nhận xét 11.21); ghi chú chọn như `compress`, không loại LZ77. Nhánh "ngoài cửa sổ" dùng câu ôn của §6: cụm cách $100\,000$ ký tự, LZ77 với $W=32\,768$ không thấy, LZW với $M=4\,096$ vẫn có thể dùng lại. Lá gạch chéo: mỗi bộ ba 24 bit mô tả 2 điểm, dưới hòa vốn 3, nên $32\,000\cdot3=96\,000$ byte. Nguồn: ghi chú §6, Bài tập 11.6, Tình huống 11.2 (Nelson và Gailly 1996, Chương 9, 11).
- **Nguồn trong ghi chú:** §6, bảng, Bài tập 11.6; Tình huống 11.2.
- **Quyết định:** thêm; Bài tập 11.6 ở ghi chú diễn giả, bảng mang lời giải; vòng 1: hình cây quyết định cộng bảng ba kho trên mặt trang (báo cáo mạch 6, `s06-04`: kho của Bài tập 11.6 chỉ ở ghi chú, LZ78 và LZW gộp hàng, thiếu Huffman); mỗi ô ≤ 6 chữ (CELL6); vòng 2: cây hiện theo ba lớp, mỗi lớp một kho cùng hàng bảng; nút "cụm > hòa vốn?" và "thống kê đổi?" nêu lý do chọn; cung LZW ghi lý do hơn LZ78; ô kho (ii) ghi "hai phần" (ghi chú Nhận xét 11.21); dòng LZ77 ghi "ước" (báo cáo mạch 6, `s06-04`; báo cáo toàn bài P2); vòng 3: nút "cụm lặp dài?" thay "cụm > hòa vốn?" (hòa vốn so với thô không tách từ điển với Huffman); kho (ii) đi qua "hai phần khác?" đúng lý do của lời giải 11.6; cung gốc mang Mệnh đề 11.22; lá gạch chéo có 24 bit và hòa vốn 3 làm nguồn của $96\,000$; lá ảnh "hai tích"; ô (i) nêu lý do "dòng liền lặp" (báo cáo mạch 6 vòng 3).
- **Số đếm:** 58 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** `lec-11-topic-18`. **Mục tiêu:** 6.

#### `lec11-s06-05` — Câu hỏi tự kiểm tra

- **Mạch / bước:** mạch 6, câu hỏi tự kiểm tra (NT15); câu hỏi của mạch (NT33), lời giải hiện dần (NT-DSFA-16 (c)).
- **Mục đích; việc của sinh viên:** trả lời hai câu, nêu kết quả đã dùng, trước khi lời giải hiện.
- **Loại NT30:** danh sách hai câu, lời giải hiện dần.
- **Mặt trang:**
  - "**Câu hỏi:** khôi phục đúng ảnh: LZW 12 bit hay theo khối, $q=1$?"
  - fragment: "**Lời giải:** LZW; $q=1$ còn lệch (RMS $4{,}3$); ảnh chụp hiếm đạt $1{,}5$ điểm mỗi mã."
  - "**Câu hỏi:** $q=1$, $\sum Q_{uv}^2=5\,856$: cận sai số ảnh?"
  - fragment: "**Lời giải:**" cùng công thức hiển thị $$\beta(1)+\tfrac12=\tfrac12\sqrt{5\,856/64}+\tfrac12\approx5{,}28$$
- **Hình:** không.
- **Fragment:** hai bước, mỗi bước một dòng "Lời giải:".
- **Ghi chú diễn giả:** câu 1: Thuật toán 11.27 với $q=1$ vẫn mất dữ liệu (Ví dụ 11.2); LZW bảo đảm $y=x$ (Định lý 11.19), nhưng chỉ ngắn hơn ảnh gốc khi mỗi mã mô tả hơn $12/8=1{,}5$ điểm (Mệnh đề 11.20), điều ảnh chụp có cụm khớp ngắn không bảo đảm. Câu 2: $Q_{00}=2$, $Q_{77}=16$; $\beta(1)=\tfrac12\sqrt{5\,856/64}\approx4{,}78$; sau làm tròn điểm ảnh, $E_{\mathrm{RMS}}\le5{,}28$ (Định lý 11.29). Câu ôn thứ ba của ghi chú: MÃ-HÓA-LZ77 với $W=6$, $L=4$ trên `abcabcabcd` cho $(0,0,\mathrm a)$, $(0,0,\mathrm b)$, $(0,0,\mathrm c)$, $(3,4,\mathrm b)$, $(3,1,\mathrm d)$; giải mã $(3,4,\mathrm b)$ đọc $y_4$ vừa ghi. Câu 1 nối với cây: LZW đúng đặc tả nhưng có thể không ngắn hơn ảnh gốc, vì cụm khớp trên ảnh chụp ngắn. Câu 2: $5{,}28\le10$, nên $q=1$ an toàn theo cận. Nguồn: ghi chú, Câu hỏi ôn cuối chương.
- **Nguồn trong ghi chú:** Câu hỏi ôn cuối chương 2, 3 (câu 1 ở ghi chú diễn giả).
- **Quyết định:** thêm; vòng 1: câu mở chung bỏ, mỗi câu mang nhãn "Câu hỏi:"; lời giải câu 1 nêu điều kiện có lợi của LZW (báo cáo mạch 6, `s06-05`; báo cáo toàn bài, mục 2.2); vòng 2: lời giải câu 1 nêu lý do trước rồi điều kiện có lợi; lời giải câu 2 hiện đủ phép thay số (báo cáo mạch 6, `s06-05`); vòng 3: lời giải câu 1 tách kết luận và lý do, nối với lá gạch chéo của cây (báo cáo mạch 6 vòng 3).
- **Số đếm:** 39 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-21`. **Mục tiêu:** 3, 4, 6.

#### `lec11-s06-06` — Bài tập về nhà

- **Mạch / bước:** mạch 6, bài tập tổng hợp và bảng bài tập về nhà (NT15, NT-DSFA-10, BT-DSFA-11).
- **Mục đích; việc của sinh viên:** đọc đề bài tổng hợp, dùng lại TÌM-KHỚP-DÀI-NHẤT, CHÉP-TUẦN-TỰ và công thức số bit của mạch 2 trên một biến thể; tìm bài của từng mục.
- **Đầu vào; sản phẩm:** mạch 2 (`s02-04`, `s02-11`), vết năm bộ ba của Bài tập 11.8; dãy mười mục LZSS, 86 bit so với 70.
- **Loại NT30:** đề bài hai dòng cộng bảng `Mục | Bài tập`.
- **Mặt trang:**
  - "**Bài tập tổng hợp (Bài tập 11.9):** LZSS: cờ 0 và $(d,\ell)$ khi $\ell\ge3$, không thì cờ 1 và $x_{p+1}$; $x=$ `aacaacabcabaaac`, $W=6$, $L=4$."
  - "(a) Mục thứ tư; (b) cả dãy mục; (c) số bit, trường như LZ77, so với 70 của 11.8."
  - bảng `Mục | Bài tập`: Mở đầu | 11.1 ; LZ77 | 11.2; 11.7\*, 11.8\*; 11.9, 11.13, 11.14 ; LZ78, LZW | 11.3; 11.10\*, 11.11\*; 11.15, 11.16 ; Nén ảnh | 11.4, 11.5; 11.12\*; 11.17 ; Chọn phương pháp | 11.6
  - "\* trên lớp"
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** đề đầy đủ (exercises.md, Bài tập 11.9): mục $(0,d,\ell)$ chép $\ell$ ký tự từ khoảng lùi $d$ rồi tiến con trỏ $\ell$; mục $(1,c)$ ghi một ký tự rời rồi tiến 1; cận độ khớp là $\min(L,n-p)$ vì mục không mang ký tự kế; ba mục đầu là $(1,\mathrm a)$, $(1,\mathrm a)$, $(1,\mathrm c)$; bit cờ 1 bit, $d$ và $\ell$ theo Mệnh đề 11.9(e), ký tự rời 8 bit. Gợi ý: sau ba mục đầu, $p=3$; thử $d=1,2,3$. Lời giải: (a) $\ell(3)=4$, mục thứ tư $(0,3,4)$, $p=7$. (b) mười mục: $(1,\mathrm a)$, $(1,\mathrm a)$, $(1,\mathrm c)$, $(0,3,4)$, $(1,\mathrm b)$, $(0,3,3)$, $(1,\mathrm a)$, $(1,\mathrm a)$, $(1,\mathrm a)$, $(1,\mathrm c)$; hai mục chép, tám ký tự rời; tại $p=12$ độ khớp 2 nhỏ hơn ngưỡng. (c) $2\cdot7+8\cdot9=86$ bit, nhiều hơn 70 bit của LZ77, ít hơn 120 bit thô. Nhầm lẫn dễ gặp: giữ cận $\min(L,n-p-1)$ của LZ77. Bài 11.13–11.17 chạy gói mã `materials/lec-11/code/`. Mục thứ tư là $(0,3,4)$, tức $\ell>d$: chép tuần tự như ô LZ77 của bảng tổng kết. Nguồn: tệp bài tập, Bài tập 11.9 (Blelloch, CMU 15-499, nén bằng từ điển, trang chiếu 7).
- **Nguồn trong ghi chú:** `exercises.md` Bài tập 11.9; bài tập cuối các mục 1–6 của ghi chú; `exercises.md` 11.7–11.17.
- **Quyết định:** thêm theo cổng (mục 15): bài tập tổng hợp lấy từ `exercises.md`, không trùng recitation (NT-DSFA-10); 11.9 dùng lại ba kết quả của mạch 2 trên biến thể LZSS của Nhận xét 11.10; bảng xếp mọi bài 11.1–11.17, bài recitation ghi "(trên lớp)" (BT-DSFA-11). Đề trên mặt trang rút gọn, đủ dữ kiện để làm; đề đủ ở ghi chú diễn giả và tệp bài tập; vòng 1: đề ghi cờ trước trường (báo cáo mạch 6, `s06-06`); độ rộng trường (cờ 1 bit, $d$, $\ell$ theo Mệnh đề 11.9(e), ký tự 8 bit) ở ghi chú diễn giả để giữ trần 60; vòng 2: câu (c) nói độ rộng trường lấy như LZ77; bài recitation đánh dấu "\*" thay ba lần "(trên lớp)" (báo cáo mạch 6, `s06-06`); vòng 3: (c) nêu nguồn của 70 để không nhầm với thanh LZ77 70 của chuỗi khác (báo cáo mạch 6 vòng 3).
- **Số đếm:** 58 (mô phỏng `deck_lint`; trần 60, trang "Bài tập …" không có "Lời giải:"). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 1–6.

#### `lec11-s06-07` — Tài liệu tham khảo

- **Mạch / bước:** mạch 6, trang cuối của mạch Tổng kết (NT-DSFA-10); có nguồn của mọi ứng dụng ở `s01-10`.
- **Mặt trang:**
  - mục: "Nelson, Gailly (1996). *The Data Compression Book*, ấn bản 2, Chương 7–9, 11."
  - mục: "Ziv, Lempel (1977, 1978), *IEEE Trans. Inf. Theory*; Welch (1984), *IEEE Computer*."
  - mục: "Blelloch, CMU 15-499, *Algorithms in the Real World: Data Compression*; Cormen và cộng sự (2022)."
  - mục: "Ứng dụng: RFC 1950–1952; PNG 1.2; ISO 32000-1, §7.4; GIF, fdd000133; jpeg.org; `libjpeg.txt`."
  - "Ghi chú bài giảng · Bài tập"
- **Hình:** không.
- **Ghi chú diễn giả:** Blelloch là nguồn của Bài tập 11.7–11.12; Cormen và cộng sự (2022), Chương 2, 11 cho bất biến vòng lặp và bảng băm; Library of Congress là nơi công bố mô tả GIF 89a; ISO 32000-1:2008 bản Adobe công bố; libjpeg-turbo. Nguồn: ghi chú, mục tài liệu tham khảo; tệp bài tập.
- **Quyết định:** thêm; nguồn ứng dụng lên mặt trang theo bản giao việc; dòng bài tập chuyển sang bảng của `s06-06`; vòng 1: Blelloch và Cormen lên mặt trang (báo cáo mạch 6, `s06-07`).
- **Số đếm:** 59 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** `lec-11-topic-21`. **Mục tiêu:** —.

### Mạch 7 — Bài tập trên lớp (`#/7`, 14 trang, 60 phút)

Năm bài của `exercises.md` theo thứ tự tệp: 11.7, 11.8 (LZ77), 11.10, 11.11 (LZ78, LZW), 11.12 (nén theo khối, nhân ma trận). Mỗi bài một trang đề "Câu hỏi (Bài tập 11.k):" rồi một hay hai trang "Lời giải:" cùng tiêu đề, mỗi bước mang tên thủ tục hay nhãn bước của listing, có hình hoặc bảng có nhãn. Nguồn gốc mỗi bài (Blelloch, CMU 15-499, *Algorithms in the Real World: Data Compression*, số trang chiếu) ghi ở ghi chú diễn giả của trang đề; mặt trang mang số bài "Bài tập 11.k". Phân giờ như mục 1: 11.7 8 phút, 11.8 14 phút, 11.10 12 phút, 11.11 14 phút, 11.12 10 phút, trang tiêu đề 2 phút.

#### `lec11-s07-00` — Bài tập trên lớp (trang tiêu đề mạch, điểm vào mạch 7)

- **Mặt trang:** "7." trong `span.strand-number`; `h2` "Bài tập trên lớp"; `p.strand-keys` "chép chồng lấn · vết tìm khớp · cây từ điển · mã chưa có · chia khối". Không có `p.strand-lead` (NT-DSFA-17).
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 85 âm tiết):** Ý cốt lõi: năm chỗ dễ sai khi chạy tay LZ77, LZ78, LZW và khi đếm phép nhân lúc chia khối ảnh. năm bài lấy từ các câu hỏi trên trang chiếu của Blelloch cho CMU 15-499. Bài 11.7, 11.8 dùng Bổ đề 11.4 và Mệnh đề 11.9; 11.10 dùng Định lý 11.13; 11.11 dùng Mệnh đề 11.18; 11.12 dùng Mệnh đề 11.30 và 11.33. Bài 11.9 (LZSS) và 11.13–11.17 (chạy gói mã) làm ở nhà.
- **Quyết định:** thêm; vòng 2: câu dẫn nói vì sao luyện năm bài: năm chỗ dễ sai, nối với dòng từ khóa (báo cáo mạch 7, `s07-00`); vòng 3: bỏ dòng dẫn, ý cốt lõi chuyển vào ghi chú diễn giả; dòng từ khóa liệt kê kiến thức của mạch bằng thuật ngữ của ghi chú, không số hay đối tượng của ví dụ (NT-DSFA-17, người dùng 2026-12-23). **Số đếm:** — (trang tiêu đề). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 2–5.

#### `lec11-s07-01` — Bài tập: bộ ba $(2,9,\mathrm e)$ sau `abcd`

- **Mạch / bước:** mạch 7, đề Bài tập 11.7 (`exercises.md`, Mức nhận biết).
- **Mục đích; việc của sinh viên:** ghi chín phép gán của CHÉP-TUẦN-TỰ; chỉ ra phép gán đọc ô vừa ghi.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 11.7):** GIẢI-MÃ-LZ77 đã dựng $y=$ `abcd`, $p=4$, và đọc bộ ba $(\tA{2},\tB{9},\tC{\mathrm e})$."
  - "(a) Ghi phép gán ở từng bước chép $j=1,\ldots,9$ của CHÉP-TUẦN-TỰ và cho bản giải mã."
  - "(b) Bước chép nào đọc một ô được ghi ngay trong lần gọi này?"

```
GIẢI-MÃ-LZ77, mỗi bộ ba (d, ℓ, c):
  CHÉP-TUẦN-TỰ(y, d, ℓ)   ▷ chép
  nối c vào cuối y        ▷ ghi ký tự kế
CHÉP-TUẦN-TỰ(y, d, ℓ)
  p ← |y|
  với j = 1, …, ℓ theo thứ tự tăng:
    y[p+j] ← y[p+j−d]
```
- **Hình:** không (đề; `<pre>` nhắc vòng chép của listing `s02-06`, dòng báo hỏng bỏ).
- **Ghi chú diễn giả:** gợi ý: viết vị trí nguồn của bước $j$ theo $p$, $j$, $d$, rồi so với $p$. Nhầm lẫn thường gặp: dừng sau hai ký tự vì "chỉ có $d=2$ ký tự để chép", hoặc chép khối $y[3..11]$ một lần. Nguồn: `exercises.md` Bài tập 11.7; CMU-LZ, trang chiếu 6.
- **Quyết định:** thêm; vòng 1: `<pre>` nhắc vòng chép để sinh viên chạy tay không phải lật lại mạch 2 (báo cáo mạch 7, 11.7); vòng 2: `<pre>` có dòng gọi từ GIẢI-MÃ-LZ77, nên vai trò $d$, $\ell$, $c$ của bộ ba đọc được trên trang; bộ ba tô `\tA`, `\tB`, `\tC` (báo cáo mạch 7, `s07-01`).
- **Số đếm:** 46 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 2.

#### `lec11-s07-02` — Bài tập: bộ ba $(2,9,\mathrm e)$ sau `abcd`

- **Mạch / bước:** mạch 7, lời giải Bài tập 11.7.
- **Mặt trang:**
  - "**Lời giải:** *chép* $y_{4+j}\leftarrow y_{2+j}$, $j=1,\ldots,9$."
  - "(a) *ghi ký tự kế* $y_{14}=\mathrm e$: $y=$ `abcdcdcdcdcdce`, 14 ký tự."
  - "(b) $j\ge3$: nguồn $2+j>4$, ô ghi ở bước $j-2$."
- **Hình:** `chep-2-9-e-run-0..3.svg` (mục 5, `figure.handrun-stack`): 14 ô; lớp 0 ô 1–4 `abcd` "có sẵn"; lớp 1 hai mũi tên lùi 2 "j = 1, 2" từ ô 3, 4, ô 5–6 ghi c, d; lớp 2 bảy mũi tên bậc thang "j = 3 … 9" viền đậm, nhãn "vừa ghi", ô 7–13 ghi ký tự vừa chép, số $j$ nhỏ phía trên mỗi ô đích, ô 14 "e"; lớp 3 khung nhỏ bên phải "chép khối": đọc ô 3–11 một lần, chỉ có `cd`, nhãn "thiếu 7 ô". Luận điểm của hình là dòng (b).
- **Fragment:** ba bước (lời giải là vết chạy tay, được phép theo phân loại vòng 1): lớp 1 cùng dòng "Lời giải:"; lớp 2 cùng dòng (a); lớp 3 cùng dòng (b).
- **Ghi chú diễn giả:** bước kiểm của CHÉP-TUẦN-TỰ không báo hỏng vì $\ell=9\ge1$ và $1\le d=2\le p=4$. Chín phép gán: $y_5\leftarrow y_3=\mathrm c$, $y_6\leftarrow y_4=\mathrm d$, $y_7\leftarrow y_5$, …, $y_{13}\leftarrow y_{11}$. Bảy bước $j=3,\ldots,9$ đọc ô ghi ở bước $j-2$; bước 3 đọc $y_5$, ô ghi ở bước 1; hai bước đầu đọc $y_3$, $y_4$ có sẵn. Kiểm tra: $4+9+1=14$ ký tự; chín ký tự chép `cdcdcdcdc` lặp `cd` với chu kỳ $d=2$. Nguồn: `exercises.md` lời giải 11.7.
- **Quyết định:** thêm; vòng 1: hình bậc thang theo lớp và khung so với chép khối (báo cáo mạch 7, H1; Bài tập 11.13(c) cho 2 ký tự, thiếu 7); vòng 2: số lớp hình khớp ba fragment (`run-0..3`, khung "chép khối" thành lớp 3); ô đích ghi ký tự và $j$ (báo cáo mạch 7, mục 4.1, `s07-02`); vòng 3: bước *ghi ký tự kế* chuyển sang dòng (a), hiện cùng lớp có ô 14 (báo cáo mạch 7 vòng 3).
- **Số đếm:** 25 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 2.

#### `lec11-s07-03` — Bài tập: hoàn tất vết LZ77

- **Mạch / bước:** mạch 7, đề Bài tập 11.8 (Mức tính toán hoặc chứng minh).
- **Mục đích; việc của sinh viên:** lập bảng $\ell(d)$ ở hai vị trí; giải mã hai bộ ba cuối; đếm phép so.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 11.8):** $x=$ `aacaacabcabaaac`, $W=6$, $L=4$; bộ ba cuối $(\tA{3},\tB{3},\tC{\mathrm a})$, $(\tA{1},\tB{2},\tC{\mathrm c})$ từ $p=8$."
  - "(a) Tại $p=8$, $p=12$: lịch sử, nhìn trước, $g$, $\ell(d)$; vì sao đúng?"
  - "(b) Giải mã chúng từ `aacaacab`; bước nào đọc ô vừa ghi?"
  - "(c) Đếm phép so; đối chiếu cận $\min(W,p_t)(\ell_t+1)$."

```
TÌM-KHỚP-DÀI-NHẤT(x, p, W, L)
  g ← min(L, n − p − 1); d* ← 0; ℓ* ← 0
  với d = 1, …, min(W, p):
    ℓ ← 0
    trong khi ℓ < g và
          x[p+ℓ+1] = x[p+ℓ+1−d]:
      ℓ ← ℓ + 1
    nếu ℓ > ℓ*: (d*, ℓ*) ← (d, ℓ)  ▷ hòa: giữ d nhỏ
  trả (d*, ℓ*)
```
- **Hình:** không (đề; `<pre>` nhắc vòng *tìm khớp* của listing `s02-04`).
- **Ghi chú diễn giả:** gợi ý: tại $p=8$, lịch sử là sáu ký tự $x[3..8]$; với mỗi $d$, so $x_9,x_{10},\ldots$ với $x_{9-d},x_{10-d},\ldots$ tới lần đầu không khớp hoặc tới $g$. Nhầm lẫn thường gặp: quên $g=n-p-1$ ở $p=12$, cho $(1,3,\cdot)$ không có ký tự kế. Nguồn: `exercises.md` Bài tập 11.8; CMU-LZ, trang chiếu 5.
- **Quyết định:** thêm; chuỗi trùng chuỗi chạy của mạch 2; vòng 1: `<pre>` nhắc vòng so để câu (a), (c) đếm được trên lớp (báo cáo mạch 7, 11.8); vòng 2: `<pre>` có đủ dòng chọn khớp dài nhất và dòng trả; bộ ba tô `\tA`, `\tB`, `\tC` (báo cáo mạch 7, `s07-03`).
- **Số đếm:** 49 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 2.

#### `lec11-s07-04` — Bài tập: hoàn tất vết LZ77

- **Mạch / bước:** mạch 7, lời giải Bài tập 11.8(a).
- **Mặt trang:**
  - "**Lời giải:** (a) hợp lệ: $d\le\min(W,p)$, $\ell\le g$, $c$ sau khớp."
  - bảng `$d$ | 1 | 2 | 3 | 4 | 5 | 6`: $\ell(d)$, $p=8$, $g=4$ | 0 | 0 | 3 | 0 | 0 | 2 ; phép so, $p=8$ | 1 | 1 | 4 | 1 | 1 | 3 ; $\ell(d)$, $p=12$, $g=2$ | 2 | 0 | 1 | 0 | 0 | 1 ; phép so, $p=12$ | 2 | 1 | 2 | 1 | 1 | 2
  - "$p=8$: *phát bộ ba* $(3,3,\mathrm a)$, $p\leftarrow12$."
  - "$p=12$: $d=1$ chạm $g$; *phát bộ ba* $(1,2,\mathrm c)$, $p\leftarrow15$."
- **Hình:** `lz77-vet-run-0..2.svg` (mục 5, `figure.handrun-stack`): lớp 0 hai dải 15 ô trống. Lớp 1, dải trên "p = 8": nền "lịch sử" ô 3–8, ô 1–2 xám "ngoài cửa sổ", nền "nhìn trước" ô 9–12; cung "d = 3" từ ô 9–11 về ô 6–8 viền đậm; cung "d = 6" mờ, nhãn "ℓ = 2"; ô 12 "c = a". Lớp 2, dải dưới "p = 12": "lịch sử" ô 7–12, "nhìn trước" ô 13–15, ô 15 viền nét đứt, nhãn "ký tự kế"; nhãn "g = 2" dưới ô 13–14; cung "d = 1" viền đậm, hai nhãn "dừng ở g", "nguồn chồng"; ô 15 "c = c". Mọi nhãn ≤ 5 âm tiết. Luận điểm của hình là hai dòng cuối mặt trang.
- **Fragment:** hai bước (vết chạy tay): hai hàng $p=8$ của bảng, lớp 1 và dòng $p=8$; hai hàng $p=12$, lớp 2 và dòng $p=12$.
- **Ghi chú diễn giả:** tại $p=8$, lịch sử $x[3..8]=$ `caacab`, vùng nhìn trước $x[9..12]=$ `caba`; $x_9x_{10}x_{11}=$ `cab` khớp $x_6x_7x_8$, còn $x_{12}=\mathrm a\ne x_9=\mathrm c$. Tại $p=12$, lịch sử $x[7..12]=$ `abcaba`, vùng nhìn trước `aac`; $g=\min(4,2)=2$ chừa $x_{15}$ làm ký tự kế; với $d=1$, $x_{13}=x_{12}$ và $x_{14}=x_{13}$, rồi dừng vì $\ell=g$. Nguồn: `exercises.md` lời giải 11.8(a).
- **Quyết định:** thêm; vòng 1: hình hai dải có cửa sổ và cung khớp; hàng phép so cho từng $d$ để câu (c) đọc từ bảng (báo cáo mạch 7, H2, 11.8); vòng 2: hình thành `figure.handrun-stack` ba lớp khớp hai fragment; vùng nhìn trước tại $p=12$ là ô 13–15 theo Định nghĩa 11.5, $g=2$ ghi dưới ô 13–14; nhãn "dừng ở g", "ℓ = 2"; dòng đầu nêu vì sao bộ ba hợp lệ (báo cáo mạch 7, mục 4.2, 4.3, `s07-04`); vòng 3: nhãn "nguồn chồng" trên cung $d=1$ nối với Bài tập 11.7 và bước $j=2$ của lời giải (b) (báo cáo mạch 7 vòng 3).
- **Số đếm:** 29 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 2.

#### `lec11-s07-05` — Bài tập: hoàn tất vết LZ77

- **Mạch / bước:** mạch 7, lời giải Bài tập 11.8(b), (c).
- **Mặt trang:**
  - "**Lời giải:** (b) $(3,3,\mathrm a)$: *chép* $y_{8+j}\leftarrow y_{5+j}$, $j=1,2,3$; $\ell=d$: không chồng lấn."
  - "$(1,2,\mathrm c)$: *chép* $y_{13}\leftarrow y_{12}$, $y_{14}\leftarrow y_{13}$, bước $j=2$ đọc $y_{13}$ vừa ghi; $y=x$."
  - bảng `(c) Lượt | Phép so | Cận: $\min(W,p)$ lùi × $(\ell+1)$ phép so`: $p=8$ | $4+3+4\cdot1=11$ | $6\cdot(3+1)=24$ ; $p=12$ | $2+2+2+3\cdot1=9$ | $6\cdot(2+1)=18$
  - "Cả chuỗi: 5 bộ ba, $0+2+7+11+9=29$ phép so, $5\cdot(3+3+8)=70$ bit."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** sau $(3,3,\mathrm a)$, $y=$ `aacaacabcaba`. Bộ ba $(3,3,\mathrm a)$ có $\ell=d$, nên ba ô nguồn $y_6$, $y_7$, $y_8$ có trước khi chép. Phép so: một khoảng lùi tốn $\ell(d)+1$ phép khi dừng ở ký tự không khớp, $\ell(d)=g$ phép khi chạm cận. Tại $p=8$: $d=3$ tốn 4, $d=6$ tốn 3, bốn khoảng còn lại mỗi khoảng 1. Tại $p=12$: $d=1$ tốn 2 vì chạm cận, $d=3$ và $d=6$ mỗi khoảng 2, ba khoảng còn lại mỗi khoảng 1. Cả chuỗi: $0+2+7+11+9=29$ phép so. Kiểm tra: năm bộ ba phủ $1+2+5+4+3=15$ ký tự. Mỗi khoảng lùi $d$ so tối đa $\ell(d)+1$ lần (lần cuối là phép so hỏng), và không $d$ nào khớp dài hơn $\ell$ đã chọn, nên cận là số khoảng lùi nhân $\ell+1$. Đa số $d$ lệch ngay phép so đầu, nên 11 và 9 dưới nửa cận 24 và 18. Nguồn: `exercises.md` lời giải 11.8(b), (c).
- **Quyết định:** thêm; vòng 1: dòng (b) nói vì sao bộ ba thứ tư không chồng lấn (báo cáo mạch 7, 11.8(b)); chuỗi sau bộ ba ở ghi chú diễn giả; vòng 2: tiêu đề cột "Cận" ghi công thức, ô ghi $\ell+1$; cách đếm phép so ở ghi chú diễn giả; dòng cả chuỗi mang 5 bộ ba, 29 phép so, 70 bit chuyển từ `s02-10`, `s02-11` (báo cáo mạch 7, `s07-05`; báo cáo mạch 2, mục 1); vòng 3: tiêu đề cột cận nêu vai của hai thừa số; 14 bit tách thành $3+3+8$ (báo cáo mạch 7 vòng 3).
- **Số đếm:** 40 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 2.

#### `lec11-s07-06` — Bài tập: hoàn tất vết LZ78 trên cây từ điển

- **Mạch / bước:** mạch 7, đề Bài tập 11.10.
- **Mục đích; việc của sinh viên:** lập vết từ $x_7$; vẽ cây sáu nút; giải hai cặp cuối và kiểm Định lý 11.13.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 11.10):** $x=$ `aabaacabcabcb`; sáu cặp $(0,\tC{\mathrm a})$, $(1,\tC{\mathrm b})$, $(1,\tC{\mathrm a})$, $(0,\tC{\mathrm c})$, $(2,\tC{\mathrm c})$, $(5,\tC{\mathrm b})$; sau bốn cặp đầu, $i=0$."
  - "(a) Vết từ $x_7$: nút hiện tại, TRA-CON; ký tự nào phát $(2,\mathrm c)$, $(5,\mathrm b)$?"
  - "(b) Cây sau cặp cuối; các nút ĐỌC-CỤM(6) đi qua."
  - "(c) Giải hai cặp cuối: cụm, đoạn nối, nút; kiểm hai từ điển trùng."

```
MÃ-HÓA-LZ78, mỗi ký tự c:
  j ← TRA-CON(i, c)          ▷ tra con
  có j: i ← j
  không có: phát (i, c);
    THÊM-NÚT(i, c); i ← 0
hết chuỗi, i ≠ 0: phát (i, EOS)
GIẢI-MÃ-LZ78, cặp (i, c):
  w ← ĐỌC-CỤM(i); nối w c
  THÊM-NÚT(i, c)
```
- **Hình:** không (đề; `<pre>` nhắc vòng lặp của MÃ-HÓA-LZ78 và một lượt GIẢI-MÃ-LZ78, listing `s03-03`).
- **Ghi chú diễn giả:** gợi ý: cặp thứ $t$ thêm nút $t$ dưới nút $i_t$ qua cạnh $c_t$; dựng cây sau bốn cặp đầu (`s03-04`), rồi từ $x_7$ đi xuống từ gốc. Nhầm lẫn thường gặp: quên đặt lại $i\leftarrow0$ sau mỗi cặp. Nguồn: `exercises.md` Bài tập 11.10; CMU-LZ, trang chiếu 13.
- **Quyết định:** thêm; chuỗi trùng chuỗi chạy của mạch 3; vòng 1: câu (c) nói điều cần kiểm của Định lý 11.13 (báo cáo mạch 7, 11.10); vòng 2: `<pre>` nhắc vòng lặp của MÃ-HÓA-LZ78 như ba bài kia; ký tự của cặp tô `\tC` (báo cáo mạch 7, `s07-06`); vòng 3: `<pre>` thêm quy tắc kết thúc để dòng "không cặp `EOS`" của lời giải suy được (báo cáo mạch 7 vòng 3).
- **Số đếm:** 58 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 3.

#### `lec11-s07-07` — Bài tập: hoàn tất vết LZ78 trên cây từ điển

- **Mạch / bước:** mạch 7, lời giải Bài tập 11.10(a).
- **Mặt trang:**
  - "**Lời giải:** (a) từ gốc, *tra con* mỗi ký tự."
  - bảng `Ký tự | Nút trước | *tra con* | *phát cặp*, *thêm nút*`: $x_7=\mathrm a$ | 0 | 1 | — ; $x_8=\mathrm b$ | 1 | 2 | — ; **$x_9=\mathrm c$** | **2** | **✗** | **$(2,\mathrm c)$, 5 = `abc`** ; $x_{10}=\mathrm a$ | 0 | 1 | — ; $x_{11}=\mathrm b$ | 1 | 2 | — ; $x_{12}=\mathrm c$ | 2 | 5 | — ; **$x_{13}=\mathrm b$** | **5** | **✗** | **$(5,\mathrm b)$, 6 = `abcb`**
  - "Hết chuỗi với $i=0$: không cặp `EOS`."
- **Hình:** không (bảng).
- **Fragment:** bảy bước (vết chạy tay), mỗi bước một hàng; hai hàng phát cặp in đậm; dòng cuối cùng bước 7.
- **Ghi chú diễn giả:** bốn cặp đầu dựng nút 1 = `a`, 4 = `c` dưới gốc, 2 = `ab`, 3 = `aa` dưới nút 1. Sau mỗi cặp, nút hiện tại trở về gốc. Bảy phép tra ở đây cộng sáu phép của `s03-04` được 13, đúng số ở `s03-06`. Nguồn: `exercises.md` lời giải 11.10(a).
- **Quyết định:** thêm; vòng 1: vết theo hàng bằng fragment, hàng phát cặp in đậm, "✗" thay "không" (báo cáo mạch 7, 11.10(a)); vòng 2: tiêu đề cột "Nút trước" để không hiểu là nút sau khi tra (báo cáo mạch 7, ưu tiên 2).
- **Số đếm:** 29 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 3.

#### `lec11-s07-08` — Bài tập: hoàn tất vết LZ78 trên cây từ điển

- **Mạch / bước:** mạch 7, lời giải Bài tập 11.10(b), (c).
- **Mặt trang:**
  - "**Lời giải:** (b) ĐỌC-CỤM(6): `abcb`."
  - "(c) $(2,\mathrm c)$: *đọc cụm* `ab`, nối `abc`, thêm 5; $(5,\mathrm b)$: `abc`, nối `abcb`, thêm 6."
  - "Hai cây trùng nhau sau mỗi cặp; $y=x$."
- **Hình:** `lz78-cay-6-nut-slide.svg` (mục 5): gốc 0; cạnh ghi ký tự; 1 = a, 4 = c dưới gốc; 2 = ab, 3 = aa dưới 1; 5 = abc dưới 2, 6 = abcb dưới 5, hai nút 5, 6 viền đậm nhãn "mới"; đường 6 → 0 nét đứt viền đậm, nhãn "đọc lên: bcba", "đảo: abcb"; đường 0 → 1 → 2 → 5 nét chấm, nhãn "tra con" (bộ mã hóa đi xuống, bộ giải mã đi lên trên cùng cây). Luận điểm của hình là dòng cuối mặt trang.
- **Ghi chú diễn giả:** các nút 3, 4, 6 là lá. Trước cặp thứ năm, $y=$ `aabaac` và bộ giải mã có các nút 1–4 như bộ mã hóa. Sau cặp thứ năm, hai từ điển có cùng sáu mục $D[0],\ldots,D[5]$ và $y=x[1..9]$; sau cặp thứ sáu, cùng bảy mục và $y=x$: kết luận của Định lý 11.13 với $t=5$, $t=6$. Kiểm tra: sáu cụm dài $1+2+2+1+3+4=13$. Nguồn: `exercises.md` lời giải 11.10(b), (c).
- **Quyết định:** thêm; vòng 1: hình có ký tự trên cạnh, nút mới và thứ tự đọc lên rồi đảo; dòng (c) gom hai cặp; dòng cuối nêu kết luận của Định lý 11.13 (báo cáo mạch 7, H3); vòng 2: thêm đường "tra con" đi xuống bên cạnh đường đọc cụm đi lên (báo cáo mạch 7, ưu tiên 2).
- **Số đếm:** 28 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 3.

#### `lec11-s07-09` — Bài tập: đoạn $\chi S\chi S\chi$ và mã chưa có của LZW

- **Mạch / bước:** mạch 7, đề Bài tập 11.11.
- **Mục đích; việc của sinh viên:** chạy hai thuật toán LZW; kiểm từng lượt với $\texttt{next\_code}$; giải thích vì sao đoạn $\chi S\chi S\chi$ không gây mã chưa có ở đây.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 11.11):** $x=$ `aacaacabcabaaac`; $\mathrm a=97$, $\mathrm b=98$, $\mathrm c=99$; $x$ chứa `aacaaca` ($\chi=\mathrm a$, $S=$ `ac`), `aaa` ($S$ rỗng)."
  - "(a) MÃ-HÓA-LZW: dãy mã, cụm phát, mục thêm."
  - "(b) GIẢI-MÃ-LZW: so mỗi mã với $\texttt{next\_code}$; lượt nào đi nhánh mã chưa có?"
  - "(c) Cụm phát liền nhau nào gây mã chưa có; vì sao (a) không có?"

```
▷ GIẢI-MÃ-LZW, lượt t, mã k
nếu k < next_code: e ← D[k]
nếu k = next_code: e ← w first(w)
nếu k > next_code: báo dòng hỏng
thêm mục w·first(e); w ← e  ▷ thêm mục
▷ w: cụm lượt trước, w = χS,
▷ χ = first(w)
▷ MÃ-HÓA-LZW thêm mục ngay khi phát
```
- **Hình:** không (đề; `<pre>` nhắc ba nhánh của listing `s03-10`).
- **Ghi chú diễn giả:** gợi ý: mã đầu là một byte; mỗi lần phát mã trừ lần cuối, bộ mã hóa thêm cụm vừa phát nối ký tự làm TRA-CỤM thất bại. Hai đoạn có $\chi=\mathrm a$. Nhầm lẫn thường gặp: cho rằng có đoạn $\chi S\chi S\chi$ thì chắc chắn gặp mã chưa có. Chuỗi của trang chiếu 5. Nguồn: `exercises.md` Bài tập 11.11; CMU-LZ, trang chiếu 16.
- **Quyết định:** thêm; vòng 1: $\chi=\mathrm a$ như đề của `exercises.md`; `<pre>` ba nhánh cho câu (b) (báo cáo mạch 7, 11.11); vòng 2: `<pre>` có dòng *thêm mục* và chú thích định nghĩa $\chi$, $S$ theo $w$ (báo cáo mạch 7, `s07-09`); vòng 3: (a) hỏi cụm phát thay vị trí (hình lời giải vẽ vị trí); `<pre>` nói bộ mã hóa thêm mục ngay khi phát, gốc của độ chậm một lượt (báo cáo mạch 7 vòng 3).
- **Số đếm:** 56 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 3.

#### `lec11-s07-10` — Bài tập: đoạn $\chi S\chi S\chi$ và mã chưa có của LZW

- **Mạch / bước:** mạch 7, lời giải Bài tập 11.11(a), (b).
- **Mặt trang:**
  - "**Lời giải:** (a), (b) mỗi cột một lần *phát mã*."
  - bảng `$t$ | 1 | 2 | 3 | 4 | **5** | 6 | **7** | 8 | 9`: cụm phát | $\mathtt{a}$ | $\mathtt{a}$ | $\mathtt{c}$ | $\mathtt{aa}$ | **$\mathtt{ca}$** | $\mathtt{b}$ | **$\mathtt{cab}$** | $\mathtt{aa}$ | $\mathtt{ac}$ ; mã | 97 | 97 | 99 | 256 | **258** | 98 | **260** | 256 | 257 ; mục thêm, giải mã | — | $256=\mathtt{aa}$ | $257=\mathtt{ac}$ | $258=\mathtt{ca}$ | $259=\mathtt{aac}$ | $260=\mathtt{cab}$ | $261=\mathtt{bc}$ | $262=\mathtt{caba}$ | $263=\mathtt{aaa}$ ; $\texttt{next\_code}$ | — | 256 | 257 | 258 | **259** | 260 | **261** | 262 | 263
  - "Giải mã chậm một cột: cần ký tự đầu cụm kế."
  - "Cột đậm: mã nhỏ hơn $\texttt{next\_code}$, không có mã chưa có."
- **Hình:** không (bảng).
- **Fragment:** không (bảng đọc theo cột; hai cột $t=5$, $t=7$ in đậm là hai lượt có $k_t=\texttt{next\_code}-1$).
- **Ghi chú diễn giả:** mục thêm theo thứ tự: 256 = `aa`, 257 = `ac`, 258 = `ca`, 259 = `aac`, 260 = `cab`, 261 = `bc`, 262 = `caba`, 263 = `aaa`. Cụm phát: `a`, `a`, `c`, `aa`, `ca`, `b`, `cab`, `aa`, `ac`. Hai lượt $t=5$ và $t=7$ có $k_t=\texttt{next\_code}-1$: mục 258 và 260 vừa được thêm ở lượt liền trước, nên mã đã có. Kiểm tra: nối các cụm được $x$; tám mục bộ giải mã thêm trùng tám mục bộ mã hóa thêm. Vị trí bắt đầu của chín cụm phát: 1, 2, 3, 4, 6, 8, 9, 12, 14. $\texttt{next\_code}=256+(t-2)$ khi $t\ge2$. Bộ giải mã thêm chậm một lượt so với bộ mã hóa. Bộ mã hóa thêm cùng các mục sớm một cột: 256 = `aa` ngay sau mã thứ nhất. Mã chưa có chỉ xảy ra khi bộ mã hóa dùng ngay mục nó vừa thêm ở cột trước, mục bộ giải mã chưa kịp thêm. Nguồn: `exercises.md` lời giải 11.11(a), (b).
- **Quyết định:** thêm; bảng ngang chín cột thay cho hai bảng dọc của tệp bài tập (≤ 8 hàng mỗi bảng); vòng 1: hàng cụm phát nối dãy mã với chuỗi; $\texttt{next\_code}$ ở $t=1$ là "—" vì lượt đầu không so; hai cột sát nhánh mã chưa có in đậm; công thức $256+(t-2)$ như `s03-12` (báo cáo mạch 7, 11.11(a), (b)); mục thêm ở ghi chú diễn giả; vòng 2: hàng "mục thêm" thay hàng "vị trí" (vị trí có ở hình `s07-11`), để thấy $k_5=258$ là mục thêm ở cột $t=4$; dòng cuối nối cột đậm với nhánh mã chưa có (báo cáo mạch 7, `s07-10`); vòng 3: hàng "mục thêm" ghi rõ phía giải mã; dòng cuối nói lý do chậm một cột (báo cáo mạch 7 vòng 3).
- **Số đếm:** 39 (mô phỏng `deck_lint`; trần 40). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 3.

#### `lec11-s07-11` — Bài tập: đoạn $\chi S\chi S\chi$ và mã chưa có của LZW

- **Mạch / bước:** mạch 7, lời giải Bài tập 11.11(c).
- **Mặt trang:**
  - "**Lời giải:** (c) cần hai cụm phát liền nhau $\chi S$, $\chi S\chi$."
  - "`aacaaca`: cụm ở vị trí 1 là `a`, không `aac`."
  - "`aaa`: TRA-CỤM kéo cụm vị trí 12 thành `aa`."
- **Hình:** `lzw-cum-phat-slide.svg` (mục 5): 15 ô `aacaacabcabaaac`; ngoặc trên mỗi cụm phát kèm mã (97, 97, 99, 256, 258, 98, 260, 256, 257); ngoặc nét đứt "χSχSχ" dưới ô 1–7 và ô 12–14, nhãn "cần, chưa đủ"; ở ô 1 nhãn "cụm: a", ở ô 12–13 nhãn "cụm: aa"; hai dải mờ phía trên đoạn cho hai cụm cần có "χS", "χSχ", nhãn "không đúng đầu"; trên ô 1–3 dải mờ "cần: aac", trên ô 4–7 "cần: aaca", ở ô 1 thêm "chỉ có một byte"; trên ô 12 "cần: a", trên ô 13–14 "cần: aa", ở ô 12–13 "256 = aa đã thêm". Bố cục: ngoặc cụm thật kèm mã ở trên dải ô, dải mờ "cần: …" ở dưới, so theo chiều dọc. Mọi nhãn ≤ 5 âm tiết. Luận điểm của hình là dòng đầu mặt trang.
- **Ghi chú diễn giả:** theo chứng minh Mệnh đề 11.18, $k_t=\texttt{next\_code}$ khi và chỉ khi $w_t=w_{t-1}\operatorname{first}(w_{t-1})$; chiều ngược đúng vì mỗi cụm có một mã. Đoạn $x[1..7]$: lúc ở vị trí 1, từ điển chỉ có cụm một byte; mục `aac` chỉ được thêm ở lần phát thứ tư. Đoạn $x[12..14]$: mục 256 = `aa` đã có, nên cụm kế bắt đầu ở vị trí 14. Đoạn $\chi S\chi S\chi$ là điều kiện cần, không đủ: vị trí các cụm phát còn phải rơi đúng đầu đoạn. Ở `abababa` (`s03-11`), `ab` ở vị trí 3 và `aba` ở vị trí 5 có đúng dạng đó. Nguồn: `exercises.md` lời giải 11.11(c).
- **Quyết định:** thêm; vòng 1: hình đặt cụm phát thật cạnh hai cụm cần có (báo cáo mạch 7, H4); chữ giữ nguyên vì trang ở trần 30 (mục 17); vòng 2: nhãn "cần: …" đặt cụm cần có cạnh cụm thật bằng chuỗi ký tự, không cần tự thay $\chi$, $S$ (báo cáo mạch 7, `s07-11`); vòng 3: nhãn "cần, chưa đủ" nói điều kiện cần; "đã thêm" thay "có sẵn" để không lẫn với từ điển nạp sẵn; cụm thật và cụm cần có đối xứng qua dải (báo cáo mạch 7 vòng 3).
- **Số đếm:** 30 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 3.

#### `lec11-s07-12` — Bài tập: biến đổi trên toàn ảnh và mã hóa theo khối

- **Mạch / bước:** mạch 7, đề Bài tập 11.12 (Mức vận dụng).
- **Mục đích; việc của sinh viên:** dùng ba mục tiêu của phép biến đổi và chi phí để giải thích vì sao chia khối; đếm phép nhân bốn cách.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 11.12):** biến đổi nén ảnh nhắm ba mục tiêu."
  - "Khử tương quan (decorrelate); nhiều hệ số nhỏ; hàm cơ sở (basis function) mắt bỏ qua được."
  - "(a), (b) Vì sao DCT trên toàn ảnh kém; khắc phục thế nào?"
  - "(c) CHEETAH.GS, $m=200\cdot320$: $F=T_{200}AT_{320}^{\top}$ ($T_k$: DCT cỡ $k$); nhân theo tổng kép, hai tích; so với (b)."
- **Hình:** không.
- **Ghi chú diễn giả:** khử tương quan: điểm gần nhau giúp đoán nhau, hệ số sau biến đổi thì không; hàm cơ sở của DCT là các mẫu cosine dựng từ hàng của $T$. Gợi ý: xét lại từng mục tiêu khi vùng biến đổi lớn dần, rồi xét số số hạng của mỗi hệ số. $T_{\mathrm h}$, $T_{\mathrm w}$ là ma trận DCT cỡ 200 và 320. Ba mục tiêu theo tên của mạch 4: khử tương quan là dồn năng lượng vào vài hệ số; nhiều hệ số nhỏ là nhiều số 0 sau lượng tử hóa; hàm cơ sở mắt bỏ qua được là các mẫu $(u,v)$ tần số cao, nơi bước lượng tử lớn. Tổng kép là DCT-KHỐI theo định nghĩa; hai tích là DCT-MA-TRẬN. Nguồn: `exercises.md` Bài tập 11.12; CMU-L, trang chiếu 11.
- **Quyết định:** thêm; vòng 2: câu (c) định nghĩa ma trận DCT cỡ $k$ ngay trên mặt trang; ba mục tiêu giữ như `exercises.md` (báo cáo mạch 7, `s07-12`); vòng 3: (c) nêu $m=200\cdot320$; ghi chú diễn giả nối ba mục tiêu với tên của mạch 4 và tên hai thủ tục; đề giữ nguyên văn `exercises.md` (BT-DSFA-11) (báo cáo mạch 7 vòng 3).
- **Số đếm:** 60 (mô phỏng `deck_lint`; trần 60). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 4, 5.

#### `lec11-s07-13` — Bài tập: biến đổi trên toàn ảnh và mã hóa theo khối

- **Mạch / bước:** mạch 7, lời giải Bài tập 11.12.
- **Mặt trang:**
  - "**Lời giải:** (a) điểm xa ít tương quan: khối lớn không dồn năng lượng hơn $8\times8$."
  - "(b) Khối $8\times8$: $16m$ phép nhân."
  - "(c) Cả ảnh gấp $1\,000$ và $32{,}5$ lần."
- **Hình:** `toan-anh-theo-khoi-slide.svg` (mục 5): bốn thanh ngang thang log. Thanh 1 "toàn ảnh, tổng kép" với ba nhãn tách "m hệ số", "× m số hạng", "× 2", rồi $2m^2$ và $8{,}2\cdot10^9$; thanh 2 "toàn ảnh, hai tích" với hai nhãn tách "tích 1: m × 200", "tích 2: m × 320", $3{,}3\cdot10^7$; thanh 3 "theo khối, tổng kép" với "m/64 khối", "× 8 192", rồi $128m$, $8{,}2\cdot10^6$; thanh 4 "theo khối, hai tích" với "m/64 khối", "× 1 024", rồi $16m$, $1{,}0\cdot10^6$; mỗi nhãn một `<text>`; ngoặc "×1 000" nối thanh 1 với thanh 3, "×32,5" nối thanh 2 với thanh 4. Cạnh thanh 3 nhãn nhỏ "khối mẫu: F₀₀ 79,8 %". Dải nhỏ bên dưới, nhãn "bộ nhớ (điểm)", hai thanh bộ nhớ "cả ảnh: 64 000", "dải: 2 560". Mọi nhãn ≤ 5 âm tiết. Luận điểm của hình là dòng (c).
- **Ghi chú diễn giả:** (a) các điểm cách nhau mười lăm, hai mươi vị trí hầu như không giúp đoán nhau, nên khối $64\times64$ có thể không nén tốt hơn nhiều so với bốn khối $16\times16$ (Nelson và Gailly 1996, Chương 11, tr. 255); mục tiêu 3 không đòi vùng lớn; mỗi hệ số là tổng trên mọi điểm của vùng: $m$ hệ số, $m$ số hạng, hai phép nhân, $2m^2$, gấp $m/64$ lần $128m$; còn phải giữ cả $m$ điểm trong bộ nhớ. (b) Trên khối mẫu, 28 hệ số $u+v\ge8$ giữ $4{,}6\,\%$ năng lượng; với $q=2$, 30 hệ số khác 0, sai số $4{,}18\le\beta(2)$; khi $q>5$, biên khối hiện thành ô vuông. (c) $m=64\,000$: $8\,192\,000\,000$; $33\,280\,000=20\,480\,000+12\,800\,000$; $8\,192\,000$; $1\,024\,000$. Hai tích của toàn ảnh vẫn tốn hơn tổng kép theo khối. Kiểm tra: $m/64=1\,000=25\cdot40$ khối. Nguồn: `exercises.md` lời giải 11.12.
- **Quyết định:** thêm; bảng bốn số của tệp bài tập lên hình thanh (NT30: so sánh số); vòng 1: dòng (a) thêm bộ nhớ, dòng (c) nói phép so; hình có công thức ở thanh và ngoặc tỷ số (báo cáo mạch 7, H5); vòng 2: hình mang cách đếm "số hệ số × số số hạng × 2" như `s04-14` và hai thanh bộ nhớ; dòng (a) nói hệ quả về năng lượng, phép nhân và bộ nhớ ra hình (báo cáo mạch 7, `s07-13`); vòng 3: (a) có vế so sánh, dựa vào nhãn $F_{00}$ 79,8 % của khối mẫu; nhãn đếm $m/64$ khối nhân số phép nhân mỗi khối cho $128m$, $16m$ và hai tích tách $200m$, $320m$; dòng bộ nhớ chuyển lên hình (báo cáo mạch 7 vòng 3).
- **Số đếm:** 30 (mô phỏng `deck_lint`; trần 30). **note-topic-id:** `lec-11-topic-22`. **Mục tiêu:** 4, 5.

## 7. Bản đồ mục tiêu (NT34)

| Mục tiêu (trên `s01-03`) | Trang | Bài tập |
|---|---|---|
| 1. Tính tốc độ bit và sai số RMS | `s01-06`, `s01-08`, `s01-09`; `s06-06` | 11.1 |
| 2. Mã hóa, giải mã LZ77 và chứng minh khôi phục đúng | `s01-02`, `s01-07`, `s01-11`, `s02-01` đến `s02-12`; `s06-02`, `s06-03`, `s06-06`; `s07-01` đến `s07-05` | 11.2, 11.7, 11.8, 11.9 (tổng hợp, `s06-06`), 11.13, 11.14 |
| 3. Mã hóa, giải mã LZ78, LZW, kể cả mã chưa có | `s01-11`, `s03-01` đến `s03-14`; `s06-02`, `s06-03`, `s06-05`, `s06-06`; `s07-06` đến `s07-11` | 11.3, 11.10, 11.11, 11.15, 11.16 |
| 4. Nén một khối $8\times8$, chặn sai số theo bước lượng tử | `s01-02`, `s01-11`, `s04-01` đến `s04-13`, `s04-15`; `s06-02`, `s06-03`, `s06-05`, `s06-06`; `s07-12`, `s07-13` | 11.4, 11.12, 11.17 |
| 5. Đếm phép nhân của DCT, chọn hệ số chất lượng | `s01-11`, `s04-14`, `s05-01` đến `s05-08`; `s06-02`, `s06-03`, `s06-06`; `s07-12`, `s07-13` | 11.5, 11.12, 11.17 |
| 6. Chọn phương pháp nén theo đặc tả, dữ liệu | `s01-10`, `s06-01`, `s06-04`, `s06-05`, `s06-06` | 11.6 |

Bảng khớp trường "Mục tiêu" của từng trang ở mục 6. Trang không gắn mục tiêu nào là các trang khung NT11, NT15 (`s01-01`, `s01-04`, `s01-05`, `s06-07`) và các trang tiêu đề mạch; `s01-03` nêu cả sáu. Mục tiêu 6 trên mặt trang rút gọn "đặc tả khôi phục, dạng dư thừa của dữ liệu và bộ nhớ" của ghi chú thành "đặc tả, dữ liệu" (≤ 12 âm tiết); ba yếu tố đủ ở `s06-04`.

## 8. Câu hỏi của mạch (NT33)

| Mạch | Trang | Câu hỏi | Lời giải trên mặt trang | Nhầm lẫn mà phương án sai dựa vào |
|---|---|---|---|---|
| 1 | `s01-09` | (theo Bài tập 11.1) $\varepsilon=10$: trong bảng, $q$ lớn nhất và tốc độ bit? | fragment: công thức $q=2$ ($6{,}9\le10$), $R=8\cdot18\,367/(320\cdot200)\approx2{,}30<8$; mạch 5 dò đủ tám $q$, được $q=4$ | "$q=25$, ít byte nhất" bỏ qua ngưỡng |
| 2 | `s02-05` ▶ | tại $p=3$, thử $d=1,2,3$ tốn mấy phép so? | $1+2+4=7$; $\ell=4$ vượt $d$; nhãn lớp 3: $d=3$ chạm $g$, không có phép so hỏng | "$\ell\le d$" (Bổ đề 11.4, nhầm lẫn của ghi chú); quên phép so hỏng |
| 3 | `s03-11` ▶ | mã 258 khi $\texttt{next\_code}=258$: $e=$ `ab`, `aba` hay báo hỏng? | `aba`, tức $w\,\operatorname{first}(w)$ | "bộ giải mã luôn có mục của mã vừa đọc" (ghi chú, sau Mệnh đề 11.18) |
| 4 | `s04-06` | $q=2$, $F_{01}=-18$: $\hat F_{01}$ là $-3$, $-4$ hay $-3{,}6$? | bước *lượng tử* của `s04-09` ▶: $-18/5\mapsto-4$, lệch $2\le2{,}5$ | cắt cụt thương (DCT.C, Nhận xét 11.31); quên làm tròn |
| 5 | `s05-06` ▶ | CLOWN.GS dừng ở $q$ nào, sau mấy lần thử? | $q=5$, 4 lần | một $q$ chung; duyệt tăng dần (câu tự kiểm tra 2 của §5) |
| 6 | `s06-05` | hai câu, mỗi câu mang nhãn "Câu hỏi:" | fragment từng câu | "nén theo khối với $q$ nhỏ là không mất dữ liệu" |
| 6 | `s06-01` | câu hỏi trung tâm của bài nhắc lại (NT15), không phải câu hỏi mới của mạch | fragment hai dòng trả lời có điều kiện | — |
| 7 | mỗi trang đề | "Câu hỏi (Bài tập 11.k):" | trang "Lời giải:" kế tiếp | ghi ở ghi chú diễn giả trang đề |

## 9. Số đã tính lại

Mọi số trên mặt trang lấy từ ghi chú, `exercises.md` hoặc tính lại bằng gói `materials/lec-11/code/` (`check_practice.py -q`: "Mọi phép kiểm của Bài 11 đều đạt.", 2026-12-23):

- `ma_hoa_lz77("aacaacabcabaaac", 6, 4)` → $(0,0,\mathrm a)$, $(1,1,\mathrm c)$, $(3,4,\mathrm b)$, $(3,3,\mathrm a)$, $(1,2,\mathrm c)$; phép so $0+2+7+11+9=29$.
- `ma_hoa_lz77("aabaacabcabcb", 2, 4)` → 10 bộ ba, 7 bộ ba có $\ell=0$, $10\cdot12=120$ bit; với $W=6$: $(0,0,\mathrm a)$, $(1,1,\mathrm b)$, $(3,2,\mathrm c)$, $(5,2,\mathrm c)$, $(3,3,\mathrm b)$, 70 bit.
- `ma_hoa_lz78("aabaacabcabcb")` → sáu cặp, $6\cdot12=72$ bit ($M=8$); 13 phép tra con.
- `ma_hoa_lzw("abababa")` → 97, 98, 256, 258; `ma_hoa_lzw("aabaacabcabcb")` → mười mã, 90 bit; `ma_hoa_lzw("aacaacabcabaaac")` → 97, 97, 99, 256, 258, 98, 260, 256, 257.
- $\sqrt{136/8}=\sqrt{17}\approx4{,}123$; $8\cdot18\,367/64\,000=2{,}296$; $34\,596/43\,372=0{,}798$.
- $\sum Q_{uv}^2=5\,856$, $21\,184$, $46\,048$ cho $q=1,2,3$; $\beta(1)\approx4{,}783$, $\beta(2)\approx9{,}097$, $\beta(3)\approx13{,}412$.
- Khối CHEETAH.GS, $q=2$: 30 hệ số khác 0, 205 bit ($139+66$), $205/64=3{,}20$ bit mỗi điểm; thứ tự hàng 199 bit; $E_{\mathrm{RMS}}(A,\tilde A)=4{,}18$, $E_{\mathrm{RMS}}(P,\tilde P)=4{,}21$ (Ví dụ 11.9, `nen_khoi.py`).
- $64\cdot64\cdot2=8\,192$; $2\cdot64\cdot8=1\,024$; $1\,000$ khối: $8\,192\,000$ và $1\,024\,000$; $5\cdot2\,048\,000=10\,240\,000$; $8\cdot2\,048\,000=16\,384\,000$.
- $11\,731+8\,636=20\,367$; $11\,731+9\,674=21\,405$; hiệu $1\,038$, $4{,}8\,\%$.
- Vòng 1: lượt 3 của `s02-05` tốn $1+2+4=7$ phép so; Bài tập 11.8: phép so theo $d=1,\ldots,6$ là 1, 1, 4, 1, 1, 3 ($p=8$, tổng 11) và 2, 1, 2, 1, 1, 2 ($p=12$, tổng 9), `ma_hoa_lz77` cho cùng tổng; ký tự mỗi đơn vị mã trên `aabaacabcabcb`: $13/5=2{,}6$, $13/6\approx2{,}17$, $13/10=1{,}3$, so với hòa vốn $14/8=1{,}75$, $12/8=1{,}5$, $9/8=1{,}125$; $8\cdot256m=131\,072\,000$; $\texttt{next\_code}=256+(t-2)$; $\beta(1)+\tfrac12\approx5{,}28$.
- Vòng 2: $8\cdot18\,367=146\,936$; ba lượt đầu của `s02-05`: phép so $0+2+7=9$, cận $\min(W,p)(\ell+1)$ là $0$, $1\cdot2=2$, $3\cdot5=15$, tổng 17; $\tau=3=1+\lceil7/5\rceil$; $3\cdot14=42<64$, $8/3\approx2{,}67$; vết $r$ của khối mẫu theo zigzag (gói `nen_khoi.py`): $h$ 62, −4, 4, −1, −5, 2, −1, 3, −3, −1, 0, 0, 0, −1, 2, $r=1,2,3$ ở vị trí 11–13, khác 0 cuối ở vị trí 55, $r=9$ trả về; $139+10\cdot6+6=205$; $F_{76}=-6$, $Q_{76}=1+14\cdot2=29$, $-6/29\mapsto0$; $B_{00}=196/\sqrt8\approx69{,}30$ (hàng 0 của $P$ tổng $1\,220$, trừ $8\cdot128$); $8\cdot256m=131\,072\,000$; LZW trên `aabaacabcabcb`: 97, 97, 98, 256, 99, 257, 260, 98, 99, 98, bảy mã một ký tự (`lzw.py`); LZ78 trên `aabaac`: $(0,\mathrm a)$, $(1,\mathrm b)$, $(1,\mathrm a)$, $(0,\mathrm c)$ (`lz78.py`).
- Bài tập 11.12(c): $2m^2=8\,192\,000\,000$; $64\,000\cdot(200+320)=33\,280\,000$; $1\,000$ lần, $520/16=32{,}5$ lần.

## 10. Ngân sách và mật độ (đo)

Bộ đếm: `/tmp/claude-1000/s/763206321260/scratchpad/lec11/chk-sb-dem-11.py` (mô phỏng `deck_lint.py`: token ngoài KaTeX cộng một mỗi công thức nội dòng; chữ trong ô bảng; không đếm tiêu đề, công thức hiển thị, khối mã giả, ghi chú diễn giả). Bộ kiểm dòng: `chk-sb-dong-11.py` (LINE20, PARA2, INLINEREL, TITLE16, CELL6, LIST4, LINES8) không còn mục nào ngoài TITLE16 của bốn trang tiêu đề mạch, do bộ kiểm đọc cả phần ngoặc "(trang tiêu đề mạch, …)" của dòng tiêu đề storyboard; tên mạch trên mặt trang ≤ 16 âm tiết.

- Phần giảng: 72 trang; 66 trang được đếm; trung vị **30**; lớn nhất 60 (trần 60); 34 trang ≤ 30.
- Recitation: 14 trang; 13 trang được đếm; trung vị 39. Cả deck: trung vị 30, 40 trong 79 trang ≤ 30.
- Trang vượt trần công cụ: **0**; vượt 1,5 lần trần: 0. Đo lại sau khi sửa theo vòng 3 (mục 20); bộ đếm áp trần 50 cho trang "Tính đúng:", "Ý tưởng chứng minh:" kể cả khi có hình (NT-DSFA-16 (c)).

| Trang | Số đếm | Trần | Hình |
|---|---:|---:|---|
| `s01-02` | 30 | 40 | — |
| `s01-03` | 60 | 60 | — |
| `s01-04` | 56 | 60 | — |
| `s01-05` | 30 | 40 | — |
| `s01-06` | 29 | 30 | có |
| `s01-07` | 29 | 30 | có |
| `s01-08` | 38 | 40 | — |
| `s01-09` | 38 | 40 | — |
| `s01-10` | 40 | 40 | — |
| `s01-11` | 24 | 30 | có |
| `s02-01` | 39 | 40 | — |
| `s02-02` | 50 | 50 | có |
| `s02-03` | 28 | 30 | có |
| `s02-04` | 30 | 40 | — |
| `s02-05` | 29 | 30 | có |
| `s02-06` | 21 | 40 | — |
| `s02-07` | 24 | 30 | có |
| `s02-08` | 38 | 40 | — |
| `s02-09` | 50 | 50 | — |
| `s02-10` | 30 | 40 | — |
| `s02-11` | 40 | 40 | — |
| `s02-12` | 54 | 60 | — |
| `s03-01` | 30 | 30 | có |
| `s03-02` | 30 | 30 | có |
| `s03-03` | 28 | 40 | — |
| `s03-04` | 29 | 30 | có |
| `s03-05` | 50 | 50 | có |
| `s03-06` | 40 | 40 | — |
| `s03-07` | 30 | 30 | có |
| `s03-08` | 28 | 40 | — |
| `s03-09` | 30 | 30 | có |
| `s03-10` | 23 | 40 | — |
| `s03-11` | 27 | 30 | có |
| `s03-12` | 48 | 50 | có |
| `s03-13` | 28 | 30 | có |
| `s03-14` | 45 | 60 | — |
| `s04-01` | 38 | 40 | — |
| `s04-02` | 26 | 30 | có |
| `s04-03` | 28 | 30 | có |
| `s04-04` | 45 | 50 | — |
| `s04-05` | 26 | 30 | có |
| `s04-06` | 38 | 40 | — |
| `s04-07` | 30 | 30 | có |
| `s04-08` | 26 | 40 | — |
| `s04-09` | 29 | 30 | có |
| `s04-10` | 28 | 40 | — |
| `s04-11` | 30 | 40 | — |
| `s04-12` | 49 | 50 | — |
| `s04-13` | 48 | 50 | — |
| `s04-14` | 29 | 40 | — |
| `s04-15` | 40 | 60 | — |
| `s05-01` | 28 | 30 | có |
| `s05-02` | 40 | 40 | — |
| `s05-03` | 49 | 50 | — |
| `s05-04` | 30 | 30 | có |
| `s05-05` | 28 | 40 | — |
| `s05-06` | 39 | 40 | — |
| `s05-07` | 50 | 50 | — |
| `s05-08` | 60 | 60 | — |
| `s06-01` | 30 | 30 | có |
| `s06-02` | 60 | 60 | — |
| `s06-03` | 60 | 60 | — |
| `s06-04` | 58 | 60 | có |
| `s06-05` | 39 | 40 | — |
| `s06-06` | 58 | 60 | — |
| `s06-07` | 59 | 60 | — |
| `s07-01` | 46 | 60 | — |
| `s07-02` | 25 | 30 | có |
| `s07-03` | 49 | 60 | — |
| `s07-04` | 29 | 30 | có |
| `s07-05` | 40 | 40 | — |
| `s07-06` | 58 | 60 | — |
| `s07-07` | 29 | 40 | — |
| `s07-08` | 28 | 30 | có |
| `s07-09` | 56 | 60 | — |
| `s07-10` | 39 | 40 | — |
| `s07-11` | 30 | 30 | có |
| `s07-12` | 60 | 60 | — |
| `s07-13` | 30 | 30 | có |

## 11. Ngoại lệ lint dự kiến

| Mã | Trang | Lý do |
|---|---|---|
| `STRUCT` | cả deck | recitation là mạch ngoài thứ 7 sau "Tổng kết" (P7, `CLAUDE.md` của học phần); mạch 1 không có trang tiêu đề (khung NT11); `data-slide-id` theo `lec11-sKK-mm` |
| `SYLL40` | `s02-02`, `s02-09`, `s03-05`, `s03-12`, `s04-04`, `s04-12`, `s04-13`, `s05-03`, `s05-07` (44–50; `s02-02`, `s03-05`, `s03-12` có hình) | trang "Tính đúng: …", "Ý tưởng chứng minh: …" trần 50 (NT-DSFA-16 (c)) |
| `SYLL40` | `s02-12`, `s03-14`, `s04-15`, `s05-08`, `s06-06`, `s07-01`, `s07-03`, `s07-06`, `s07-09`, `s07-12` (40–59) | trang đề "Bài tập …" trần 60 |
| `SYLL40` | `s01-03`, `s01-04`, `s06-02`, `s06-03`, `s06-04`, `s06-07` | mục tiêu, nội dung, bảng tổng kết, so sánh, tài liệu: trần 60 |
| `FRAG` | `s01-09`, `s06-01`, `s06-04`, `s06-05`; `s07-02`, `s07-04`, `s07-07` | fragment ngoài trang chạy tay ở mạch mở đầu và "Tổng kết" (NT-DSFA-16 (c)); ba trang lời giải recitation là vết chạy tay, mang `data-handrun="true"` (phân loại vòng 1); `s05-02` là trang listing có `data-handrun="true"` |
| `NOTES150` | `s02-09`, `s03-12`, `s03-13`, `s04-01`, `s04-04`, `s04-12`, `s04-13`, `s06-01`, `s06-04`, `s06-06`, `s07-13` | ghi chú diễn giả của chứng minh, tình huống và lời giải dài tới khoảng 250 âm tiết (`CLAUDE.md`, "Speaker notes") |
| `NOTECOPY` | `s02-03`, `s03-02`, `s04-06` (có thể) | dòng định nghĩa rút từ khối `definition` của ghi chú; mỗi dòng ≤ 15 âm tiết, đã viết lại; nếu công cụ vẫn báo, đổi trật tự từ |
| `NOTECOPY` | `s01-04` (chắc chắn), `s01-03` (có thể) | bốn mục "Nội dung" trùng nguyên văn tên `##` 2–5 của ghi chú (mục 0 điểm 1: tên mạch trùng tên mục; `deck_lint` báo cùng loại ở `lec13-s01-04`); mục tiêu 1 trùng câu mục tiêu của ghi chú; ngoại lệ có chủ đích, không sửa |
| `TITLE16` | `s04-13` (10 âm tiết, có công thức nội dòng) | cần kiểm khi dựng; nếu công cụ đếm `$\beta(q)$` thành nhiều token, vẫn ≤ 16 |

## 12. Chỗ lệch dàn ý (`outline.md`)

- Dàn ý §4.1, §4.3 (sáu mạch, 69 + 11, đánh số bài tập cũ 11.10–11.15) cũ hơn ghi chú đã commit (022f7c2) và tệp bài tập (701f9c4): storyboard theo ghi chú và tệp bài tập.
- Số trang 72 + 14 thay cho 69 + 11: thêm trang bài tập cuối mạch 3, 4; tách listing mã hóa, giải mã LZW và listing nén, giải nén ảnh (mỗi cột ≤ 14 dòng); trang bản đồ `s01-11` thay hình H2; recitation tách lời giải 11.8, 11.10, 11.11 thành hai trang.
- Tên mạch 2–5 lấy nguyên văn tên `##` của ghi chú, không theo tên rút gọn của dàn ý; mạch 1 tên "Mở đầu" như Bài 13.
- Câu hỏi mạch 2 đổi từ giải mã $(2,9,\mathrm e)$ (nay là Bài tập 11.7 của recitation) sang số phép so của lượt 3 tại $p=3$ (vòng 1: hình `s02-03` đã vẽ $(3,4,\mathrm b)$); câu hỏi mạch 5 đổi sang số lần thử của CLOWN.GS; câu hỏi mạch 1 ở ví dụ `s01-09`, sau hai bài toán (vòng 1).
- "Tổng kết" đặt "Vấn đề trung tâm" trước hai bảng (bài học Bài 13); bài tập tổng hợp là 11.9 (LZSS) của tệp bài tập, cùng trang với bảng "Bài tập về nhà" (`s06-06`, NT-DSFA-10); Bài tập 11.6 của ghi chú ở ghi chú diễn giả `s06-04`. Hai việc chung một trang để phần giảng giữ 72 trang; trang "Tài liệu tham khảo" (`s06-07`) là trang cuối của mạch.
- Mạch 5 còn 9 trang: chạy tay hệ số DC bằng hai tích nằm trên trang listing `s05-02` (bảng vết hiện bằng `fragment` dưới hai cột mã giả), vì mỗi thủ tục chỉ 2–4 dòng; bảng chi phí hai hàng của listing cũ bỏ, công thức $2\cdot64\cdot8$ ở `s05-03`.
- Không có trang chạy tay riêng sau listing giải nén ảnh `s04-10`: GIẢI-NÉN-ẢNH là thuật toán phụ, mỗi bước đảo một bước của NÉN-ẢNH đã chạy ở `s04-09`; một dòng chạy ĐỌC-HỆ-SỐ trên đuôi khối mẫu (vòng 1) đứng trên trang listing, hàng 0 của $\tilde F$, $\tilde P$ ở ghi chú diễn giả (vòng rút gọn cho thuật toán phụ, NT-DSFA-14).
- Vết `s03-04` chạy MÃ-HÓA-LZ78 trên mặt trang và, ở bước 5, ĐỌC-CỤM(2) trên cây (vòng 1); vết GIẢI-MÃ-LZ78 đủ bốn cặp ở ghi chú diễn giả: giải mã là thuật toán phụ, cây của hình là chung cho hai phía (Định lý 11.13).
- Recitation: nguồn CMU 15-499 của từng bài ở ghi chú diễn giả, không trên mặt trang (giữ trần 60 của trang đề).
- `s04-01` chỉ còn tính chất thứ nhất trên mặt trang; tính chất thứ hai (điểm kề nhau gần bằng nhau) là dòng "Trực quan." và hình của ví dụ `s04-03`, đứng trước chứng minh `s04-04` (vòng 1).
- Mạch 4 (vòng 1): trang tính đúng tách hai bảo đảm: mã hệ số đọc lại đúng (`s04-12`, Mệnh đề 11.28(b)) và cận sai số (`s04-13`, Mệnh đề 11.28(a), Định lý 11.29), cùng số trang.
- Vòng 2: `s02-07` chạy GIẢI-MÃ-LZ77 trên ba bộ ba đầu (thay một bộ ba $(3,4,\mathrm b)$), cùng số trang; `s03-13` thành trang có hình (dải mười cụm phát của LZW trên chuỗi mẫu); `s06-04` là cây ba lớp hiện dần; `s01-05` thay cột "Bộ nhớ" bằng cột "Dư thừa" (bộ nhớ ở dòng "Đầu vào" của `s01-07`, `s01-08`).

## 13. Đề xuất sửa ghi chú (cho tác giả, không sửa ghi chú)

- Ví dụ 11.7 chỉ nêu kết quả mã hóa `abababa`; deck dựng bảng bốn lần phát mã (`s03-09`) bằng `ma_hoa_lzw`. Đề xuất thêm bảng đó vào ví dụ để trang chiếu có nguồn trong ghi chú (nhẹ).
- Chứng minh Mệnh đề 11.35 không có nhãn bước in nghiêng; trang `s05-07` dùng chữ đứng cho ba bước (đạt ngưỡng, lớn nhất, dừng). Đề xuất thêm ba nhãn đó vào chứng minh để giữ GC29 như các trang tính đúng khác (nhẹ).
- Không phát hiện số sai khi tính lại (mục 9).
- Vòng 1, các số người rà đề xuất mà ghi chú chưa có (P1, chưa đưa lên mặt trang): so LZ78 và LZW cùng cỡ từ điển trên `aabaacabcabcb` (108, 126, 120 bit); 896 bit của LZ77 với $W=4\,096$; phép quay DCT hai điểm làm ví dụ trực chuẩn; $F_{10}\approx20{,}5$ cho ví dụ hai tích; $\sum Q_{uv}^2=21\,184$ ở trang $\beta(2)$; nhãn "theo hàng", "theo cột" cho hai tích. Đề xuất thêm những số tác giả muốn dùng vào ghi chú, rồi đưa lên trang ở vòng sau (nhẹ).
- Ghi chú không đặt tên cho hai mã con của GHI-HỆ-SỐ; người rà đề xuất GHI-LOẠT, GHI-SỐ, ĐỌC-MÃ. Vòng 2: gói mã đã có `ghi_loat` (GHI-LOẠT trong docstring của `nen_khoi.py`), nên `s04-08` gọi GHI-LOẠT; ghi chú chưa có tên này. Đề xuất thêm GHI-LOẠT vào Thuật toán 11.27 để ghi chú, gói mã và deck cùng tên (GC29); GHI-SỐ, ĐỌC-MÃ không dùng (nhẹ).
- Vòng 2, số người rà đề xuất mà ghi chú chưa có (P1, chưa lên mặt trang): cặp thanh 258 ký tự so với 23 bit cho LZ77 ở `s01-07`; "Huffman tốn ít nhất 1 bit mỗi ký tự" ở `s01-02`; $\sum Q_{uv}^2=21\,184$ trong công thức $\beta(2)$ ở `s04-13`; nhãn góc "6/6", "$u+v\ge8$: 23/28" ở lớp 2 của `s04-09`; $F_{10}\approx20{,}5$ ở `s05-02`; phép quay DCT hai điểm ở `s04-04`. Câu "q lớn nhất đạt ngưỡng cho ít byte nhất" ở `s05-04` cần một câu tương ứng trong §5.2 của ghi chú trước khi lên mặt trang (nhẹ).

- Vòng 3: `s01-07` dùng cặp thanh DEFLATE (tham chiếu 23 bit, Huffman ≥ 258 bit cho 258 ký tự). 32 768 và 3–258 có ở ghi chú §1.2; 23 = 15 + 8 tính bằng công thức số bit của `s01-02`; "mỗi từ mã ít nhất 1 bit" là tính chất của mã tiền tố (Bài 10). Đề xuất thêm một câu so sánh này vào §1.2 của ghi chú để số trên hình có nguồn trực tiếp (nhẹ).
- Vòng 3: câu "từ điển thắng Huffman khi mỗi đơn vị mã mô tả hơn (bit mỗi mã)/(bit Huffman mỗi ký tự) ký tự" suy thẳng từ Mệnh đề 11.20 (thay 8 bằng số bit Huffman mỗi ký tự) nhưng ghi chú chưa phát biểu; người rà mạch 6 đề nghị vạch "so Huffman" (≈ 9,1; 7,8; 5,9) trên hình `s06-01`. Chưa đưa lên trang (P1); đề xuất thêm vào §6 của ghi chú (trung bình).

## 14. Điểm chờ điều phối viên

- Xóa tám tệp `*-trang-chieu.svg` của deck cũ trong commit deck nếu không còn tham chiếu.
- Trung vị phần giảng đúng bằng 30 (34 trong 66 trang ≤ 30, sau vòng 3; cả deck 40 trong 79, đúng mức tối thiểu): bản dựng không còn chỗ thêm chữ; mọi chữ thêm phải bù trên cùng trang. Mọi trang đang ở 28–30 (mục 10) giữ trung vị; một trang trong số đó vượt 30 là trung vị lên quá 30.
- Listing hai cột: mọi dòng ≤ 34 ký tự, mỗi cột ≤ 14 dòng (vòng 3): `s03-03` (32 và 32, cột trái 14 dòng), `s03-08` (32, 32), `s04-08` (34, 29), `s05-02` (26, 34). Nhãn bước *thêm nút*, *tra cụm*, *ghi hệ số* đặt ở dòng tiêu đề của thủ tục con để giữ độ rộng.
- `s03-03` (hai cột 14 dòng, dòng dài nhất 32 ký tự sau vòng 3), `s04-08` (8 và 10), `s05-02` (listing hai cột cộng bảng vết), `s02-04`, `s04-10` (một cột 14 dòng): kiểm ở trình duyệt 1280×720 và 390 px; chú thích `▷` còn hai dấu cách đệm; listing hai cột giữ mọi dòng ≤ 38 ký tự (khoảng sức chứa một cột ở 24 px).
- Sau vòng 1, 21 trang ở đúng trần (mục 10), trong đó `s01-03`, `s06-02`, `s06-03`, `s06-06` (60), `s02-02`, `s04-12`, `s04-13`, `s05-07` (50), `s01-08`, `s01-10`, `s02-11`, `s04-01`, `s05-02`, `s05-06` (40), `s01-07`, `s02-05`, `s03-09`, `s04-07`, `s06-01` (30): đo lại bằng `deck_lint.py` trên bản dựng.
- `s02-08` có `x[p]` trong mã nội dòng: `deck_lint` có thể đếm khác bộ mô phỏng.
- Màu: `\tA`–`\tC` ở `s02-03`, `s02-05`, `s02-11`, `s03-01`, `s03-02`, `s03-06`, `s06-02`, `s06-03`, `s07-01`, `s07-06`; `\tD` ở `s04-06`, `s04-13`, `s06-02`, `s06-03`.
- Vòng 2: sáu ghi chú diễn giả cũ (trước vòng 2) còn nhắc mã trang; người dựng deck thay bằng tên trang hay bỏ (VP8) khi chép sang HTML.

## 15. Phản hồi cổng

Cổng NT của Claude (`/tmp/claude-1000/s/763206321260/scratchpad/lec11/cong-storyboard.md`; 0 chặn bàn giao, 2 nghiêm trọng, 6 trung bình, 13 nhẹ). Mọi mục đã xử lý trong tệp này; số đếm đo lại sau khi sửa (mục 10): 72 + 14 trang, 0 trang vượt trần, trung vị phần giảng 30 (34 trang ≤ 30), recitation 30; nhãn hình mới hay đổi đều ≤ 5 âm tiết.

| Mức | Trang | Mục cổng | Xử lý |
|---|---|---|---|
| nghiêm trọng | `s04-00` | cận "không vượt nửa bước trung bình" sai ($\beta(2)\approx9{,}10>8{,}5$) | lead mới "Biến đổi khối, làm tròn hệ số theo bước; sai số khối có cận tính từ các bước." (18 âm tiết), chỉ điều Định lý 11.29 chứng minh; ghi chú diễn giả nêu $\beta(q)+\tfrac12$ |
| nghiêm trọng | `s03-03` | listing thiếu thân TRA-CON, THÊM-NÚT, ĐỌC-CỤM (NT-DSFA-14) | đủ năm thủ tục: cột trái MÃ-HÓA-LZ78 9, TRA-CON 2, THÊM-NÚT 3 (14 dòng); cột phải GIẢI-MÃ-LZ78 9, ĐỌC-CỤM 5 (14 dòng); dòng dài nhất 38 ký tự; mục 4 sửa số dòng |
| trung bình | `s01-01` | luận đề phải đúng cho cả hai bài toán | "Văn bản nén đúng nhờ thay cụm lặp bằng tham chiếu; ảnh nén trong ngưỡng sai số nhờ làm tròn hệ số." (22 âm tiết) |
| trung bình | `s01-06`, `s03-06`, `s04-06`, `s05-07` | thiếu phần NT31 | `s01-06`: nhãn (1), (2) của $R$, chú giải, $m$ định nghĩa; `s03-06`: thay số hiển thị và "Trực quan." 9 trong 21 bit; `s04-06`: ba nhãn số hạng, chú giải, "Trực quan. Bước tăng theo $u+v$."; `s05-07`: "$N\le\lvert\mathcal Q\rvert\cdot(16m+16m)=32m\lvert\mathcal Q\rvert$", thay số hiển thị, "Trực quan." |
| trung bình | `s01-07`, `s02-01`, `s02-02`, `s02-09`, `s03-05`, `s03-12`, `s04-07` | ký hiệu dùng trước khi định nghĩa | `s01-07` "nhớ một phần văn bản đã đọc"; `s02-01` bỏ $W$, $L$; `s02-02` dòng "Ký hiệu:" cho $y$, $p$, $d$, $\ell$; `s02-09` "trước bộ ba $t$, $y=x[1..p]$"; `s03-05` "$y$ bằng phần đã mã của $x$"; `s03-12` dòng "Ký hiệu:" cho $w_t$, $\chi$, $S$, ví dụ `abababa` xuống ghi chú diễn giả; `s04-07` "Loạt $r$ số 0", "số $h\ne0$ có $\kappa$ bit" |
| trung bình | mạch 6 | thiếu bài tập tổng hợp và bảng bài tập về nhà (NT-DSFA-10) | trang mới `s06-06` "Bài tập về nhà": đề rút gọn Bài tập 11.9 (LZSS) cộng bảng `Mục \| Bài tập` 11.1–11.17, recitation ghi "(trên lớp)", lời giải ở ghi chú diễn giả; "Tài liệu tham khảo" thành `s06-07`, trang cuối; giữ 72 trang bằng cách gộp chạy tay DCT hai tích vào listing `s05-02` (mạch 5 còn 9 trang, các trang sau đánh số lại `s05-03` … `s05-08`) |
| trung bình | `s06-03` | thiếu cột "Vì sao đúng" | bảng `Thuật toán \| Bảo đảm \| Vì sao đúng \| Chi phí` theo đề xuất của cổng; cột "Ý tưởng" xuống ghi chú diễn giả (55, trần 60) |
| trung bình | `s07-01`, `s07-03`, `s07-06`, `s07-09`, `s07-12` | "Chấm:" trong ghi chú diễn giả (NT-DSFA-12) | bỏ cả năm câu; ghi chú chỉ còn gợi ý, lời giải, nhầm lẫn, nguồn |
| nhẹ | `s04-03`, `s06-01` | NT23 | mục 0 điểm 6 ghi `s04-03` là ví dụ có số của tính chất (bước 2), `s06-01` chỉ mang dòng kết quả; `s06-01` sửa trường "Mạch / bước" |
| nhẹ | `s04-10`, `s03-03` | thiếu lý do không chạy tay giải nén, giải mã LZ78 | lý do ở mục 12 và mục 0 điểm 5 |
| nhẹ | `s04-09` | fragment thiếu *dịch mức*; nhãn hình lệch | thêm hàng *dịch mức* ($A=P-128$, $A_{00}=12$), fragment bốn bước; nhãn thống nhất "vị trí 55", "9 số 0" |
| nhẹ | listing hai cột | dòng dài 41–58 ký tự | đệm trước `▷` còn hai dấu cách; `s02-04`, `s02-06`, `s04-10` thành một cột (14, 11, 14 dòng); `s05-02` nhãn `▷` trên dòng riêng, IDCT-MA-TRẬN tách hai dòng; mọi dòng của listing hai cột ≤ 38 ký tự |
| nhẹ | mục 0, 4, 7 | số liệu nội bộ lệch | mục 0 điểm 5 "8 trang"; mục 4 sửa MÃ-HÓA-LZ78 9, MÃ-HÓA-LZW 11, TRA-CỤM 3, THÊM-MỤC 4, GIẢI-MÃ-LZW 10, NÉN-ẢNH 8, ĐỌC-HỆ-SỐ 7; mục 7 khớp trường "Mục tiêu" của mọi trang (`s01-02`, `s01-11`, `s06-02`, `s06-03`, `s06-05`, `s06-06`) |
| nhẹ | mục 11 | thiếu NOTECOPY, NOTES150 | thêm NOTECOPY `s01-04` (chắc chắn), `s01-03` (có thể); NOTES150 `s03-13`, `s06-06` |
| nhẹ | `s05-07` | nhãn bước in nghiêng không có trong chứng minh | cột "Bước" chữ đứng; đề xuất thêm nhãn vào ghi chú ở mục 13 |
| nhẹ | mục 0 điểm 14 | quy tắc màu tự đặt | sửa theo NT32: một màu mỗi đại lượng trong cả deck, luôn kèm ký hiệu hay nhãn |
| nhẹ | `s01-11`, `s05-01`, `s03-07`; ghi chú `s02-02`, `s05-04` | câu điều hướng, nhãn ngoài danh sách | bỏ "Nhãn trên mũi tên: …" và nhãn "mạch k" (nhãn mũi tên "cụm ở xa"); "Theo tổng kép: …"; "Thêm mục ngay sau mã 97 là sai: cần ký tự chưa đọc."; bỏ hai câu chỉ trang |
| nhẹ | `s01-06`, `s01-08`, `s01-10`, `s02-08` | thuật ngữ lần đầu | mặt trang dùng "bit mỗi điểm", không "bpp" (mục 3, mục 0 điểm 11); `s01-10` "biến đổi cosine, lượng tử" (CELL6); mục 3 ghi tiếng Anh "chained hash table" ở ghi chú diễn giả `s02-08` |
| nhẹ | `s07-10` | $\texttt{next\_code}=254+t$ chỉ đúng khi $t\ge2$ | thêm "khi $t\ge2$" |
| nhẹ | `s06-01`, `s06-05` | câu mở tự kiểm tra | "**Câu hỏi:** trả lời và nêu kết quả đã dùng."; mục 8 ghi `s06-01` nhắc lại câu hỏi trung tâm |
| nhẹ | `s05-00` | lead hứa "ít byte hơn" | "Hai tích ma trận giảm phép nhân tám lần; thử $q$ giảm dần, chọn $q$ lớn nhất đạt ngưỡng cho mỗi ảnh." (22 âm tiết) |

Bù mật độ cho các phần thêm: `s02-08` ("Dùng $>$: hòa giữ $d$ nhỏ nhất."), `s04-12` (dòng "Trực quan." và chú giải ngắn lại; "DCT giữ sai số" ở ghi chú diễn giả và `s04-13`), `s06-05` (câu 1 rút "từng điểm"), `s05-07` (chú giải "(2) mỗi lần thử").

## 16. Phản hồi vòng 1

Tám báo cáo rà độc lập vòng 1 (`planning/lec-11/nhan-xet-claude-storyboard-{toan-bai,mach1..7}-2026-12-23-vong1.md`; toàn bài 7–8, mạch 1–5 6–7,5, mạch 6 5–7, mạch 7 6,5–7,5) và phân loại của điều phối viên (`/tmp/claude-1000/s/763206321260/scratchpad/lec11/phan-loai-sb-v1.md`). Đo lại sau khi sửa (mục 10): 72 + 14 trang, 86 mã trang không trùng, 0 trang vượt trần, trung vị phần giảng 30 (34 trong 66 trang ≤ 30), cả deck 30; mọi nhãn hình mới ≤ 5 âm tiết; listing hai cột giữ mọi dòng ≤ 38 ký tự (`s07-01`, `s07-03`, `s07-09` thêm `<pre>` một cột ≤ 35 ký tự). Bộ đếm sửa trần: trang "Tính đúng:", "Ý tưởng chứng minh:" có hình vẫn trần 50 (NT-DSFA-16 (c)). Mã trang trong tệp này đã theo hai lần đánh số lại dưới đây, kể cả ở mục 15.

| Báo cáo | Trang | Góp ý (tóm tắt) | Xử lý |
|---|---|---|---|
| mạch 6 | `s06-01` | thanh Huffman 20 bit mâu thuẫn câu trả lời; thiếu hòa vốn, tham số; một ảnh không cho thấy lợi của $q$ riêng | hình ba lớp: thanh bit kèm $5\times14$, $6\times12$, $10\times9$, $W$, $L$, $M$; ba cặp "ký tự mỗi mã"–"hòa vốn" ($2{,}6$/$1{,}75$, $2{,}17$/$1{,}5$, $1{,}3$/$1{,}125$); thanh Huffman "chưa kể bảng mã"; hai cột byte $21\,405$ và $20\,367$; câu trả lời nêu điều kiện có lợi |
| mạch 6 | `s06-02`, `s06-03` | bảng không kể lại được ý tưởng; thiếu $\beta(q)$, hòa vốn, chi phí giải mã, giả thiết băm | `s06-02` thành bảng thuật toán `Thuật toán \| Ý tưởng \| Bảo đảm \| Vì sao đúng`; `s06-03` thành bảng `Số bit hoặc cận \| Thay số \| Chi phí`, có $\beta(q)$, hòa vốn, "mỗi lần $32m$", dòng giả thiết; "giả thiết không được bỏ" xuống ghi chú diễn giả |
| mạch 6 | `s06-04` | kho của Bài tập 11.6 chỉ ở ghi chú; LZ78, LZW gộp; thiếu Huffman; "+1" của $W+L+1$ | cây quyết định (khôi phục đúng → cụm lặp dài → trong $W$) với lá Huffman; bảng ba kho trên mặt trang; ô bộ nhớ "$W$ lịch sử, $L+1$ nhìn trước" |
| mạch 6 | `s06-05`, `s06-06`, `s06-07` | câu mở chung; độ rộng trường LZSS; tài liệu thiếu | mỗi câu nhãn "Câu hỏi:", lời giải câu 1 nêu điều kiện; đề LZSS ghi cờ trước trường (độ rộng ở ghi chú diễn giả, trần 60); Blelloch, Cormen lên mặt trang |
| mạch 1, toàn bài | `s01-07` … `s01-09` | ví dụ RMS đứng trước bài toán; câu hỏi không có lựa chọn theo ngưỡng; lý do của đặc tả ảnh | đánh số lại: `s01-07` bài toán chuỗi, `s01-08` bài toán ảnh (thêm "Mắt bỏ qua lệch một hai mức", tên tiếng Anh của $q$), `s01-09` ví dụ tính tay cùng câu hỏi của mạch ($\varepsilon=10$: chọn $q$ rồi tính tốc độ bit) và "Trực quan." |
| mạch 1 | `s01-02`, `s01-05`, `s01-06`, `s01-10`, `s01-11` | nhắc lại không dùng ngay; ô bộ nhớ mơ hồ; nhãn hình; cột "Vai trò"; bản đồ chỉ có tên | nhắc lại ma trận trực chuẩn, bảng băm chuyển tới `s04-04`, `s03-03`; ví dụ $\ell\in\{0,\ldots,4\}$: 3 bit; "không tăng theo $n$", "mức xám"; nhãn "φ đơn ánh", "gộp: ngắn hơn"; cột "Vai trò"; bản đồ ghi cơ chế ở nút, giới hạn ở mũi tên, hai cải tiến ảnh cùng gốc, cầu "khớp đúng ngắn" |
| mạch 3 | `s03-00`, `s03-01`, `s03-02` | lead nhân quả sai; cái giá của $W$ lớn không trên trang; ý tưởng LZ78 không kể được | lead mới; tiêu đề và dòng "thêm 4 bit, cận $nW$ gấp 16"; hình hai cung $d=5$, $d=3$ ngoài $W=2$; quy tắc "đi tiếp khi cụm còn trong từ điển", cây từ điển ở trang ý tưởng |
| mạch 3 | `s03-03` … `s03-06` | giải mã LZ78 không chạy; bất biến không nhìn được; $M$, 9 bit không có nghĩa trên trang | bước 5 của `s03-04` chạy ĐỌC-CỤM(2); định lý không còn $p_t$, ô giải mã nêu lý do, hình hai cây; công thức có chú giải, dòng chi phí $O(n)$ kỳ vọng, thay số $M=8$ và $M=4\,096$ |
| mạch 3 | `s03-07` … `s03-13` | phi ví dụ mã 97 chỉ bằng lời; nhánh chọn bằng phép so không hiện; vì sao $c=\operatorname{first}(w_{t-1})$; $n/\tau$ | hình hai hàng "chậm một mục"; dòng so với LZ78; dải ô `abababa` có ngoặc cụm; dòng lý do *thêm mục*; cột "$k$ so với $\texttt{next\_code}$"; ô *mục chưa có* có lý do, $256+(t-2)$, hình $\chi S\chi S\chi$; "$n/\tau$: ký tự mỗi mã", "Trực quan." so hòa vốn |
| mạch 2 | `s02-01` … `s02-05` | nối mạch 1; Bổ đề 11.4 không có hình; định nghĩa thiếu $\ell=0\Rightarrow d=0$; câu hỏi lộ lời giải | "Nhắc lại:" 4 bit Huffman, $W$, $L$; hình chép từng ký tự so với chép khối; đủ điều kiện Định nghĩa 11.5 ở hai công thức hiển thị; dòng vai trò $g$; câu hỏi đổi sang số phép so lượt 3, cột "Phép so", hình tô "lịch sử", "nhìn trước" |
| mạch 2 | `s02-08` … `s02-11` | DEFLATE chỉ có tên; ô duy trì mơ hồ; tốt nhất, xấu nhất; bộ nhớ | dòng DEFLATE nói làm gì, vì sao vẫn đúng; ô duy trì nêu hai điều kiện; định lý "tham lam hay không"; bảng tốt nhất–xấu nhất–chuỗi mẫu, dòng lý do của $nW$; chú giải $L+1$ giá trị, thay số hòa vốn, dòng bộ nhớ |
| mạch 4 | `s04-00` … `s04-04` | lead không nối mạch 3; $F_{uv}$ không có nghĩa; ví dụ đứng sau chứng minh | lead mới; dòng LZ77 $96\,000$ byte, "Kết luận:"; tổng có nhãn số hạng, chú giải, tên ba thủ tục, hình bốn mẫu hai chiều; đổi chỗ: `s04-03` ví dụ năng lượng (hình khối gần phẳng, "Trực quan."), `s04-04` chứng minh ("Nhắc lại:" trực chuẩn, "Kết luận:") |
| mạch 4 | `s04-05` … `s04-10` | tiêu đề không nêu ý tưởng; quy tắc mã hệ số không tự làm được; câu hỏi trả lời ngay trên trang; GHI-HỆ-SỐ trả $r$ không hiện | tiêu đề "nhiều số 0, ít bit", hai dòng bit, sai số; "Trực quan." bước tăng theo $u+v$; lời giải câu hỏi mạch ở bước *lượng tử* của `s04-09` (khung trục số); quy tắc tiền tố, biên độ, loạt trên mặt trang; "trả $r=9$", mã loạt cuối; dòng chạy ĐỌC-HỆ-SỐ, định nghĩa CỘNG-128-LÀM-TRÒN-CẮT |
| mạch 4 | `s04-11` … `s04-14` | hậu quả cắt cụt; bảng tính đúng trộn hai bảo đảm; chi phí dạng liệt kê | dòng "lệch gần trọn bước"; `s04-12` "Tính đúng: mã hệ số đọc lại đúng" có bất biến của GHI-HỆ-SỐ; `s04-13` "Ý tưởng chứng minh: sai số khối không vượt $\beta(q)$" gộp định lý và bảng bước; chi phí thành bảng theo hàm |
| mạch 5 | `s05-00` … `s05-08` | lead nêu cách làm trước vấn đề; chỗ dùng lại không hiện; chấm "q = 5" lộ lời giải; giả thiết không biết bảo đảm thế nào; câu (c) thiếu dữ kiện | lead "Danh mục $1\,000$ ảnh…"; "Nhắc lại:" hàng của $T$, nhãn "dùng 8 lần", dòng *dùng lại*; tiêu đề "Chọn $q$ riêng: thử từ lớn tới nhỏ", bỏ chấm $q=5$, vùng "còn dư"; giả thiết "chẳng hạn $\beta(q)+\tfrac12\le\varepsilon$"; fragment theo cột, hàng byte; mệnh đề tách chi phí, thay số tám lượt, "Trực quan."; dữ kiện $\beta(1)$, $\beta(2)$ |
| mạch 7 | `s07-01` … `s07-13` | lời giải thiếu hình hay bảng có nhãn; đề không nhắc listing | `<pre>` nhắc CHÉP-TUẦN-TỰ, TÌM-KHỚP-DÀI-NHẤT, ba nhánh GIẢI-MÃ-LZW; hình bậc thang 3 lớp (`s07-02`), hai dải cửa sổ và hàng phép so (`s07-04`), vết LZ78 theo hàng in đậm hàng phát cặp (`s07-07`), cây có ký tự trên cạnh và thứ tự đọc lên (`s07-08`), hàng cụm phát và cột in đậm (`s07-10`), hình cụm cần có (`s07-11`), thanh log có công thức và tỷ số (`s07-13`); $\chi=\mathrm a$ như đề |
| toàn bài | mục 0, 1, 2, 5, 7–14 | đồng bộ | câu hỏi của mạch 1, 2, 4 (mục 0, 1, 8); fragment (mục 0, 2, 11); kế hoạch hình dựng lại từ trường "Hình" (mục 5, 29 tệp); số mới (mục 9); mật độ (mục 10); ngoại lệ (mục 11); lệch dàn ý (mục 12); đề xuất ghi chú (mục 13) |

## 17. Đề xuất vòng 1 chưa làm

Cho tác giả; mỗi mục kèm lý do không làm ở vòng này.

- **Cấu trúc, số trang** (phân loại: không thêm trang, không đổi mạch): trang riêng cho giới hạn ảnh trước `s04-01`; bỏ `s05-03` để gộp tính đúng hai tích vào listing; gộp `s06-02` với `s06-03`; trang riêng cho vết giải mã LZ78; trang riêng cho cây quyết định `s06-04`; dời bài recitation về từng mạch. Phần giảng đã đủ 72 + 14.
- **Số chưa có trong ghi chú** (P1): bảng LZ78–LZW cùng $M$ trên chuỗi mẫu (108, 126, 120 bit); 896 bit của LZ77 với $W=4\,096$; phép quay DCT hai điểm; $F_{10}\approx20{,}5$; $\sum Q_{uv}^2=21\,184$ trên trang $\beta(2)$; nhãn "theo hàng", "theo cột". Đã ghi ở mục 13 để tác giả quyết.
- **Tên thủ tục mới** GHI-LOẠT, GHI-SỐ, ĐỌC-MÃ (GC29: ghi chú và gói mã chưa có); ghi ở mục 13.
- **Câu (d) mới** cho `s03-14` (Bài tập 11.3) và `s05-08` (Bài tập 11.5): đề trên trang phải trùng ghi chú.
- **Mã trang trong lời giải `s07-12`** (VP8): không đưa mã trang lên mặt trang.
- **Mật độ** (trần hoặc trung vị 30 sẽ vượt): dòng "Trực quan." ở `s01-06` (trang ở trần 30); hàng thứ hai giả định của vết đọc ở `s04-10`; đủ năm lượt ở `s02-05` (lượt 4–5 là Bài tập 11.8 trên lớp); dòng lý do chi phí ở `s07-05`; viết lại chữ `s07-11` (trần 30) và câu (c) của `s07-12` (trần 60); bảng so LZ78–LZW ở `s03-13`; "$\tau+1\le M$" của `s03-06`, "mọi khối như nhau" của `s04-14`, "phần lẻ $\tfrac12$" của `s04-11` chuyển xuống ghi chú diễn giả để giữ trung vị.
- **Listing một cột** `s02-04` (54 ký tự), `s02-06` (48), `s03-10` (51), `s04-10` (46), `s05-05` (55): giữ quyết định của cổng (một cột, sức chứa khoảng 78 ký tự); nếu tác giả muốn ≤ 38 ký tự cả với listing một cột, bỏ chú thích `▷` cuối dòng hay xuống dòng ở bản dựng.

## 18. Phản hồi vòng 2

Tám báo cáo rà độc lập vòng 2 (`planning/lec-11/nhan-xet-claude-storyboard-{toan-bai,mach1..7}-2026-12-23-vong2.md`; toàn bài 8–9, mạch 1–3 7–8, mạch 4–5 7,5–8,5, mạch 6 6,5–7,5, mạch 7 7–8) và phân loại của điều phối viên (`/tmp/claude-1000/s/763206321260/scratchpad/lec11/phan-loai-sb-v2.md`). Thứ tự làm: mạch 6; mạch 1 (hiểu trực quan, trực quan hóa); liên kết ví dụ–toán ở mạch 2, 3, 7; mọi chỗ "không rút ra được từ trang chiếu". Vẫn 72 + 14 trang; 0 trang vượt trần; trung vị phần giảng 30 (34 trong 66 ≤ 30), cả deck 30 (41 trong 79). Mỗi trang sửa ghi lý do ở cuối trường "Quyết định" ("vòng 2: …").

| Báo cáo | Trang | Góp ý (tóm tắt) | Xử lý |
|---|---|---|---|
| mạch 6 | `s06-01` | hình không tự nói vì sao từ điển thắng hay thua; thiếu tham số, đơn vị, ngưỡng | dòng văn bản "từ điển khi cụm dài hơn hòa vốn"; nhãn $W$, $L$, $M$, $b$ trên thanh; phép chia $14/8$, $12/8$, $9/8$ tại vạch hòa vốn; nhãn "cụm quá ngắn"; cột byte xếp chồng theo ảnh kèm $q$; ngoặc "ít hơn 1 038"; RMS trong từng đoạn; "đều ≤ ε = 10"; nhãn đơn vị |
| mạch 6 | `s06-02`, `s06-03` | ô "ý tưởng" vẫn là tên; bảo đảm không nói vì sao; màu và tham số thiếu | ô ý tưởng thành cơ chế (nguồn đã ghi, từ điển trùng, nạp 256 rồi phát mã, dồn năng lượng rồi làm tròn); $T$ giữ $\sum A^2$; nửa bước; hàng cải tiến thụt vào; `s06-03` có $W$, $L$, màu `\tA`–`\tC`, "mỗi lần nén và giải nén", $m=64\,000$ |
| mạch 6 | `s06-04` | cây hiện một lần; ba kho không gắn vào nhánh | cây ba lớp hiện dần, mỗi lớp một kho cùng hàng bảng; kho (ii) "tệp thực thi hai phần", lá "LZW, xóa khi đổi phần"; "ước 96 000" |
| mạch 6 | `s06-05`, `s06-06` | lời giải câu 1 nêu kết luận trước lý do; nhãn "(trên lớp)" | lý do trước kết luận; câu 2 thành công thức hiển thị; dấu "\*" thay "(trên lớp)" |
| mạch 1 | `s01-07` | hình không cho thấy khi nào tham chiếu rẻ hơn | mặt trang mới (Đầu vào, Đầu ra, "Kết luận: cụm càng dài, tham chiếu càng lợi."); thanh nhỏ: `aac` Huffman 4 bit so với tham chiếu 6 bit ("3 + 3"), nhãn "Huffman: tăng theo ℓ", "tham chiếu: 6, mọi ℓ" |
| mạch 1 | `s01-02`, `s01-05`, `s01-06`, `s01-08` | nhắc lại dư; cột không nói dư thừa nào; nhãn hình | "0..4: 3 bit"; cột "Dư thừa" ("cụm lặp"; "lệch nhỏ khó thấy, ít lặp"); nhãn "không ngắn mọi x", "không đơn ánh"; "q lớn: làm tròn thô, ít byte, RMS tăng." |
| mạch 1 | `s01-09`, `s01-10`, `s01-11` | câu hỏi chưa gắn bài tập; $R$ thiếu bước; dòng "Trực quan." chung | "Câu hỏi (Bài tập 11.1)"; công thức $R=8\cdot18\,367/m=146\,936/64\,000\approx2{,}30$; bốn bước hiện dần, cột 3 và số 64 in đậm; "Lệch 8 mức góp 64 trong 136; hàng này trong ngưỡng."; thang 0–100 ngược chiều $q$ (ghi chú diễn giả); nhãn bản đồ mới |
| mạch 2 | `s02-01`, `s02-02`, `s02-03` | 6 bit không có phép tính; bổ đề chưa nói khẳng định quy nạp | ô hệ quả $\lceil\log_26\rceil+\lceil\log_25\rceil=6$ bit; thứ tự Ký hiệu → Giả thiết → Bổ đề, cột ghi khẳng định quy nạp; nhãn hình "lùi 3, chép 4"; dòng cửa sổ |
| mạch 2 | `s02-05`, `s02-07` | lớp cuối dừng giữa vòng lặp; giải mã chỉ một bộ ba | cột "Cận"; lớp 4 *tiến con trỏ* tới $p=8$; `s02-07` chạy GIẢI-MÃ-LZ77 trên ba bộ ba đầu (bảy lớp, hiện dần) |
| mạch 2 | `s02-08` … `s02-11` | cận chưa thay số; DEFLATE nói quá | "có thể sót khớp dài nhất"; "tăng ℓ khi khớp"; cột "Mẫu, 8 ký tự" ($3$, $9\le17$, $8$) và công thức $W(L+1)$, $nW$; chú giải "(1) khoảng lùi $d-1$; 0 khi $\ell=0$"; thay số $3\cdot14=42<64$, $8/3\approx2{,}7$ |
| mạch 3 | `s03-01`, `s03-02`, `s03-03` | dòng "gấp 16" lộ lời giải 11.2(c); ý tưởng LZ78 chưa kể được | dòng mới không nêu 16; màu; "W = 6: đủ ở đây"; hai dòng quy tắc, nhãn cây; "`EOS`: hết dòng" |
| mạch 3 | `s03-04` … `s03-07` | giải mã không có trên hình; bất biến không có bảng bước | lớp 5 dải giải mã và nhãn "i = …"; bảng khởi tạo, duy trì, kết thúc; hình ở cặp 3; $M$ được gọi tên, $M=8\ge6+1$, $72<104$, $\tfrac{12+9}{8}$; "Nạp sẵn mã 0–255 cho mọi byte: không phát ký tự thô." |
| mạch 3 | `s03-09` … `s03-13` | chưa có dãy mười mã; $n/\tau$ không có hình | nhãn; "ký tự ngay sau w"; ô đủ nội dung, "chậm một mục"; "của bộ giải mã", hàng nối; `s03-13` thành trang có hình (dải mười cụm phát, thước bit) |
| mạch 4 | `s04-01` … `s04-05` | 96 000 như số đo; $F_{uv}$ thiếu trực quan; ý tưởng nén thiếu hình | "ước 96 000 byte, gốc 64 000"; tiêu đề "(DCT)", $T^\top FT=A$, dòng "Trực quan.", hình tích ngoài; công thức $\sum P$; nhắc vết; hình dải và khối, dòng "Sai số" |
| mạch 4 | `s04-07` … `s04-10` | mã loạt thiếu độ rộng; câu hỏi cắt cụt chưa có hình; $r$ không hiện | tô năng lượng, nhãn; GHI-LOẠT trong listing và dòng "GHI-LOẠT: `00` rồi 4 bit $r-1$."; hàng bit và cắt cụt; lớp 2 hai trục số ($-21$, $F_{76}=-6$, $Q=29$); lớp 3 vết $r$ |
| mạch 4 | `s04-12` … `s04-14` | bất biến khó đọc; "cả ảnh" chưa nói; chi phí liệt kê | "qua khối \| giữ r; cuối ảnh: ghi"; "cả ảnh đạt"; công thức $128m$, "Kết luận: mọi khối như nhau." |
| mạch 5 | `s05-00` … `s05-05` | hai tích không thay số; $\beta(q)+\tfrac12$ không có nhãn | keys; nhãn hình; Đầu ra gồm IDCT, $B_{00}=196/\sqrt8$; công thức $16m$, dòng "Trực quan." mới; "(trên bảng); cần $q$ lớn nhất đạt ngưỡng", mũi tên "q tăng"; $\underbrace{\beta(q)+\tfrac12}$ có chú giải, Đầu ra $(q,C)$ |
| mạch 5 | `s05-07`, `s05-08` | vế so sánh không nhãn; bảng 8 q thiếu | $32m\le N$; $8\cdot(16m+16m)$ so với $8\cdot(128m+128m)$; "Không cần RMS tăng theo $q$; duyệt tăng dần mới cần."; bảng đủ 8 $q$, "Đo bằng DCT.C, cắt cụt; cận β cần làm tròn." |
| mạch 7 | `s07-00` … `s07-05` | lời giải chưa gọi thủ tục; vết cửa sổ một lớp | lead "Năm chỗ dễ sai: …"; `<pre>` gọi GIẢI-MÃ-LZ77, TÌM-KHỚP-DÀI-NHẤT ($d^*$, $\ell^*$, trả); bậc thang bốn lớp, lớp 3 là khung chép khối; `lz77-vet-run-0..2`, nhìn trước tại $p=12$ là ô 13–15; cột "Cận" có công thức, $6\cdot(3+1)$; dòng "Cả chuỗi: 5 bộ ba, 0+2+7+11+9=29 phép so, 5·14=70 bit." |
| mạch 7 | `s07-06` … `s07-13` | LZ78, LZW không nối listing; (c) thiếu ký hiệu | `<pre>` LZ78 và LZW (thêm mục, $\chi$, $S$); đường "tra con"; hàng "mục thêm"; nhãn "cần: …"; (c) "$F=T_{200}AT_{320}^\top$ ($T_k$: DCT cỡ $k$)"; nhãn số đếm và thanh bộ nhớ ở `s07-13` |
| toàn bài | mục 0–14 | đồng bộ | mục 0 (chạy tay, fragment, câu hỏi, hình), mục 1 (Đầu ra mạch 1–3, nối 1 → 2, câu hỏi mạch 5), mục 2 (fragment), mục 4 (công thức, kết quả chính), mục 5 (30 tệp hình), mục 8, 9 (số mới), mục 10 (đo lại), mục 11 (FRAG), mục 12–14; nhãn bước của `s04-02` |

## 19. Đề xuất vòng 2 chưa làm

Cho tác giả; mỗi mục kèm lý do không làm ở vòng này.

- **Số chưa có trong ghi chú** (P1; ghi ở mục 13): thanh 258 ký tự so với 23 bit ở `s01-07`; dòng Huffman ít nhất 1 bit mỗi ký tự ở `s01-02`; $\sum Q_{uv}^2=21\,184$ trong công thức $\beta(2)$ ở `s04-13`; nhãn góc "6/6", "$u+v\ge8$: 23/28" ở `s04-09`; $F_{10}\approx20{,}5$ ở `s05-02`; hình quay hai điểm ở `s04-04`; câu "ít byte nhất" ở `s05-04`.
- **Mật độ** (trần hoặc trung vị 30 sẽ vượt): giữ cả cột "Bộ nhớ" lẫn cột "Dư thừa" ở `s01-05` (trang lên 40; bộ nhớ đã ở `s01-07`, `s01-08`); chú giải (4) ở `s04-06`; "Chương 2, 11" ở `s06-07` (trang ở trần 60); dòng "Mỗi $d$ …" ở `s07-05` và hàng bộ nhớ ở `s04-14` (đã xuống ghi chú diễn giả); "tốt nhất 1 lần thử" ở `s05-07` (trần 50).
- **Nội dung đã quyết hay trái tệp nguồn:** lượt 4–5 ở `s02-05` (là Bài tập 11.8 của recitation, NT23 một ví dụ mỗi mạch); câu (d) mới cho `s03-14` (đề trên trang phải trùng ghi chú); viết lại mục tiêu của lời giải `s07-12` (giữ nguyên văn `exercises.md`, BT-DSFA-11).
- **VP-DSFA-10:** tên tiếng Anh ở lần đầu trên mặt trang `s04-03`, `s04-06`, `s04-07` (người rà đề nghị thêm "energy compaction", "quantization step", "run-length"): mỗi trang đã ở sát trần; tên tiếng Anh đặt trong ghi chú diễn giả, đề xuất tác giả chọn trang nào mang.
- **Hình chưa vẽ:** lớp chấm riêng cho từng $q$ ở `s05-06` (thay bảng bằng hình hiện dần): trang đang là bảng lời giải ở trần 40, hình thêm buộc trần 30; giữ bảng. Thanh byte LZ77–gốc–$q=1$ (H4 của báo cáo toàn bài): không có trang trống, cần thêm trang.
- **Mã trang trong ghi chú diễn giả cũ:** sáu chỗ có từ trước vòng 2; người dựng deck sửa khi chép sang HTML (mục 14).

## 20. Phản hồi vòng 3

**Trạng thái: chốt sau 3 vòng.** Tám báo cáo rà độc lập vòng 3 (`planning/lec-11/nhan-xet-claude-storyboard-{toan-bai,mach1..7}-2026-12-23-vong3.md`; toàn bài 8,5–9, mạch 1 7,5–8,5, mạch 2–5 8–9, mạch 6 7–8, mạch 7 8–8,5; chưa phần nào đạt điều kiện dừng). Lượt sửa cuối chỉ sửa mục nhỏ (chỗ "không rút ra được", nhãn, câu khẳng định của hình, giả thiết, số), theo thứ tự mạch 6, mạch 1, mạch 7, rồi các mạch khác; đề xuất cấu trúc ghi ở mục 21. Áp dụng NT-DSFA-17 (người dùng 2026-12-23): sáu trang tiêu đề mạch bỏ `p.strand-lead`, ý cốt lõi chuyển vào ghi chú diễn giả, dòng từ khóa nêu kiến thức của mạch bằng thuật ngữ của ghi chú. Listing hai cột: mọi dòng ≤ 34 ký tự, mỗi cột ≤ 14 dòng. Vẫn 72 + 14 trang; 0 trang vượt trần; trung vị phần giảng 30 (34 trong 66 ≤ 30), cả deck 30 (40 trong 79). Mỗi trang sửa ghi lý do ở cuối trường "Quyết định" ("vòng 3: …").

| Báo cáo | Trang | Góp ý (tóm tắt) | Xử lý |
|---|---|---|---|
| mạch 6 | `s06-01` | "từ điển khi cụm dài hơn hòa vốn" mâu thuẫn với thanh Huffman 20 bit ngắn nhất; CHEETAH.GS dừng ở 4 không có lý do; vai của cận $\beta$ | dòng "Văn bản: từ điển khi cụm lặp dài, Huffman khi ngắn"; câu hỏi không dùng chữ "kho"; vùng "ngắn hơn thô", ngoặc "cụm quá ngắn", "chưa thắng Huffman"; nhãn "thật: LZ77 rồi Huffman"; nhãn "q = 5: 10,9 > ε"; cột nét đứt "theo cận: q = 2" ($32\,610$, "đo: ít hơn 12 243", lời giải 11.5) |
| mạch 6 | `s06-02` | "nguồn đã ghi" không kể được; "dồn vào đâu"; LZ78, LZW không lùi vào | ô "chép tuần tự ($\ell>d$)"; "dồn vài hệ số, làm tròn"; LZ78, LZW lùi vào dưới LZ77; $w$, $\beta$, số 0 ở ghi chú diễn giả |
| mạch 6 | `s06-03` | "+9" không có lý do; LZ77 dùng tham số đồ chơi; $\beta(2)$ đứng riêng; thiếu tốt nhất | LZ77 $W=4\,096$, $L=15$: 24 bit, hòa vốn 3 (Tình huống 11.2); $\lceil\log_2257\rceil$; $\beta(2)+\tfrac12\approx9{,}60\le10$; $32m$–$32m\lvert\mathcal Q\rvert$ |
| mạch 6 | `s06-04` | nút "cụm > hòa vốn?" sai mốc; kho (ii) đi qua nhánh ngoài cửa sổ; 24 bit không có nguồn | nút "cụm lặp dài?", lá Huffman "như chuỗi mẫu"; nút "hai phần khác?" đưa kho (ii) tới "LZW, xóa từ điển"; cung gốc "ngắn mọi ảnh: phải mất" (Mệnh đề 11.22); lá gạch chéo "32 000 × 24 bit", "2 điểm < 3"; lá ảnh "hai tích"; ô (i) "nhật ký, dòng liền lặp" |
| mạch 6 | `s06-05`, `s06-06` | lời giải câu 1 chưa nối với cây; "70" dễ nhầm với thanh LZ77 70 | lời giải tách kết luận và lý do; (c) "so với 70 của 11.8"; ghi chú diễn giả nối mục $(0,3,4)$ với chép tuần tự |
| mạch 1 | `s01-07` | "cụm dài" không có số; số 3 của "lùi" không có nguồn; "3 + 3" dễ đọc thành "lùi 3, chép 3" | cặp thanh `aac` với nhãn "lùi tới 6: 3 bit", "chép tới 4: 3 bit"; cặp thanh DEFLATE 258 ký tự: "Huffman ≥ 258", "tham chiếu 23" (15 + 8, giới hạn của ghi chú §1.2); "cả chuỗi: 21 bit"; bỏ hai nhãn có $\ell$ chưa định nghĩa; "cụm dài, xa: tham chiếu" |
| mạch 1 | `s01-08`, `s01-09` | không thấy một $q$ chung phí bit; 64 000 không có nguồn; $q$ lớn nhất lệch với mạch 5 | cột RMS của CLOWN.GS; câu hỏi "(theo Bài tập 11.1) … trong bảng"; $R$ trong công thức hiển thị với (1), (2) và $320\cdot200$, mốc 8; tiêu đề bảng "Hàng 0 của khối $8\times8$, $q=2$" |
| mạch 1 | `s01-10`, `s01-11` | "hệ số" dùng trước khi giải nghĩa; hai nút từ điển không có cơ chế | "làm tròn sau biến đổi khối $8\times8$"; nhãn "mọi khoảng cách", "nạp sẵn mọi byte", "64 điểm", "dò mọi q" |
| mạch 7 | `s07-10`, `s07-09` | mục thêm của phía nào; vì sao chậm một cột; `<pre>` thiếu bộ mã hóa | hàng "mục thêm, giải mã"; dòng "Giải mã chậm một cột: cần ký tự đầu cụm kế."; `<pre>` thêm "MÃ-HÓA-LZW thêm mục ngay khi phát"; (a) hỏi cụm phát |
| mạch 7 | `s07-12`, `s07-13` | thiếu $m$; ba mục tiêu không gắn mạch 4; $128m$, $16m$ không đếm được trên trang | (c) "$m=200\cdot320$"; ghi chú diễn giả nối ba mục tiêu với tên của mạch 4; (a) "khối lớn không dồn năng lượng hơn $8\times8$"; nhãn "tích 1: m × 200", "tích 2: m × 320", "m/64 khối", "× 8 192", "× 1 024", "khối mẫu: F₀₀ 79,8 %", "bộ nhớ (điểm)" |
| mạch 7 | `s07-02`, `s07-04`, `s07-05`, `s07-06`, `s07-11` | ý nghĩa của $\ell+1$; quy tắc `EOS`; điều kiện cần | tiêu đề cột "Cận: $\min(W,p)$ lùi × $(\ell+1)$ phép so"; $5\cdot(3+3+8)$; `<pre>` LZ78 thêm "hết chuỗi, i ≠ 0: phát (i, EOS)"; nhãn "nguồn chồng", "cần, chưa đủ", "256 = aa đã thêm"; bước *ghi ký tự kế* sang dòng (a) |
| mạch 2 | `s02-03`, `s02-05` | "hợp lệ" chưa định nghĩa; lớp nền chồng nhau; cột cận không có nghĩa | "Bộ ba … hợp lệ khi:" trên hai công thức; phi ví dụ $(3,4,\mathrm a)$ tại $p=2$ trên hình; hình dải cộng thang cửa sổ, lớp 2 đếm "2 phép so", nhãn "(2, 1, a) cũng hợp lệ"; tiêu đề cột "Cận $\min(W,p)(\ell+1)$" |
| mạch 2 | `s02-01`, `s02-07`, `s02-09` … `s02-11` | "$9\le17$" lệch với $nW$; lý do cận dưới $\tau$; mốc so sánh | "chỉ nén dư thừa nhận ra"; "kiểm 1 ≤ d ≤ p"; "tăng $\ell$ chỉ khi khớp"; $9\le0+2+15\le nW=48$; công thức $n\le1+(\tau-1)(L+1)$; "Mỗi $d$: $\le\ell_t$ khớp, 1 hỏng."; "(1) ghi $d-1$; $\ell=0$: bỏ qua"; $42<8\cdot8=64$; "So với bit thô: …" |
| mạch 3 | `s03-01`, `s03-02`, `s03-06`, `s03-13` | vì sao từ điển thắng cửa sổ; nghĩa của 2,625; vì sao LZW thua LZ78 trên mẫu | khoảng cách gọi $\tA{d}$; "cận $nW$ phép so"; khung "lặp cách nhiều chương"; nhãn "bit theo số mục"; "Trực quan. Cặp có lợi khi mô tả hơn $2{,}625$ ký tự."; nhãn "LZ78: 6 × 12 = 72", "LZW: 10 × 9 = 90", "mã rẻ hơn", "nhưng nhiều mã", "từ điển còn non", "LZ78, M = 4 096", "cùng mã 12 bit" |
| mạch 3 | `s03-03`, `s03-04`, `s03-07`, `s03-08`, `s03-11`, `s03-12` | giả thiết từ điển chưa đầy; lớp cộng dồn mờ; $\chi$, $S$; định lý không nối mệnh đề | "**Giả thiết:** từ điển chưa đầy" ở hai listing; nhãn chỉ số đọc ("mới ở x₃", "x₂, x₄: xuống", "x₃ = b ✗"); $\texttt{next\_code}$ lên trang ý tưởng, "first: chữ đầu" thành nhãn; ô "ab ?" tự tham chiếu; hàng *dạng chuỗi* có $\chi=\operatorname{first}(w_{t-1})$; "Hai nhánh đều cho $e=w_t$"; $S$ rỗng (`aaaa`) ở ghi chú diễn giả |
| mạch 4 | `s04-04`, `s04-05`, `s04-07`, `s04-09`, `s04-12`, `s04-13`, `s04-14` | vì sao theo dải; quy tắc đọc dấu và loại mã; mắt xích tuyến tính; cặp $4{,}21\le9{,}60$ | hai đẳng thức tới vế cuối; nhãn "chỉ nhớ 8 hàng"; nhãn "bit đầu 1: dương", "bit đầu 0: âm", "00: loạt", "01 hay 1: số"; hàng *đọc lại* "`00` loạt, `01`/`1` số"; bố cục hình `s04-09`; hàng *đẳng thức* $A-\tilde A=T^{\top}(F-\tilde F)T$; dòng số $4{,}18\le\beta(2)$, $4{,}21\le9{,}60$; $128m=\tfrac m{64}\cdot8\,192$ |
| mạch 5 | `s05-01`, `s05-03` … `s05-07` | duyệt tăng dần là gì; $N$; bất biến không có tên; ✓/✗ ở từng ô | nhãn "tính 8 lần", "DCT từng hàng", "DCT từng cột"; $\tfrac{64\,000}{64}$, "Kết luận: mọi khối như nhau; nhớ thêm $B$."; nhãn byte ở chấm $q=4$; chú giải "(1) cận mỗi khối, làm tròn · (2) điểm ảnh"; ✓/✗ và byte trong ô dừng, "$q\le4$: không thử"; hàng *bất biến*, "Trực quan. Giảm dần: không cần RMS đơn điệu; tăng dần, dừng ở $q$ đầu tiên vượt: cần.", chuỗi $8\cdot(16m+16m)=1\cdot(128m+128m)$ |
| toàn bài | `s05-02`, `s04-01`, `s04-10`, `s05-08` | $G$, $H$ chưa định nghĩa; giả thiết của 96 000; dòng gọi lại; DCT.C | IDCT-MA-TRẬN($\tilde F$), $B'$; "LZ77, 2 điểm mỗi bộ ba: ước $96\,000$ byte"; "**Nhắc lại:** GIẢI-LƯỢNG-TỬ …; IDCT-KHỐI …"; "Đo khi chia cắt cụt" |
| toàn bài | mục 0–14 | đồng bộ | dòng trạng thái đầu tệp; mục 1 (đầu vào mạch 4), 2 (trang tiêu đề mạch), 4 (công thức), 5 (20 hàng hình), 8 (câu hỏi mạch 1), 10 (đo lại), 13 (hai đề xuất ghi chú), 14 (trung vị, listing ≤ 34) |

## 21. Đề xuất cho tác giả

Storyboard đã chốt; các mục dưới đây không làm ở vòng 3, mỗi mục kèm lý do.

- **Cấu trúc** (lượt cuối chỉ sửa mục nhỏ): gộp `s03-08` với `s03-09` thành trang listing cùng chạy tay (mạch 3) để nhường một trang; bỏ dòng "Mô hình:" ở `s04-14` (người rà toàn bài đề nghị; giữ vì NT-DSFA-3 bắt buộc dòng này ở trang chi phí).
- **Số chưa có trong ghi chú** (P1; mục 13): vạch "so Huffman" (≈ 9,1; 7,8; 5,9) ở `s06-01`; $\beta(2)=\tfrac12\sqrt{21\,184/64}$ ở `s04-13`; $F_{10}\approx20{,}5$ ở `s05-02`; câu "RMS² của ảnh là trung bình RMS² các khối" ở `s04-13` (đang ở ghi chú diễn giả `s05-05`); bộ nhớ của CHỌN-HỆ-SỐ.
- **Trung vị 30** (34 trong 66 trang phần giảng, 40 trong 79 cả deck, đúng mức tối thiểu): không thêm chữ vào trang đang ở 28–30. Vì vậy chưa làm: hàng "Bộ nhớ | một dải $8m_{\mathrm w}$ điểm" và "số bit tùy khối" ở `s04-14` (đang ở ghi chú diễn giả); dòng nhắc Huffman ở `s01-02`; cột "Bộ nhớ" và "ít lặp đúng" ở `s01-05`; bốn dòng "chỗ dễ sai → hậu quả" ở `s04-11`; "…nên cần $q$ lớn nhất" ở `s05-04`; nhãn dưới chuẩn $\sum$ ở `s01-09` (không được viết tiếng Việt trong `\text{}`).
- **Trần trang** (đang ở trần): "Chương 2, 11" của Cormen ở `s06-07`; câu (c) có điều kiện "Nếu lượng tử làm tròn" ở `s05-08` (đề phải giữ nguyên văn `exercises.md`, BT-DSFA-11); "tốt nhất 1 lần thử" trên mặt trang `s05-07` (đã ở chi phí `s06-03` và ghi chú diễn giả); hàng "Lý do" viết lại ở `s03-05` (trần 50).
- **Câu (d) mới** cho `s03-14` (chuỗi `aaaa`, mã chưa có ở lượt 2): đề trên trang phải trùng tệp bài tập; ví dụ `aaaa` đã ở ghi chú diễn giả `s03-12`.
- **Đề `s07-12`:** ba mục tiêu giữ nguyên văn `exercises.md` (BT-DSFA-11); tên tương ứng của mạch 4 ở ghi chú diễn giả. Nếu tác giả đồng ý sửa tệp bài tập theo từ của mạch 4, đổi cả mặt trang.
- **`<pre>` hai phía ở `s07-09`:** người rà đề nghị đặt MÃ-HÓA-LZW và GIẢI-MÃ-LZW thành hai cột; dòng của đề xuất dài hơn 34 ký tự, nên chỉ thêm một dòng chú thích về bộ mã hóa.
- **Thuật ngữ tiếng Anh (VP-DSFA-10):** tên tiếng Anh ở lần đầu trên mặt trang (level shift, discrete cosine transform, energy, quantization, zigzag order, run-length coding ở `s04-02`, `s04-03`, `s04-06`, `s04-07`) đang ở ghi chú diễn giả vì các trang ở sát trần; tác giả chọn ghi ngoại lệ vào mục 3 hay đưa lên mặt trang.
- **Ghi chú diễn giả cũ** còn nhắc mã trang (mục 14): người dựng deck sửa khi chép sang HTML (VP8).

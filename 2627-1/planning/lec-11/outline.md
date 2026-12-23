# Bài 11: Nén bằng từ điển và nén mất dữ liệu — dàn ý dựng lại (2026-12-23)

> Tệp planning, không công khai. Thay toàn bộ dàn ý 2026-11-19 (bản cũ còn trong git). Đợt dựng lại theo NT-DSFA-16 (người dùng 2026-12-23: thêm Bài 11 vào danh sách bài làm lại).
>
> Căn cứ: `NGUYEN-TAC-HOC-PHAN.md` (GC-DSFA-1–16, BT-DSFA-1–11, NT-DSFA-14 kèm "Bố cục mạch" và "Mật độ trang listing", NT-DSFA-16, VP-DSFA-1–10); `NGUYEN-TAC-GHI-CHU.md` GC1–GC30; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25; `NGUYEN-TAC-BAI-TAP.md`; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; `AGENTS.md` mục "Tham số trang chiếu của học phần"; `sources/source.md` (Buổi 9, dòng 209–216; bảng Bài 11, dòng 440, 460, 478); `sources/reference-slides/README.md` dòng 31. Mẫu cấu trúc: `planning/lec-13/outline.md`. Quyết định cũ còn hiệu lực: Q1–Q10 của `prompt-xay-dung-bai-11.md` (người dùng 2026-11-19; Q2 bị NT-DSFA-16 (a) thay) và các điểm D1–D13, quyết định I.6 của dàn ý cũ, trừ chỗ mục 0 và mục 12 của tệp này ghi đổi.
>
> Người lập: tác tử lập kế hoạch (giai đoạn I.1 + I.2 gộp). Viết tắt nguồn: **NG** = Nelson và Gailly, *The Data Compression Book*, ấn bản 2, `sources/textbooks/the-data-compression-book-2e.pdf`; "tr. X" là **trang PDF** (như dàn ý cũ). **CMU-LZ**, **CMU-L** = Blelloch, CMU 15-499, `compression3-lz.pdf`, `compression4-lossy.pdf`; "tc. N" là trang chiếu logic "Page N". **PDF32000** = ISO 32000-1:2008 (bản Adobe công bố), `https://opensource.adobe.com/dc-acrobat-sdk-docs/pdfstandards/PDF32000_2008.pdf`, số trang in. Số hiệu Bài 10 theo dàn ý Bài 10 dựng lại (`planning/lec-10/outline.md` §7.3), ghi **(theo dàn ý Bài 10)** để lượt dò chéo kiểm lại.
>
> Mọi con số đánh dấu [tính lại ✓] đã chạy lại bằng `scratchpad/lec11/calc/check.py` (LZ77, LZ78, LZW), `jpeg.py` (DCT, lượng tử, mã hệ số, sai số), `chon_q.py` (chọn hệ số chất lượng); bảng Hình 11.14 của NG đọc từ ảnh trang 287 phóng to. Tác tử soạn và vai rà toán vẫn phải tự tính lại (GC26).
>
> "Bước k" trong tệp này là vị trí k trong trình tự NT-DSFA-14 (bài toán → ví dụ → ứng dụng → tính chất → ý tưởng → giả mã → cài đặt → đánh giá → cải tiến → bài tập); không bao giờ xuất hiện trong chữ sinh viên đọc (GC-DSFA-16).

## 0. Tóm tắt quyết định

- **Hai bài toán** (NT-DSFA-14, NT-DSFA-16 (d)):
  - **B1. Nén chuỗi có cụm lặp, khôi phục đúng.** Đầu vào: chuỗi byte $x$ dài $n$, đọc một lượt; đầu ra: dòng bit và bộ giải nén trả lại đúng $x$; giới hạn: bộ nhớ hữu hạn (cửa sổ $W$ ký tự hoặc từ điển $M$ mục), thời gian gần tuyến tính theo $n$.
  - **B2. Nén ảnh xám có ngưỡng sai số.** Đầu vào: ảnh $m_{\mathrm h}\times m_{\mathrm w}$ điểm 8 bit và ngưỡng $\varepsilon$; đầu ra: dòng bit có tốc độ bit thấp, ảnh tái tạo có $E_{\mathrm{RMS}}\le\varepsilon$; giới hạn: bộ nhớ một dải 8 hàng điểm ảnh (NG tr. 267), thời gian tỷ lệ với số điểm ảnh.
  - Lý do hai bài toán, không ba: đề cương Buổi 9 (`source.md` dòng 211–212) và tên bài tách đúng hai đặc tả khôi phục; JPEG là một đường ống, không phải bài toán riêng.
- **Thuật toán chính** (vòng đầy đủ bước 5–8):
  - B1: **nén cửa sổ trượt LZ77** (mã hóa và giải mã). Lý do: là thuật toán gốc của họ (NG Chương 8 tr. 173–207 làm trục), có tính chất bài toán chứng minh được đặt trước (chép tuần tự cho phép chồng lấn), có định lý khôi phục đúng với bất biến rõ, chi phí đếm được theo $W$, $L$; là lõi của DEFLATE (RFC 1951), định dạng của gzip, zlib, PNG, PDF.
  - B2: **nén theo khối bằng biến đổi cosine rời rạc và lượng tử hóa** theo chương trình DCT.C của NG (dịch mức, DCT theo định nghĩa tổng kép, lượng tử hóa làm tròn, ghi hệ số theo thứ tự zigzag bằng mã loạt số 0 và mã biên độ của NG tr. 269–271; giải nén ngược lại). Lý do: NG Chương 11 trình bày đúng đường ống này làm một chương trình; có hai tính chất chứng minh được (Mệnh đề 11.2 cũ: nén mọi ảnh ngắn đi buộc phải mất dữ liệu; DCT trực chuẩn nên bảo toàn sai số), định lý chặn sai số theo bước lượng tử, và chi phí đếm theo phép nhân.
- **Chuỗi cải tiến** (bước 9, vòng rút gọn: ý tưởng, giả mã, chạy tay, chi phí; giới hạn có số của bước trước mở bước sau; bảng 1.3):
  - B1 (mạch 3): LZ77 quên cụm xa hơn cửa sổ và tăng cửa sổ thì chậm (NG tr. 208–209: cửa sổ 4K → 64K tìm chậm 16 lần; vùng nhìn trước 16 → 1 024 chậm 64 lần) → **LZ78** (từ điển cụm không giới hạn cửa sổ, một phép tra con mỗi ký tự) → mỗi cặp LZ78 mang một ký tự thô 9 bit (với $M=4\,096$: 9 trong 21 bit, hòa vốn $2{,}625$ ký tự mỗi cặp) → **LZW** (từ điển nạp sẵn 256 cụm một ký tự, chỉ phát mã; hòa vốn $1{,}5$ ký tự với mã 12 bit) [tính lại ✓]. NG tr. 214 nói đúng quan hệ này: "LZW makes the same improvement on LZ78" như LZSS với LZ77.
  - B2 (mạch 5): DCT theo định nghĩa tốn $8\,192$ phép nhân mỗi khối, $8\,192\,000$ cho ảnh CHEETAH.GS $1\,000$ khối → **DCT dạng nhân ma trận** $F=TAT^{\top}$ (NG tr. 255–257: "a considerably more efficient form"): $1\,024$ phép nhân mỗi khối → một hệ số chất lượng $q$ chung cho cả kho phải theo ảnh khó nhất: với $\varepsilon=10$, CHEETAH.GS và CLOWN.GS chung $q=4$ tốn $21\,405$ byte, chọn riêng ($q=4$, $q=5$) tốn $20\,367$ byte → **chọn hệ số chất lượng theo ngưỡng sai số** (thử $q$ giảm dần, dừng ở $q$ đầu tiên đạt $\varepsilon$; mỗi lần thử một lượt nén và giải nén, nên cần DCT nhanh của cải tiến trước) [tính lại ✓].
- **Thuật toán phụ** (vòng rút gọn, trong mạch thuật toán chính): giải mã LZ77 (Thuật toán 11.7) đi cùng mã hóa; giải nén ảnh đi cùng nén ảnh. Không có thuật toán phụ ngoài các thuật toán trên.
- **Không còn là thuật toán riêng** (đổi so với ghi chú cũ): sai phân DC và mã hóa entropy Huffman của JPEG chỉ còn trong Nhận xét "Trong thực hành" của Mục 4 (Q9 của người dùng 2026-11-19: "mã hóa entropy của JPEG chỉ nối lại Bài 10 bằng một câu"); LZSS, gzip, bảng băm chuỗi của DEFLATE ở Nhận xét "Trong thực hành" của Mục 2.
- **Ví dụ xuyên suốt** (giữ ví dụ cũ, VP-DSFA-6; mục 9):
  - "chuỗi `aacaacabcabaaac`" (CMU-LZ tc. 5) cho LZ77;
  - "chuỗi `aabaacabcabcb`" (CMU-LZ tc. 13, 17) cho LZ78, LZW và so sánh ba bộ nén ở Mục 6 (LZ77 70 bit, LZ78 72 bit, LZW 90 bit, thô 104 bit) [tính lại ✓];
  - "khối Hình 11.9 của ảnh CHEETAH.GS" (NG tr. 258) cho DCT, lượng tử, mã hệ số, sai số; "bảng Hình 11.14" (NG tr. 287, đủ 8 hệ số cho CHEETAH.GS và CLOWN.GS) cho chọn hệ số chất lượng.
- **Độ dài**: ngân sách phần chữ $13\,500$ từ `wc -w` (nhắm 12 000–16 000, trần 20 000; bản viết thường vượt 15–25 %, nên dự kiến thực tế 15 500–16 500); khối mã khoảng 230 dòng, tính riêng (mục 7, mục 10). Bản cũ $30\,407$.
- **Trang chiếu**: 69 trang giảng (trần 72) + 11 trang recitation (trần 14) (mục 4.2).
- **Đổi so với ghi chú cũ cần điều phối viên chốt**: mục 12 (C1–C9).

## 1. Tên bài, câu hỏi trung tâm, đối tượng của đoạn dẫn

### 1.1 Tên bài và câu hỏi trung tâm (dòng đi vào ghi chú; `no-ai-slop` Edit)

- Tiêu đề: `# Bài 11 — Nén bằng từ điển và nén mất dữ liệu` (giữ tên trong `source.md` dòng 209, 478, `index.html` và tên tệp; toàn tiếng Việt, VP-DSFA-10).
- Câu hỏi trung tâm (một câu, một ý, chỉ dùng từ sinh viên có trước bài; VP25):

  > Văn bản phải giải nén ra đúng từng byte, còn ảnh chụp chỉ cần giải nén ra gần đúng: mỗi loại dữ liệu nên nén bằng cách nào, và đổi lại được bao nhiêu bit?

  Không dùng "từ điển", "cửa sổ", "DCT", "lượng tử" (thuật ngữ mới của bài). Số liệu (chuỗi CMU, $64\,000$ byte, $E_{\mathrm{RMS}}\le10$) đi vào đoạn mở Mục 1.
- Danh sách đối tượng của đoạn dẫn (GC16; bằng lời, không ký hiệu, không số hiệu):
  - nén cửa sổ trượt LZ77: thay một cụm vừa lặp lại bằng một tham chiếu lùi về lần xuất hiện trước;
  - hai cải tiến dùng từ điển cụm: LZ78 nhớ cụm không giới hạn bởi cửa sổ, LZW chỉ phát mã cụm;
  - nén ảnh theo khối bằng biến đổi cosine rời rạc và lượng tử hóa, với cận sai số theo bước lượng tử;
  - hai cải tiến của nén ảnh: tính biến đổi bằng nhân ma trận, và chọn hệ số chất lượng theo ngưỡng sai số.

### 1.2 Hai bài toán (bước 1–2)

**B1. Nén chuỗi có cụm lặp** (Định nghĩa 11.2 mới).
- Đầu vào: chuỗi $x=x_1\cdots x_n$ trên bảng chữ cái $\Sigma$ ($\lvert\Sigma\rvert=256$ với byte), đọc một lượt.
- Đầu ra: dòng bit $\varphi(x)$ và bộ giải nén $\psi$ với $\psi(\varphi(x))=x$ (đặc tả khôi phục đúng, Định nghĩa 11.1).
- Giới hạn tài nguyên: bộ nhớ hữu hạn, độc lập với $n$ (cửa sổ $W$ ký tự, hoặc từ điển $M$ mục); thời gian mỗi ký tự không phụ thuộc $n$.
- Ví dụ (bước 2, Ví dụ 11.1 mới): chuỗi `aacaacabcabaaac`, $n=15$, $120$ bit thô; cụm `aac` ở vị trí 1–3 lặp lại ngay ở 4–6; mã Huffman bậc 0 (Thuật toán 10.14) trả cho lần lặp cùng số bit như lần đầu. Thêm hai câu dữ liệu thật: "Jacob Ziv" lặp bốn, năm lần rải rác trong sách, họ "Jones" lặp liên tiếp trong danh bạ (NG tr. 208).

**B2. Nén ảnh có ngưỡng sai số** (Định nghĩa 11.3 mới).
- Đầu vào: ảnh xám $m=m_{\mathrm h}m_{\mathrm w}$ điểm, mỗi điểm 1 byte; ngưỡng $\varepsilon\ge0$.
- Đầu ra: dòng bit và bộ giải nén với $E_{\mathrm{RMS}}(x,\psi(\varphi(x)))\le\varepsilon$ (đặc tả khôi phục gần đúng, Định nghĩa 11.1); mục tiêu: tốc độ bit $R$ nhỏ.
- Giới hạn tài nguyên: bộ nhớ một dải 8 hàng ($8\cdot320=2\,560$ điểm với ảnh $320\times200$; NG tr. 267); thời gian tỷ lệ với $m$.
- Ví dụ (bước 2, Ví dụ 11.2 mới, cũ Ví dụ 11.1): CHEETAH.GS $320\times200$, $64\,000$ byte; chương trình NG ở $q=1,2,25$: $27\,809$ byte và $4{,}3$; $18\,367$ và $6{,}9$; $5\,094$ và $17{,}4$; tốc độ bit $3{,}48$; $2{,}30$; $0{,}64$ bit mỗi điểm (NG Hình 11.14 tr. 287) [tính lại ✓]. Kho dữ liệu: danh mục $1\,000$ ảnh $320\times200$, 64 MB (NG tr. 246).

### 1.3 Thuật toán chính, cải tiến và giới hạn nối các bước

| Bài toán | Thuật toán | Vai | Giới hạn mở bước sau (có số) |
|---|---|---|---|
| B1 | mã Huffman bậc 0 (Bài 10) | cách làm có sẵn, ví dụ Mục 1 | trả cho mỗi lần lặp của cụm số bit tỷ lệ với độ dài cụm |
| B1 | nén cửa sổ trượt LZ77 | chính, vòng đầy đủ | chỉ tham chiếu được trong $W$ ký tự gần nhất (DEFLATE: khoảng lùi $\le32\,768$, RFC 1951 §3.2.5); tăng cửa sổ 4K → 64K làm mỗi lần tìm chậm 16 lần, vùng nhìn trước 16 → 1 024 chậm 64 lần (NG tr. 209) |
| B1 | LZ78 | cải tiến 1, vòng rút gọn | mỗi cặp mang một ký tự thô: với $M=4\,096$, cặp 21 bit, trong đó 9 bit ký tự; hòa vốn $21/8=2{,}625$ ký tự mỗi cặp |
| B1 | LZW | cải tiến 2, vòng rút gọn | mã 12 bit hòa vốn ở $1{,}5$ ký tự mỗi mã (Mệnh đề 11.20); chỉ dùng lại cụm khớp đúng từng byte, trên ảnh chụp cụm khớp ngắn (kết Mục 3; NG Chương 11) |
| B2 | nén theo khối bằng DCT và lượng tử hóa | chính, vòng đầy đủ | DCT theo định nghĩa: 64 số hạng, 128 phép nhân mỗi hệ số; $8\,192$ mỗi khối; $8\,192\,000$ cho CHEETAH.GS |
| B2 | DCT dạng nhân ma trận | cải tiến 1, vòng rút gọn | $1\,024$ phép nhân mỗi khối; nhưng $q$ vẫn cố định: chung $q=4$ cho hai ảnh, $\varepsilon=10$, thừa $1\,038$ byte (5,1 %) so với chọn riêng |
| B2 | chọn hệ số chất lượng theo ngưỡng | cải tiến 2, vòng rút gọn | mỗi lần thử một lượt nén và giải nén: $2\cdot1\,024\,000$ phép nhân mỗi lần thử trên CHEETAH.GS; CHEETAH.GS cần 5 lần thử (25, 15, 10, 5, 4), CLOWN.GS 4 lần |

Mọi số của bảng [tính lại ✓].

## 2. Ứng dụng thực và tính chất của hai bài toán (bước 3–4)

### 2.1 Ứng dụng thực (bước 3; tài liệu mở ngày 2026-12-23; chỉ tả điều tài liệu nói, không số hiệu năng)

Trong ghi chú: bảng U1 ở cuối Mục 1.2 (B1), U2 ở cuối Mục 1.3 (B2); U3–U5 dùng trong các Nhận xét "Trong thực hành" (mỗi mục `##` tối đa một, GC-DSFA-13). Trích dẫn tại chỗ theo GC25; danh sách URL ở mục tham khảo của ghi chú và trang "Tài liệu tham khảo" của deck (NT-DSFA-8). "Không mở được" nghĩa là không dùng.

**U1. B1 — nén chuỗi có cụm lặp (họ LZ)**

| Hệ thống | Vai trò của thuật toán | Nguồn (đã mở) |
|---|---|---|
| DEFLATE (định dạng nén của gzip, zlib, PNG) | mỗi khối nén bằng "a combination of the LZ77 algorithm and Huffman coding"; tham chiếu lùi có độ dài 3..258, khoảng lùi 1..32 768; bộ nén tìm chuỗi lặp bằng "a chained hash table" | RFC 1951 §2, §3.2.5, §4, `https://www.rfc-editor.org/rfc/rfc1951` |
| zlib | trường CM = 8 là deflate "with a window size up to 32K"; CINFO là $\log_2$ cỡ cửa sổ LZ77 trừ 8 | RFC 1950 §2.2, `https://www.rfc-editor.org/rfc/rfc1950` |
| gzip | CM = 8 "denotes the deflate compression method"; định dạng nén không mất thông tin | RFC 1952 §1.1, §2.3.1, `https://www.rfc-editor.org/rfc/rfc1952` |
| PNG | phương pháp nén 0 là deflate/inflate "with a sliding window of at most 32768 bytes", "an LZ77 derivative" | PNG 1.2, Chương 5, `http://www.libpng.org/pub/png/spec/1.2/PNG-Compression.html`; RFC 2083 §5 (bản PNG 1.0) |
| PDF (bộ lọc chuẩn) | `FlateDecode` giải nén zlib/deflate; `LZWDecode` giải nén LZW, mã 9–12 bit, mã 256 xóa bảng, 257 kết thúc, "The encoder and the decoder shall maintain identical copies of this table"; LZW "adopted … in the Tag Image File Format (TIFF)" | PDF32000 Bảng 6 (tr. 23), §7.4.4.1–7.4.4.2 (tr. 25–26) |
| GIF 89a | "GIF uses LZW compression" (nén không mất thông tin) | Library of Congress, *Sustainability of Digital Formats*, fdd000133, `https://www.loc.gov/preservation/digital/formats/fdd/fdd000133.shtml` (cập nhật 2024-05-08) |
| UNIX `compress`; modem V.42bis | `compress` cài LZW ngay sau bài báo của Welch; V.42bis "is based on the LZW algorithm" | NG tr. 214, tr. 170, 172 (giáo trình) |

Không mở được: đặc tả GIF89a ở `w3.org` (403), nên chỉ dùng trang Library of Congress và NG tr. 170 ("The GIF format uses an LZW variant").

**U2. B2 — nén ảnh có ngưỡng sai số (JPEG cơ sở)**

| Hệ thống | Vai trò của thuật toán | Nguồn (đã mở) |
|---|---|---|
| JPEG (ISO/IEC 10918-1, ITU-T T.81) | lõi là "the well-known Huffman-coded DCT based lossy image format" | `https://jpeg.org/jpeg/` (trang chính thức của ủy ban JPEG) |
| PDF, bộ lọc `DCTDecode` | ảnh chia khối $8\times8$, mỗi thành phần màu xử lý riêng, DCT hai chiều cho 64 hệ số, mỗi hệ số lượng tử với bước riêng; "It is this quantization that results in the loss of information" | PDF32000 §7.4.8 (tr. 34) |
| libjpeg-turbo (thư viện JPEG mã nguồn mở) | `jpeg_set_quality` dựng bảng lượng tử theo thang chất lượng 0..100; `jpeg_set_linear_quality` nhân bảng mẫu của Phụ lục K với một hệ số; `dct_method` chọn giữa `JDCT_ISLOW`, `JDCT_IFAST`, `JDCT_FLOAT`; `optimize_coding` "compute optimal Huffman coding tables for the image" | `doc/libjpeg.txt`, `https://raw.githubusercontent.com/libjpeg-turbo/libjpeg-turbo/main/doc/libjpeg.txt` |
| chương trình DCT.C của NG | "not an implementation of JPEG"; giữ DCT, lượng tử, zigzag; không sai phân DC, không Huffman | NG tr. 265 |

Không mở được: ITU-T T.81 (trang ITU chỉ bán; bản `w3.org` trả 403). Không trích lời văn T.81; mọi nhận định về JPEG lấy từ NG, `jpeg.org`, PDF32000 §7.4.8, libjpeg-turbo. ITU-T T.871 (JFIF) có bản tự do nhưng chưa đọc, nên không dùng.

**U3–U5** (dùng trong "Trong thực hành"): U3 = DEFLATE, bảng băm chuỗi, LZSS (Nhận xét 11.10, Mục 2); U4 = từ điển đầy và độ rộng mã (`compress`, GIF, PDF `LZWDecode`; Nhận xét 11.21, Mục 3); U5 = DCT.C cắt cụt thương, JPEG sai phân DC, mã Huffman hoặc mã số học (Nhận xét 11.31, Mục 4). Mục 5 không có Nhận xét "Trong thực hành" (Nhận xét 11.36 bỏ ở biên tập v1); `jpeg_set_quality` chỉ còn trong danh mục ứng dụng Mục 1.3.

### 2.2 Tính chất của bài toán (bước 4; đặt ở đầu mục thuật toán chính, có chứng minh)

| Mã | Tính chất | Đặt ở | Chứng minh |
|---|---|---|---|
| T1 (B1) | Không bộ nén khôi phục đúng nào rút ngắn mọi chuỗi $n$ bit (Mệnh đề 10.2, nhắc lại); chỉ rút ngắn được đầu vào có dư thừa mà bộ nén nhận ra | 2.1, văn xuôi một đoạn | dẫn Bài 10 |
| T2 (B1) | Một tham chiếu "lùi $d$, chép $\ell$" có cỡ cố định $\lceil\log_2W\rceil+\lceil\log_2(L+1)\rceil$ bit bất kể $\ell$; với $W=6$, $L=4$ một bộ ba 14 bit, có lợi khi trung bình mô tả hơn $14/8=1{,}75$ ký tự | 2.1, văn xuôi kèm số | đếm (Bài 08, Mục 1.3) [tính lại ✓] |
| T3 (B1) | **Bổ đề 11.4 (Chép tuần tự)** (cũ 11.7): chép $\ell$ ký tự từ vị trí lùi $d$ theo thứ tự trái sang phải cho đúng đoạn $x[p+1..p+\ell]$ khi $x_{p+j}=x_{p+j-d}$ với mọi $j$, kể cả khi $\ell>d$ (nguồn chồng lên đích) | 2.1 | đầy đủ, quy nạp theo $j$ |
| T4 (B2) | **Mệnh đề 11.22** (cũ 11.2): mọi bộ nén rút ngắn mọi ảnh $m$ điểm 8 bit đều tái tạo sai ít nhất một ảnh | 4.1 | đầy đủ, Dirichlet ($2^{8m}$ ảnh, $2^{8m}-1$ chuỗi ngắn hơn), dẫn Mệnh đề 10.2 |
| T5 (B2) | **Mệnh đề 11.24** (cũ 11.28, gộp Bổ đề 11.27): ma trận DCT $T$ trực chuẩn; vì vậy tổng bình phương được giữ, $\sum A_{\xi\eta}^2=\sum F_{uv}^2$, và sai số RMS trên hệ số bằng sai số RMS trên khối | 4.1 | đầy đủ: tổng cosine bằng biến tích thành tổng (cũ Bổ đề 11.27 thành bước 1 của chứng minh), rồi vết |
| T6 (B2) | Trên ảnh chụp, năng lượng của khối dồn vào vài hệ số tần số thấp: khối Hình 11.9 có $F_{00}^2/\sum F^2=34\,596/43\,372\approx79{,}8\,\%$; sáu hệ số $u+v\le2$ giữ $84{,}9\,\%$ | 4.1, Ví dụ 11.8 | số đo trên ví dụ, không định lý (NG tr. 254; CMU-L tc. 9, 12) [tính lại ✓] |

T4 đặt ở B2 (không ở Mục 1 như bản cũ) vì đó là tính chất buộc chọn đặc tả gần đúng cho ảnh, tức tính chất dùng để chọn cách giải B2 (NT-DSFA-14 bước 4).

## 3. Thuật toán (bước 5–8 cho thuật toán chính; vòng rút gọn cho cải tiến)

Tên hàm con viết hoa có gạch nối, dùng chung giữa giả mã, bảng vết, chứng minh và mã Python (GC29; tên Python không dấu, chữ thường, cùng thứ tự từ). Khối `algorithm` theo GC-DSFA-9: "Đầu vào/Đầu ra/Giả thiết/Các bước/Dừng/Chi phí"; "Trường hợp biên." chỉ khi có (GC28). Vết chạy tay đứng ngay sau khối thuật toán (GC-DSFA-16, NT-DSFA-14 bước 6).

### 3.1 Nén cửa sổ trượt LZ77 — chính, B1 (Mục 2; NG Chương 8 tr. 173–184; CMU-LZ tc. 3–9)

- **Ý tưởng.** Tương tự mã Huffman ở chỗ phát một dòng đơn vị mã hai phía đọc chung, nhưng khác ở chỗ mỗi đơn vị là một lệnh "lùi $d$, chép $\ell$, viết thêm $c$" trỏ vào chính phần văn bản vừa mã hóa; từ điển là $W$ ký tự gần nhất (NG tr. 174).
- **Giả mã.** Thuật toán 11.6 MÃ-HÓA-LZ77 gọi TÌM-KHỚP-DÀI-NHẤT$(x,p,W,L)$ (trả $(d,\ell)$, phá hòa bằng $d$ nhỏ nhất); Thuật toán 11.7 GIẢI-MÃ-LZ77 gọi CHÉP-TUẦN-TỰ$(y,d,\ell)$. Quy ước giữ của bản cũ: bộ ba $(d,\ell,c)$, $d$ là khoảng lùi tính từ con trỏ (CMU-LZ tc. 4); $L$ là độ dài khớp tối đa không kể ký tự kế, nên NG 4 096 / 16 byte ứng với $L=15$; bộ ba cuối buộc $p+\ell+1\le n$, không `EOS` (D2, D5, I.6 số 19).
- **Chạy tay** (Ví dụ 11.3, cũ 11.2; fragment trên deck): `aacaacabcabaaac`, $W=6$, $L=4$; ba bộ ba đầu $(0,0,\mathrm a)$, $(1,1,\mathrm c)$, $(3,4,\mathrm b)$, $p=0\to1\to3\to8$; bước 3 thử $d=1,2,3$ cho $\ell=0,1,4$ [tính lại ✓]. Không chạy hết hai bộ ba còn lại $(3,3,\mathrm a)$, $(1,2,\mathrm c)$ vì là Bài tập 11.11 (recitation). Giải mã (Ví dụ 11.4, cũ 11.3): $(3,4,\mathrm b)$ sau `aac` cho `aacaacab`, chép ô 4 từ ô 1 rồi ô 7 từ ô 4 (chồng lấn).
- **Cài đặt.** `tim_khop_dai_nhat`, `ma_hoa_lz77`, `chep_tuan_tu`, `giai_ma_lz77` (mục 10).
- **Đánh giá.** Bất biến mã hóa: trước mỗi lượt, các bộ ba đã phát mô tả đúng $x[1..p]$ (khởi tạo, duy trì, kết thúc; đặt trong chứng minh Định lý 11.8). **Định lý 11.8** (cũ 11.8, LZ77 khôi phục đúng; phạm vi: mọi dãy bộ ba hợp lệ, kể cả không tham lam), đầy đủ, dùng Bổ đề 11.4. **Mệnh đề 11.9** (cũ 11.9, chi phí): (a) $\tau\le n$, mã hóa $\le\tau W(L+1)$ phép so, xấu nhất $O(nWL)$; (b) giải mã đúng $n$ phép ghi; (c) bộ nhớ $W+L+1$ và $W$ ký tự; (d) $\lceil\log_2W\rceil+\lceil\log_2(L+1)\rceil+8$ bit mỗi bộ ba; đầy đủ, rút gọn lời. Tốt nhất: chuỗi một ký tự lặp, $\tau=\lceil n/(L+1)\rceil$ bộ ba; xấu nhất: không cụm nào khớp, $\tau=n$ [tác tử soạn kiểm lại phát biểu tốt nhất trên 100 chữ A của Bài tập 11.3].
- **Số liệu đánh giá trên ví dụ** [tính lại ✓]: năm bộ ba cho `aacaacabcabaaac`, $5\cdot14=70$ bit so với $120$ bit thô; 29 phép so ký tự. Cấu hình NG $W=4\,096$, $L=15$: tối đa $4\,096\cdot16=65\,536$ phép so mỗi bộ ba, bộ ba $12+4+8=24$ bit.

### 3.2 LZ78 — cải tiến 1, B1 (Mục 3.1; NG Chương 9 tr. 208–213; CMU-LZ tc. 11–14)

- **Giới hạn mở** (đoạn đầu Mục 3.1): NG tr. 208–209 — "Jacob Ziv" ở chương trước đã trượt khỏi cửa sổ; nới cửa sổ 4K → 64K làm mỗi lần tìm chậm 16 lần, vùng nhìn trước 16 → 1 024 chậm 64 lần. DEFLATE vẫn giới hạn khoảng lùi 32 768 (U1).
- **Ý tưởng.** Bỏ cửa sổ; từ điển là danh sách các cụm đã gặp, mỗi cặp $(i,c)$ thêm đúng một cụm $D[i]\,c$; hai phía dựng cùng từ điển (NG tr. 209–210).
- **Giả mã.** Thuật toán 11.12 (gộp cũ 11.13, 11.14): MÃ-HÓA-LZ78 gọi TRA-CON$(i,c)$, THÊM-NÚT$(i,c)$; GIẢI-MÃ-LZ78 gọi ĐỌC-CỤM$(i)$ (đi từ nút lên gốc), THÊM-NÚT. Cặp cuối $(i,\texttt{EOS})$ là quy ước của chương (D5).
- **Chạy tay** (Ví dụ 11.5, cũ 11.4 + 11.5): `aabaacabcabcb`, bốn cặp đầu $(0,\mathrm a)$, $(1,\mathrm b)$, $(1,\mathrm a)$, $(0,\mathrm c)$; từ điển $1{:}\,\mathrm a$, $2{:}\,\mathrm{ab}$, $3{:}\,\mathrm{aa}$, $4{:}\,\mathrm c$; cây từ điển; giải mã bốn cặp. Hai cặp còn lại $(2,\mathrm c)$, $(5,\mathrm b)$ thuộc Bài tập 11.13 (recitation) và chỉ hiện ở Ví dụ 11.12 của Mục 6 (quyết định I.6 số 11, giữ) [tính lại ✓].
- **Đánh giá (rút gọn).** **Định lý 11.13** (cũ 11.15, đồng bộ từ điển và khôi phục đúng), chứng minh quy nạp theo số cặp, ngắn (≤ 150 từ); tính đóng với tiền tố (cũ Bổ đề 11.12) thành một câu trong Định nghĩa 11.11. **Mệnh đề 11.14** (cũ 11.16, chi phí): $\tau\le n$; mã hóa $n$ phép tra con, kỳ vọng $O(n)$ với bảng băm khóa (mã cha, ký tự) dưới giả thiết băm đều, xấu nhất $O(n\lvert\Sigma\rvert)$ với danh sách con; giải mã $n$ phép ghi; $\lceil\log_2M\rceil+9$ bit mỗi cặp (ký tự thêm `EOS`). Chứng minh rút: bốn ý, mỗi ý một câu.
- **Giới hạn mở LZW** [tính lại ✓]: $M=4\,096$: cặp 21 bit, 9 bit là ký tự thô; hòa vốn $2{,}625$ ký tự mỗi cặp; $M=2^{16}$: 25 bit, hòa vốn $3{,}125$.

### 3.3 LZW — cải tiến 2, B1 (Mục 3.2; NG tr. 214–226; CMU-LZ tc. 15–19)

- **Ý tưởng.** Nạp sẵn 256 cụm một ký tự (mã $0..255$ là giá trị byte), nên bộ mã hóa chỉ phát mã cụm, không phát ký tự (NG tr. 214). Bộ giải mã chậm một mục: mục mới $w\,\operatorname{first}(e)$ chỉ biết sau khi đọc mã kế.
- **Giả mã.** Thuật toán 11.16 MÃ-HÓA-LZW (TRA-CỤM, THÊM-MỤC); Thuật toán 11.17 GIẢI-MÃ-LZW, nhánh "mã chưa có": $k=\texttt{next\_code}$ thì $e\leftarrow w\,\operatorname{first}(w)$. Quy ước giữ: mã byte thật 97–99 (D3); mã cụm đầu 256; dòng mã đóng khung bằng số mã (D5).
- **Chạy tay** (Ví dụ 11.6, cũ 11.6 + 11.7): mã hóa `aabaacabcabcb` → 97, 97, 98, 256, 99, 257, 260, 98, 99, 98 (10 mã), mục 256–264 = aa, ab, ba, aac, ca, abc, cab, bc, cb; giải mã lại cả 10 mã (bảng một hàng mỗi mã). Ví dụ 11.7 (cũ 11.8(b), "Giả sử"): `abababa` → 97, 98, 256, 258; mã 258 chưa có khi đọc, $e=\mathrm{ab}\,\mathrm a=\mathrm{aba}$; một câu nhắc IWOMBAT của NG tr. 217 (cũ 11.8(a)) [tính lại ✓].
- **Đánh giá (rút gọn).** **Mệnh đề 11.18** (cũ 11.22, gộp Bổ đề 11.21 vào chứng minh): nếu $k$ chưa có trong từ điển của bộ giải mã thì $k=\texttt{next\_code}$ và $D[k]=w\,\operatorname{first}(w)$; dạng chuỗi $\chi S\chi S\chi$; đầy đủ (trả lời CMU-LZ tc. 16, Bài tập 11.14 recitation đòi dẫn số hiệu, BT10). **Định lý 11.19** (cũ 11.23, LZW khôi phục đúng), chứng minh quy nạp như Định lý 11.13 kèm Mệnh đề 11.18, ≤ 150 từ. **Mệnh đề 11.20** (cũ 11.24, chi phí): $n$ phép tra cụm, kỳ vọng $O(n)$; giải mã $O(n)$; $b=\lceil\log_2M\rceil$ bit mỗi mã; hòa vốn $9/8=1{,}125$ ký tự với mã 9 bit, $1{,}5$ với 12 bit.
- **Số trên ví dụ** [tính lại ✓]: 10 mã × 9 bit = 90 bit so với 104 bit thô (LZW kém LZ78 72 bit, LZ77 70 bit trên chuỗi ngắn này; kết luận ở Ví dụ 11.12, không ở đây).

### 3.4 Nén theo khối bằng DCT và lượng tử hóa — chính, B2 (Mục 4; NG Chương 11 tr. 249–275; CMU-L tc. 7–17)

- **Ý tưởng.** Tương tự LZ77 ở chỗ bộ nén và bộ giải nén chạy ngược chiều nhau trên cùng một quy ước, nhưng khác ở chỗ bỏ đi phần thông tin mắt ít thấy: viết khối $8\times8$ thành tổng 64 mẫu cosine (T5, T6), chia mỗi hệ số cho một bước lượng tử tăng theo tần số rồi làm tròn (bước duy nhất mất dữ liệu, NG tr. 260), ghi các số nguyên nhỏ và các loạt số 0 bằng mã ngắn (NG tr. 261–264).
- **Giả mã.** Thuật toán 11.27: NÉN-ẢNH gọi, cho mỗi khối của dải 8 hàng: DỊCH-MỨC, DCT-KHỐI (định nghĩa tổng kép), LƯỢNG-TỬ, GHI-HỆ-SỐ (duyệt 64 ô theo thứ tự zigzag; số 0 tăng bộ đếm loạt; loạt đạt 16 hoặc gặp số khác 0 thì ghi mã loạt `00` + 4 bit; số khác 0 ghi mã số bit 3 hoặc 4 bit rồi biên độ — đúng `OutputCode` NG tr. 269–271); ghi $q$ ở đầu tệp để bộ giải nén dựng lại $Q$ (NG tr. 266; người soạn kiểm cách ghi trong mã DCT.C). GIẢI-NÉN-ẢNH gọi ĐỌC-HỆ-SỐ, GIẢI-LƯỢNG-TỬ, IDCT-KHỐI, CỘNG-128-LÀM-TRÒN-CẮT. Lượng tử hóa **làm tròn** theo công thức NG tr. 259 (quyết định D4 giữ); bộ đếm loạt mang qua ranh giới khối như DCT.C. Giả mã ≤ 20 dòng mỗi thủ tục (NT-DSFA-14 "Mật độ trang listing").
- **Chạy tay** (Ví dụ 11.9, gộp cũ 11.11, 11.12, 11.13; fragment trên deck theo bốn hàm con) trên khối Hình 11.9, $q=2$, $Q_{uv}=3+2(u+v)$ [tính lại ✓]:
  - $F$ làm tròn: hàng 0 là $186,-18,15,-9,23,-9,-14,-19$ ($F_{07}=-18{,}94$; NG in 19, giữ ghi chú cũ);
  - $\hat F$: 30 số khác 0, 34 số 0; $\hat F_{00}=62$, $\hat F_{01}=-4$, $\hat F_{11}=-5$;
  - dãy zigzag: $62,-4,4,-1,-5,2,-1,3,-3,-1,0,0,0,-1,2,\ldots$; số khác 0 cuối ở vị trí 54 (đếm từ 0), 9 số 0 cuối;
  - GHI-HỆ-SỐ: 41 mã (30 mã số khác 0, 11 mã loạt) = $139+66=205$ bit so với $512$ bit thô, $3{,}20$ bit mỗi điểm; số 62 tốn $4+6=10$ bit; một số $\pm1$ tốn $3+1=4$ bit; loạt 9 số 0 cuối khối tính khi khối sau mở bằng hệ số khác 0 (ghi giả thiết);
  - giải nén: hàng 0 của $\tilde P$ là $142,143,155,141,133,154,179,179$; $E_{\mathrm{RMS}}$ trên khối trước làm tròn $4{,}18$ (bằng sai số trên hệ số so với $F$ chính xác, đúng T5), sau làm tròn và cắt $4{,}21$. Bản cũ ghi $4{,}12$ là sai số so với $F$ đã làm tròn (C4, mục 12).
- **Cài đặt.** `dich_muc`, `dct_khoi`, `luong_tu`, `ghi_he_so`, `doc_he_so`, `idct_khoi` (mục 10).
- **Đánh giá.** Bất biến của đường ống: sau GHI-HỆ-SỐ và ĐỌC-HỆ-SỐ, bộ giải nén có đúng $\hat F$ của bộ nén (các bước sau lượng tử khôi phục đúng). **Mệnh đề 11.28** (gộp cũ 11.30 và 11.33): (a) $\lvert F_{uv}-\tilde F_{uv}\rvert\le Q_{uv}/2$, và hai hệ số trong cùng khoảng làm tròn cho cùng $\hat F_{uv}$, nên lượng tử hóa không khả nghịch; (b) mã zigzag–loạt–biên độ là đơn ánh trên dãy 64 số nguyên, nên ĐỌC-HỆ-SỐ trả đúng $\hat F$; đầy đủ. **Định lý 11.29** (cũ 11.31): $E_{\mathrm{RMS}}(A,\tilde A)\le\beta(q)=\tfrac12\sqrt{\tfrac1{64}\sum Q_{uv}^2}$; $\beta(2)\approx9{,}10$; sau làm tròn điểm ảnh $\le\beta(q)+\tfrac12\approx9{,}60$; cắt về $[0,255]$ không tăng sai số; đầy đủ (Parseval qua T5) [tính lại ✓: $\beta(1)=4{,}78$, $\beta(2)=9{,}10$, $\beta(3)=13{,}41$]. **Mệnh đề 11.30** (mới, chi phí): DCT-KHỐI theo định nghĩa $64\cdot64$ số hạng, $8\,192$ phép nhân mỗi khối (hai phép nhân mỗi số hạng, NG tr. 255); LƯỢNG-TỬ 64 phép chia; GHI-HỆ-SỐ $O(64)$; ảnh $m$ điểm $m/64$ khối, $128m$ phép nhân; bộ nhớ một dải $8m_{\mathrm w}$ điểm. Không có trường hợp tốt/xấu khác nhau cho phép nhân; số bit ra phụ thuộc dữ liệu (xấu nhất mỗi hệ số khác 0 tối đa $4+10$ bit). [tính lại ✓: $8\,192=64\cdot64\cdot2$]
- **Giới hạn mở Mục 5**: CHEETAH.GS $1\,000$ khối, $8\,192\,000$ phép nhân cho DCT, như vậy cho IDCT.

### 3.5 DCT dạng nhân ma trận — cải tiến 1, B2 (Mục 5.1; NG tr. 255–257, 268)

- **Ý tưởng.** Tổng kép $F_{uv}=\sum_\xi\sum_\eta T_{u\xi}A_{\xi\eta}T_{v\eta}$ tách thành hai tích ma trận: $B=AT^{\top}$ rồi $F=TB$; mỗi phần tử của tích tốn 8 phép nhân (NG tr. 256: "2N multiplications and additions" mỗi phần tử).
- **Giả mã.** Thuật toán 11.32 DCT-MA-TRẬN$(A)$ gọi NHÂN-MA-TRẬN hai lần; IDCT-MA-TRẬN $\tilde A=T^{\top}\tilde FT$. Thay DCT-KHỐI, IDCT-KHỐI trong Thuật toán 11.27, các bước khác giữ.
- **Chạy tay** (Ví dụ 11.10): hàng 0 của $B=AT^{\top}$ cho khối Hình 11.9 và một phần tử $F_{00}=\sum_\xi T_{0\xi}B_{\xi0}=186$ (người soạn tính và ghi bảng; đã kiểm hai dạng cho cùng $F$, sai khác $<10^{-13}$) [tính lại ✓]; đếm $1\,024$ so với $8\,192$ phép nhân mỗi khối; CHEETAH.GS $1\,024\,000$ so với $8\,192\,000$.
- **Đánh giá (rút gọn).** **Mệnh đề 11.33**: hai dạng cho cùng $F$ (đổi thứ tự tổng, hai dòng); $2\cdot8^3=1\,024$ phép nhân mỗi khối, tức $16m$ cho ảnh $m$ điểm, so với $128m$. Nhận xét một câu: NG tr. 257 nêu các bước nhanh hơn nữa (số học nguyên, kỹ thuật của biến đổi Fourier) nằm ngoài bài.

### 3.6 Chọn hệ số chất lượng theo ngưỡng sai số — cải tiến 2, B2 (Mục 5.2; NG tr. 259–260, 266, 287)

- **Giới hạn mở**: một $q$ cho mọi ảnh phải đạt ngưỡng trên ảnh khó nhất. Bảng Hình 11.14, $\varepsilon=10$: CHEETAH.GS đạt tới $q=4$ ($9{,}9$; $q=5$ cho $10{,}9$), CLOWN.GS tới $q=5$ ($8{,}6$; $q=10$ cho $10{,}9$); chung $q=4$: $11\,731+9\,674=21\,405$ byte; riêng: $11\,731+8\,636=20\,367$; thừa $1\,038$ byte (5,1 %) [tính lại ✓].
- **Ý tưởng.** NG tr. 259–260: hai cách chọn ma trận lượng tử là đo sai số giữa ảnh vào và ảnh ra, hoặc nhờ mắt người; $q$ ghi trong tệp nên chọn riêng cho từng ảnh được. Thuật toán chọn bằng đo: thử $q$ theo thứ tự giảm dần trong một tập ứng viên, mỗi lần nén, giải nén, đo $E_{\mathrm{RMS}}$, dừng ở $q$ đầu tiên đạt $\varepsilon$; $q$ đó là $q$ lớn nhất đạt ngưỡng mà không cần giả thiết sai số đơn điệu theo $q$. Khi bộ lượng tử làm tròn, mọi $q$ có $\beta(q)+\tfrac12\le\varepsilon$ đạt ngưỡng không cần thử (Định lý 11.29), nên tập ứng viên chỉ cần các $q$ lớn hơn $q_\beta$ và trả $q_\beta$ khi không $q$ nào đạt.
- **Giả mã.** Thuật toán 11.34 CHỌN-HỆ-SỐ$(P,\varepsilon,\mathcal Q)$ gọi NÉN-ẢNH, GIẢI-NÉN-ẢNH, ĐO-SAI-SỐ.
- **Chạy tay** (Ví dụ 11.11), tập ứng viên $\{1,2,3,4,5,10,15,25\}$ của Hình 11.14, $\varepsilon=10$: CHEETAH.GS thử 25, 15, 10, 5 ($17{,}4$; $15{,}2$; $13{,}6$; $10{,}9$), dừng ở 4 ($9{,}9$): 5 lần thử, $11\,731$ byte; CLOWN.GS thử 25, 15, 10 ($14{,}1$; $12{,}3$; $10{,}9$), dừng ở 5 ($8{,}6$): 4 lần thử, $8\,636$ byte [tính lại ✓]. Số đo của Hình 11.14 là của chương trình DCT.C cắt cụt thương (Nhận xét 11.31), nên ví dụ không dùng lối tắt $q_\beta$; ghi rõ trong ví dụ.
- **Đánh giá (rút gọn).** **Mệnh đề 11.35**: $q$ trả về đạt $\varepsilon$ và là $q$ lớn nhất của $\mathcal Q$ đạt $\varepsilon$; chi phí $\le\lvert\mathcal Q\rvert$ lượt nén và giải nén; với DCT dạng ma trận mỗi lượt $2\cdot16m$ phép nhân cho biến đổi: CHEETAH.GS $2\,048\,000$ mỗi lần thử, 8 ứng viên tối đa $16\,384\,000$, dạng định nghĩa $131\,072\,000$ [tính lại ✓].

## 4. Bố cục ghi chú, mạch deck và `note-topic-id` (GC-DSFA-2, GC-DSFA-4, GC-DSFA-16, NT-DSFA-14 "Bố cục mạch")

### 4.1 Mục của ghi chú

Tiêu đề mục `##` đặt như tiêu đề mạch: Mục 2 và Mục 4 mang tên bài toán kèm tên thuật toán chính; Mục 3 và Mục 5 mang tên các cải tiến. Mỗi mục `##` tối đa 4 tiểu mục `###` (GC30), một khối "**Câu hỏi tự kiểm tra.**" có lời giải gập (GC27), tối đa một Nhận xét "Trong thực hành" (GC-DSFA-13). Thứ tự khối trong mục thuật toán chính: tính chất (có chứng minh) → ý tưởng → khối `algorithm` → ví dụ chạy tay → cài đặt (```` ```python fold ````) → đánh giá (bất biến, định lý, chi phí) → kết mục nêu giới hạn có số (GC15, một phía). Không "Bước 1, Bước 2" trong chữ sinh viên đọc; chứng minh dùng nhãn theo chức năng (GC29), ví dụ "(khởi tạo)", "(duy trì)".

| Phần của ghi chú | Tiêu đề dự kiến | `note-topic-id` | Mạch deck |
|---|---|---|---|
| Đoạn dẫn, liên kết deck | (không tiêu đề) | — | 1 |
| Mục tiêu học tập | `## Mục tiêu học tập` | — | 1 |
| Tiên quyết | `## Kiến thức tiên quyết` | `lec-11-topic-01` | 1 |
| Ký hiệu | `## Bảng ký hiệu` | — | 1 |
| Mục 1 | `## 1. Nén chuỗi có cụm lặp và nén ảnh có ngưỡng sai số` | — | 1 (bước 1–3 của hai bài toán, trong khung NT11) |
| 1.1 | `### 1.1 Bộ nén và hai đặc tả khôi phục` | `lec-11-topic-02` | 1 |
| 1.2 | `### 1.2 Nén chuỗi có cụm lặp` | `lec-11-topic-03` | 1 |
| 1.3 | `### 1.3 Nén ảnh có ngưỡng sai số` | `lec-11-topic-04` | 1 |
| Mục 2 | `## 2. Nén chuỗi có cụm lặp: nén cửa sổ trượt LZ77` | — | 2 |
| 2.1 | `### 2.1 Tính chất của bài toán: tham chiếu lùi và chép tuần tự` | `lec-11-topic-05` | 2 |
| 2.2 | `### 2.2 Cửa sổ trượt, bộ ba và hai thuật toán mã hóa, giải mã` | `lec-11-topic-06` | 2 |
| 2.3 | `### 2.3 Cài đặt LZ77` | `lec-11-topic-07` | 2 |
| 2.4 | `### 2.4 Tính đúng và chi phí` | `lec-11-topic-08` | 2 |
| Mục 3 | `## 3. Từ điển cụm LZ78 và từ điển nạp sẵn LZW` | — | 3 |
| 3.1 | `### 3.1 Từ điển cụm LZ78` | `lec-11-topic-09` | 3 |
| 3.2 | `### 3.2 Từ điển nạp sẵn LZW` | `lec-11-topic-10` | 3 |
| 3.3 | `### 3.3 Tính đúng và chi phí của LZW` | `lec-11-topic-11` | 3 |
| Mục 4 | `## 4. Nén ảnh có ngưỡng sai số: biến đổi cosine rời rạc và lượng tử hóa` | — | 4 |
| 4.1 | `### 4.1 Tính chất của bài toán: mất dữ liệu là bắt buộc, biến đổi giữ sai số` | `lec-11-topic-12` | 4 |
| 4.2 | `### 4.2 Lượng tử hóa, mã hệ số và thuật toán nén theo khối` | `lec-11-topic-13` | 4 |
| 4.3 | `### 4.3 Cài đặt nén ảnh theo khối` | `lec-11-topic-14` | 4 |
| 4.4 | `### 4.4 Sai số tái tạo và chi phí` | `lec-11-topic-15` | 4 |
| Mục 5 | `## 5. Biến đổi cosine bằng nhân ma trận và chọn hệ số chất lượng` | — | 5 |
| 5.1 | `### 5.1 Biến đổi cosine bằng nhân ma trận` | `lec-11-topic-16` | 5 |
| 5.2 | `### 5.2 Chọn hệ số chất lượng theo ngưỡng sai số` | `lec-11-topic-17` | 5 |
| Mục 6 | `## 6. Chọn phương pháp nén` | `lec-11-topic-18` | 6 Tổng kết |
| Tình huống | `## Tình huống áp dụng và ứng dụng` | `lec-11-topic-20` | 6 |
| Tóm tắt | `## Tóm tắt chương` | `lec-11-topic-21` | 6 |
| Bài tập củng cố | `## Bài tập củng cố` (một câu, liên kết `exercises.md`, BT-DSFA-3) | `lec-11-topic-22` | recitation |
| Tham khảo | `## Hướng dẫn đọc thêm và tài liệu tham khảo` | `lec-11-topic-23` | 6 |

Biên tập v1 (2026-12-23) bỏ phần Đọc thêm; `lec-11-topic-19` không còn dùng, các mã khác giữ nguyên.

Ánh xạ mục ↔ mạch (GC-DSFA-4): `## 1` → mạch 1; `## 2` → 2; `## 3` → 3; `## 4` → 4; `## 5` → 5; `## 6` cùng Tình huống, Tóm tắt, Tham khảo → 6; `exercises.md` → recitation. Chú thích `note-topic-id` đặt ngay trước tiêu đề `###` (hoặc `##` khi mục không chia).

Tiêu đề Mục 4 dài (khoảng 19 âm tiết); deck dùng dạng ngắn "Nén ảnh có ngưỡng sai số: DCT và lượng tử hóa" nếu tràn dòng. Tên LZ77, LZ78, LZW trong tiêu đề giữ theo bảng thuật ngữ (mục 5). Tiêu đề 2.1, 4.1 nói tính chất cụ thể, không lặp tên thuật toán.

### 4.2 Mạch trang chiếu (69 + 11 trang; trần 72 + 14, NT-DSFA-16 (a); thời gian chỉ ghi ở đây)

| Mạch | Tiêu đề mạch (VP-DSFA-10) | Mục | Nội dung theo NT-DSFA-14 | Câu hỏi của mạch (NT33) | Hình | Trang | Phút |
|---|---|---|---|---|---|---:|---:|
| 1 | Nén chuỗi có cụm lặp và nén ảnh có ngưỡng sai số | 1 | khung NT11 (bìa, tiên quyết và quy ước, mục tiêu, nội dung, vấn đề trung tâm; fragment được dùng, NT-DSFA-16 (c)); B1: bài toán, chuỗi CMU, U1; B2: bài toán, CHEETAH.GS, U2; Định nghĩa 11.1 với hình hai đặc tả | Ảnh $q=2$ còn $18\,367$ byte: tốc độ bit bao nhiêu? ($2{,}30$ bit mỗi điểm) | H1, H2 | 11 | 16 |
| 2 | Nén chuỗi có cụm lặp: nén cửa sổ trượt LZ77 | 2 | tính chất T1–T3 (Bổ đề 11.4, trang ý tưởng chứng minh); ý tưởng, định nghĩa bộ ba (H3); listing mã hóa (MÃ-HÓA-LZ77 + TÌM-KHỚP-DÀI-NHẤT) và chạy tay ba bộ ba (fragment); listing giải mã và chạy tay chồng lấn (H4, fragment); điểm cài đặt; tính đúng (bất biến); chi phí; DEFLATE | Bộ ba $(2,9,\mathrm e)$ sau `abcd`: chép từ đâu khi $\ell>d$? (trắc nghiệm; nhầm lẫn 1) | H3, H4 | 13 | 24 |
| 3 | Từ điển cụm LZ78 và từ điển nạp sẵn LZW | 3 | giới hạn LZ77 có số; LZ78: ý tưởng, listing, chạy tay bốn cặp và cây (H5), đồng bộ, chi phí; giới hạn ký tự thô; LZW: listing mã hóa, chạy tay 10 mã, listing giải mã, mã chưa có (H6, `abababa`), ý tưởng chứng minh Mệnh đề 11.18, chi phí; từ điển đầy | Mã 258 đến khi bộ giải mã mới có tới 257: mục 258 là gì? (`aba`) | H5, H6 | 14 | 25 |
| 4 | Nén ảnh có ngưỡng sai số: DCT và lượng tử hóa | 4 | tính chất T4 (ý tưởng chứng minh), T5 (DCT trực chuẩn, H7), T6 (năng lượng); đường ống (H8); listing NÉN-ẢNH và hàm con; chạy tay khối CHEETAH.GS (H9 zigzag; fragment theo DCT-KHỐI → LƯỢNG-TỬ → GHI-HỆ-SỐ → giải nén); điểm cài đặt; Định lý 11.29 và ý tưởng chứng minh; chi phí | Hệ số $F_{01}=-18$, bước 5: hệ số giải lượng tử là bao nhiêu và lệch bao nhiêu? ($-20$, lệch 2) | H7, H8, H9 | 14 | 27 |
| 5 | DCT bằng nhân ma trận và chọn hệ số chất lượng | 5 | hai vòng rút gọn, mỗi vòng mở bằng giới hạn có số (H10 hai tích ma trận; H11 byte–sai số của hai ảnh với đường $\varepsilon=10$); libjpeg-turbo | Với $\varepsilon=10$, CHEETAH.GS cần mấy lần thử? (5; dừng ở $q=4$) | H10, H11 | 10 | 16 |
| 6 | Tổng kết | 6, Tóm tắt | ba bộ nén trên một chuỗi (Ví dụ 11.12); bảng chọn phương pháp; bảng `Kết quả \| Giả thiết không được bỏ \| Công thức hoặc thuật toán`; bảng `Thuật toán \| Đầu vào \| Bảo đảm \| Chi phí` (6 thuật toán); vấn đề trung tâm; câu hỏi tự kiểm tra; bài tập tổng hợp (11.12, LZSS, không recitation); bài tập về nhà; tài liệu tham khảo; fragment được dùng | Ảnh y tế phải giữ đúng từng điểm: chọn phương pháp nào? (nén từ điển; `source.md` dòng 215) | H1 (bản Tổng kết) | 7 | 12 |
| R | Bài tập trên lớp | `exercises.md` | trang tiêu đề + 5 bài × (đề, lời giải) | — | — | 11 | 60 |

Hình (SVG, nhãn ≤ 5 âm tiết, NT25; sửa từ tệp có sẵn khi được): H1 hai đặc tả (`hai-dac-ta`); H2 Hình 11.14 dạng bảng byte–sai số rút gọn cho Mục 1; H3 cửa sổ và bộ ba (`lz77-cua-so`); H4 chép chồng lấn (`lz77-chep-chong-lan`); H5 cây LZ78 (`lz78-cay`); H6 mã chưa có (`lzw-ma-chua-co`); H7 hàm cơ sở DCT (`dct-ham-co-so`); H8 đường ống, bỏ ô sai phân DC (`jpeg-duong-ong`, sửa); H9 zigzag và mã loạt (`zigzag-khoi-luong-tu`, sửa theo Định nghĩa 11.26); H10 hai tích ma trận $AT^{\top}$ rồi $T(\cdot)$ (mới); H11 byte–sai số hai ảnh, đường $arepsilon=10$ (`note-cheetah-byte-rms`, sửa: thêm CLOWN.GS, đủ 8 điểm). Trình sinh ở `tools/courses/ds-foundation-algorithms/2627-1/img/lec-11/`.

Tổng: $11+13+14+14+10+7=69$ trang giảng, 120 phút. Luận điểm bìa đề xuất (NT11, ≤ 22 âm tiết, storyboard chốt): "Văn bản nén đúng từng byte bằng cụm lặp, ảnh nén gần đúng bằng bỏ chi tiết nhỏ." (18 âm tiết; tác tử storyboard đếm lại). Điều kiện (cụm lặp trong cửa sổ hay từ điển; $E_{\mathrm{RMS}}\le\beta(q)+\tfrac12$) đi vào ghi chú diễn giả.

## 5. Thuật ngữ Việt–Anh (VP-DSFA-5, VP-DSFA-10, VP2; khớp Bài 10)

Quy tắc: tên tiếng Việt trong mọi tiêu đề, khối, mục tiêu; tiếng Anh trong ngoặc ở lần đầu mỗi tài liệu (deck: lần đầu trên mặt trang), kèm mọi tên tiếng Anh thông dụng. Cột "Giữ tiếng Anh?" chỉ "có" khi thuộc ngoại lệ của VP-DSFA-10, kèm lý do.

| Tiếng Việt (dùng trong bài) | Tên tiếng Anh thông dụng | Giữ tiếng Anh? | Ghi chú; khớp Bài 10 |
|---|---|---|---|
| nén không mất thông tin; nén khôi phục đúng | lossless compression | không | Bài 10 dùng "nén không mất thông tin"; "khôi phục đúng" là tên đặc tả |
| nén mất dữ liệu (còn gọi nén mất thông tin) | lossy compression | không | tên bài (D9); Bài 10 nhắc "nén mất thông tin" làm mốc |
| đặc tả khôi phục đúng; đặc tả khôi phục gần đúng | exact / approximate reconstruction | không | |
| bộ nén, bộ giải nén; bộ mã hóa, bộ giải mã | compressor, decompressor; encoder, decoder | không | quy ước đọc cũ giữ |
| tốc độ bit; bit mỗi điểm ảnh | bit rate; bits per pixel (bpp) | không | |
| sai số căn bình phương trung bình | root mean squared error (RMS) | "RMS" có | viết tắt chuẩn, dùng trong $E_{\mathrm{RMS}}$ và trong NG tr. 266 |
| nén bằng từ điển | dictionary-based compression | không | |
| LZ77, LZ78, LZW | — (Lempel–Ziv 1977, 1978; Lempel–Ziv–Welch) | có | tên riêng ghép từ họ tác giả và năm, không có tên tiếng Việt tương đương; `source.md` dòng 211 dùng nguyên |
| nén cửa sổ trượt | sliding-window compression | không | mô tả đi kèm "LZ77" ở tiêu đề Mục 2 |
| cửa sổ trượt; lịch sử; vùng nhìn trước; con trỏ | sliding window; search buffer (text window); look-ahead buffer; cursor | không | |
| cụm; cụm khớp dài nhất; độ dài khớp | phrase; longest match; match length | không | |
| khoảng lùi | offset, distance | không | |
| bộ ba (LZ77); cặp (LZ78); mã (LZW); đơn vị mã | token | không | "token" chỉ trong ngoặc lần đầu (D8) |
| chép tuần tự; chép chồng lấn | sequential copy; overlapping copy | không | |
| từ điển cụm; cây từ điển | phrase dictionary; dictionary tree, trie | không | NG tr. 212 "multiway tree" |
| từ điển nạp sẵn; mã kế tiếp | preloaded dictionary; next code (`next_code`) | không | |
| mã chưa có trong từ điển | the catch; KwKwK case | không | NG tr. 216 "The Catch" |
| từ điển đầy; xóa từ điển | full dictionary; flush, clear code | không | |
| LZSS; DEFLATE; gzip; zlib; PNG; GIF; PDF; TIFF; `compress`; V.42bis | — | có | tên riêng, định dạng, phần mềm, chuẩn |
| bảng băm chuỗi | chained hash table (hash chains) | không | RFC 1951 §4 |
| biến đổi cosine rời rạc (DCT); biến đổi ngược (IDCT) | discrete cosine transform; inverse DCT | "DCT", "IDCT" có | viết tắt chuẩn (NG, PDF32000 §7.4.8, `jpeg.org`) |
| JPEG | Joint Photographic Experts Group | có | tên riêng của ủy ban và chuẩn |
| khối $8\times8$; mã hóa theo khối | block; block coding | không | NG tr. 255 |
| dịch mức | level shift | không | NG tr. 268 |
| hệ số DC; hệ số AC | DC coefficient; AC coefficients | "DC", "AC" có | viết tắt chuẩn trong JPEG và NG tr. 261; định nghĩa tại chỗ |
| ma trận trực chuẩn; bảo toàn tổng bình phương | orthonormal matrix; energy conservation | không | |
| lượng tử hóa; bước lượng tử; ma trận lượng tử; giải lượng tử | quantization; step size, quantum; quantization matrix (table); dequantization | không | NG tr. 259 |
| hệ số chất lượng | quality factor | không | NG tr. 260 |
| thứ tự zigzag | zig-zag sequence | "zigzag" có | từ thông dụng trong tiếng Việt ("đường zigzag"); không có từ thuần Việt ngắn tương đương |
| mã độ dài loạt; loạt số 0; mã biên độ | run-length encoding (RLE); run of zeros; amplitude code | không | Bài 10 dựng lại bỏ thuật ngữ này, nên Bài 11 giới thiệu lần đầu |
| mã hóa entropy | entropy coding | không | chỉ một câu nối Bài 10 (Q9) |
| nhân ma trận; tích ma trận | matrix multiplication | không | NG tr. 255 |
| đánh đổi tốc độ bit–sai số | rate–distortion trade-off | không | |
| hiện tượng khối | blocking (artifacts) | không | NG tr. 287 |

Từ không dùng: "đáp án"; "token" để trần; "trie" để trần; "phân bố" (VP-DSFA-8); "đống" (VP-DSFA-9, nếu nhắc heap).

## 6. Mục tiêu học tập, khái niệm trọng tâm, tiên quyết, ký hiệu

### 6.1 Mục tiêu học tập (≤ 6; dòng đi vào ghi chú, `no-ai-slop` Edit; dạng ngắn ≤ 12 âm tiết cho deck, NT34)

| Mã | Mục tiêu (ghi chú) | Dạng ngắn (deck) | Mục | Bài tập ghi chú; `exercises.md` |
|---|---|---|---|---|
| M1 | Đặc tả hai bài toán nén và tính tốc độ bit, sai số RMS | Đặc tả bài toán, tính tốc độ bit | 1 | 11.1 |
| M2 | Mã hóa, giải mã LZ77 và chứng minh bộ giải mã khôi phục đúng | Chạy và chứng minh LZ77 | 2 | 11.2, 11.3; 11.10, 11.11, 11.12 |
| M3 | Mã hóa, giải mã LZ78 và LZW, kể cả mã chưa có trong từ điển | Chạy LZ78 và LZW | 3 | 11.4, 11.5; 11.13, 11.14 |
| M4 | Nén một khối $8\times8$ và chặn sai số theo bước lượng tử | Nén một khối, chặn sai số | 4 | 11.6, 11.7; 11.15 |
| M5 | Đếm phép nhân của DCT và chọn hệ số chất lượng theo ngưỡng | Đếm chi phí, chọn hệ số chất lượng | 5 | 11.8; 11.15 (phần chi phí) |
| M6 | Chọn phương pháp nén theo đặc tả, dạng dư thừa và bộ nhớ | Chọn phương pháp nén | 6 | 11.9 |

Mục tiêu không chứa số hiệu khối, không ký hiệu mới ngoài $8\times8$ (GC16, VP21). Số âm tiết dạng ngắn: tác tử storyboard đếm lại.

### 6.2 Khái niệm trọng tâm (GC18; ví dụ và phi ví dụ vi phạm đúng một điều kiện, đặt cạnh phát biểu, GC9–GC10)

| Khái niệm | Mục tiêu | Định nghĩa; ví dụ; phi ví dụ | Kết quả |
|---|---|---|---|
| K1. Bộ ba LZ77 | M2 | Định nghĩa 11.5; ví dụ $(3,4,\mathrm b)$ tại $p=3$; phi ví dụ $(3,4,\mathrm b)$ tại $p=2$ (vi phạm $d\le p$: ô nguồn đầu là $x_0$) (cũ, giữ) [tính lại ✓] | Bổ đề 11.4, Định lý 11.8, Mệnh đề 11.9 |
| K2. Từ điển đồng bộ (LZ78/LZW) | M3 | Định nghĩa 11.11, 11.15; ví dụ: sau bốn cặp hai phía cùng có $1{:}\,\mathrm a$, $2{:}\,\mathrm{ab}$, $3{:}\,\mathrm{aa}$, $4{:}\,\mathrm c$; phi ví dụ: bộ giải mã LZW thêm mục ngay khi đọc mã (không chậm một mục) thì ở mã thứ hai `97` nó thêm $256=\mathrm{a?}$ khi chưa biết ký tự kế (vi phạm "mục mới cần ký tự đầu của cụm kế") | Định lý 11.13, Mệnh đề 11.18, Định lý 11.19 |
| K3. Lượng tử hóa | M4, M5 | Định nghĩa 11.25; ví dụ $F_{01}=-18$, $Q_{01}=5$: $-3{,}6\to-4\to-20$, lệch 2; phi ví dụ: $F_{01}=-18$ và $F'_{01}=-21$ cùng cho $\hat F=-4$ (mọi giá trị trong $(-22{,}5;-17{,}5]$), nên không đảo được (vi phạm tính đơn ánh, tức chính điều làm mất dữ liệu) [tính lại ✓] | Mệnh đề 11.28, Định lý 11.29 |

Câu hỏi về lý do một bước của chứng minh trọng tâm (GC27): bước "$x_{p+j-d}$ đã được ghi trước khi chép $x_{p+j}$" của Bổ đề 11.4 (Mục 2); bước Parseval "$\sum(F-\tilde F)^2=\sum(A-\tilde A)^2$" của Định lý 11.29 (Mục 4).

### 6.3 Kiến thức tiên quyết (câu quy ước: "Số hiệu `10.k` chỉ ghi chú Bài 10; tương tự `08.k`, `01.k`")

| Kết quả | Số hiệu | Phát biểu lại | Dùng ở |
|---|---|---|---|
| Mã giải mã duy nhất | Định nghĩa 10.1 (theo dàn ý Bài 10) | phép nối từ mã là đơn ánh | Mục 1.1 |
| Không mã nào rút ngắn mọi thông điệp | Mệnh đề 10.2 (theo dàn ý Bài 10) | $2^n$ chuỗi, $2^n-1$ chuỗi ngắn hơn | T1, Mệnh đề 11.22 |
| Mô hình, bộ mã, cách dừng | Định nghĩa 10.3, Nhận xét 10.4 (theo dàn ý Bài 10) | hai phía chung quy tắc cập nhật và cách dừng (`EOS` hoặc độ dài) | Định lý 11.13, 11.19 |
| Entropy; mã Huffman; cận | Định nghĩa 10.7 (cũ 10.11), Thuật toán 10.14, Hệ quả 10.19 (theo dàn ý Bài 10) | $H(P)\le\bar\ell<H(P)+1$ | Ví dụ 11.1, Nhận xét 11.10, 11.31 |
| Mã số học | Định lý 10.34 (theo dàn ý Bài 10) | $<I(x)+2$ bit | một câu ở Nhận xét 11.31 (JPEG cho phép Huffman hoặc mã số học, NG tr. 261) |
| Số bit của một bộ đếm | Bài 08, Mục 1.3 (ghi chú Bài 08 dựng lại, dòng 222) | $r+1$ giá trị cần $\lceil\log_2(r+1)\rceil$ bit | Mệnh đề 11.9, 11.14, 11.20 |
| Bất biến vòng lặp | Mệnh đề 01.12 (Bài 01) | đúng trước vòng, được giữ, cho kết luận khi dừng | Định lý 11.8, Mệnh đề 11.28 |
| Bảng băm | học phần CTDL; CLRS Chương 11 | băm đều, hệ số tải hằng: tra, chèn kỳ vọng $O(1)$ | Mệnh đề 11.14, 11.20 |
| Ma trận trực chuẩn, vết, tích ma trận | Đại số tuyến tính | $XX^{\top}=I$; $\operatorname{tr}(XY)=\operatorname{tr}(YX)$; tích $8\times8$ tốn $8^3$ phép nhân | Mệnh đề 11.24, Định lý 11.29, Mục 5.1 |
| Biến tích thành tổng | toán phổ thông | $2\cos\theta\cos\omega=\cos(\theta-\omega)+\cos(\theta+\omega)$ | chứng minh Mệnh đề 11.24 |

Bỏ so với bản cũ: địa chỉ mở và cận $1/(1-\alpha)$ (chỉ dùng ở Nhận xét LZW12 cũ, nay bỏ); "biến tạm" dài dòng đầu mục (thay bằng một câu). "**Câu hỏi ôn nhanh.**" (3 câu, lời giải gập): (1) 5 giá trị của độ dài khớp $\ell\in\{0,\ldots,4\}$ cần mấy bit [3]; (2) có bao nhiêu chuỗi bit độ dài nhỏ hơn 8 [255]; (3) tích hai ma trận $8\times8$ tốn bao nhiêu phép nhân [512] [tính lại ✓].

### 6.4 Bảng ký hiệu (GC7, GC-DSFA-5; ký hiệu dùng ở ≥ 2 mục hoặc trong giả thiết)

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu |
|---|---|---|
| $\Sigma$ | bảng chữ cái | 256 byte |
| $x=x_1\cdots x_n$; $x[i..j]$ | chuỗi đầu vào; đoạn | |
| $\varphi$; $\psi$; $y$ | bộ nén; bộ giải nén; dữ liệu tái tạo | |
| $m$; $m_{\mathrm h}$, $m_{\mathrm w}$ | số mẫu; số hàng, số cột ảnh | |
| $R$; $E_{\mathrm{RMS}}$; $\varepsilon$ | tốc độ bit; sai số căn bình phương trung bình; ngưỡng | bit mỗi mẫu; mức xám |
| $p$; $W$; $L$ | con trỏ; cỡ cửa sổ; độ dài khớp tối đa | |
| $(d,\ell,c)$ | bộ ba LZ77 | $0\le d\le W$, $0\le\ell\le L$ |
| $\tau$ | số đơn vị mã | |
| $D$, $D[i]$; $(i,c)$ | từ điển, cụm mã $i$; cặp LZ78 | |
| $w$; $k$; $\texttt{next\_code}$; $\operatorname{first}(w)$ | cụm hiện tại; mã đọc vào; mã chưa cấp nhỏ nhất; ký tự đầu | |
| $M$; $b$ | số mục tối đa của từ điển; bit mỗi mã | $M=2^b$ |
| `EOS` | ký hiệu kết thúc dòng | ngoài $\Sigma$ |
| $P$; $A$ | khối điểm ảnh $8\times8$; khối sau dịch mức | $\{0..255\}$; $\{-128..127\}$ |
| $T$; $F$ | ma trận DCT; hệ số DCT $F=TAT^{\top}$ | trực chuẩn; thực |
| $Q$; $q$ | ma trận lượng tử; hệ số chất lượng | $Q_{uv}=1+(1+u+v)q$ |
| $\hat F$; $\tilde F$; $\tilde A$; $\tilde P$ | số nguyên lượng tử; hệ số giải lượng tử; khối tái tạo trước và sau làm tròn, cắt | |
| $\beta(q)$ | cận sai số của một khối | mức xám |

18 dòng (GC7 "khoảng 15"): ghi lý do trong `review-log.md` (hai bài toán, sáu thuật toán dùng chung). Bỏ so với bản cũ (27 dòng): $\{0,1\}^*$ (giới thiệu tại chỗ ở Định nghĩa 11.1), $\alpha$, $K$, $\kappa$, $\delta_\kappa$, $(r,s,a)$ (mã hệ số mới theo NG, ký hiệu cục bộ ở Định nghĩa 11.26), $\lvert\cdot\rvert$. Ký hiệu cục bộ: $\gamma(u)$ (Định nghĩa 11.23), $\mu$, $\theta$ (chứng minh Mệnh đề 11.24), $\chi$, $S$ (Mệnh đề 11.18), $B$ (Mục 5.1), $\mathcal Q$, $q_\beta$ (Mục 5.2), $\lambda$ (Bài tập 11.2). Quy ước đọc giữ (dấu phẩy thập phân; chuỗi trong khối mã; ký tự đứng riêng chữ đứng; `␣`; chỉ số từ 0; mã byte $\mathrm a\mapsto97$).

## 7. Ánh xạ cũ → mới, ngân sách chữ, tham chiếu từ Bài 12–13

### 7.1 Số hiệu mới (bộ đếm chung 11.k; bộ đếm riêng cho Ví dụ, Bài tập, Tình huống — GC19, GC-DSFA-11)

Khối có số: Định nghĩa 11.1 (bộ nén, hai đặc tả, tốc độ bit, $E_{\mathrm{RMS}}$), 11.2 (B1), 11.3 (B2); Bổ đề 11.4 (chép tuần tự); Định nghĩa 11.5 (cửa sổ, vùng nhìn trước, bộ ba); Thuật toán 11.6 (mã hóa LZ77), 11.7 (giải mã LZ77); Định lý 11.8; Mệnh đề 11.9; Nhận xét 11.10 (Trong thực hành: DEFLATE, LZSS, bảng băm chuỗi); Định nghĩa 11.11 (từ điển cụm, cặp, cây; đóng với tiền tố); Thuật toán 11.12 (mã hóa và giải mã LZ78); Định lý 11.13; Mệnh đề 11.14; Định nghĩa 11.15 (từ điển nạp sẵn, mã kế tiếp); Thuật toán 11.16 (mã hóa LZW), 11.17 (giải mã LZW); Mệnh đề 11.18 (mã chưa có); Định lý 11.19; Mệnh đề 11.20; Nhận xét 11.21 (Trong thực hành: từ điển đầy, độ rộng mã, `compress`, GIF, PDF); Mệnh đề 11.22 (nén mọi ảnh ngắn đi phải mất dữ liệu); Định nghĩa 11.23 (dịch mức, DCT, IDCT); Mệnh đề 11.24 (DCT trực chuẩn, bảo toàn tổng bình phương); Định nghĩa 11.25 (ma trận lượng tử, lượng tử hóa, giải lượng tử); Định nghĩa 11.26 (hệ số DC, AC, thứ tự zigzag, mã loạt số 0 và mã biên độ); Thuật toán 11.27 (nén và giải nén ảnh theo khối); Mệnh đề 11.28; Định lý 11.29; Mệnh đề 11.30 (chi phí); Nhận xét 11.31 (Trong thực hành: DCT.C cắt cụt thương; JPEG sai phân DC và Huffman); Thuật toán 11.32 (DCT dạng nhân ma trận); Mệnh đề 11.33; Thuật toán 11.34 (chọn hệ số chất lượng); Mệnh đề 11.35. Vòng biên tập v1 (2026-12-23) bỏ Nhận xét 11.36–11.40 và cả phần Đọc thêm (`lec-11-topic-19`); vì các khối này nằm cuối dãy, số hiệu 11.1–11.35 không đổi.

Ví dụ 11.1–11.12 (mục 3, mục 4.2); Bài tập trong ghi chú 11.1–11.6 (sau biên tập v1); `exercises.md` 11.10–11.15; Tình huống 11.1–11.2 (sau biên tập v1).

Biên tập v1 (2026-12-23), đổi so với bảng 7.2: Bài tập 11.3 cũ (100 chữ A) và 11.4 cũ (LZ78 DAD) bỏ; 11.5 → 11.3 (LZW WED), 11.7 → 11.4 (khối phẳng), 11.8 → 11.5 (chọn $q$, $\varepsilon=8$), 11.9 → 11.6 (ba kho); Bài tập 11.6 cũ (ô (7,7)) bỏ. Tình huống 11.3 (LZW tệp ngắn) bỏ. Tên Mục 4: "Nén ảnh có ngưỡng sai số: biến đổi cosine rời rạc và lượng tử hóa"; Mục 5: "Biến đổi cosine bằng nhân ma trận và chọn hệ số chất lượng". Độ dài sau biên tập: phần chữ 16 500, tổng 18 024 (`wc_text.py`).

### 7.2 Từng khối cũ đi đâu

Ký hiệu: **giữ** (nội dung, có thể sửa lời), **rút** (giữ ý, cắt chữ), **bỏ** (kèm lý do an toàn). Cột "Mới" theo ghi chú sau biên tập v1 (2026-12-23); "(v1)" đánh dấu quyết định của vòng biên tập đó.

| Khối cũ | Mới | Quyết định | Lý do |
|---|---|---|---|
| Đoạn dẫn, câu hỏi trung tâm cũ | đoạn dẫn mới (mục 1.1) | rút | câu hỏi mới một ý (VP25) |
| Mục tiêu (6 dòng, 239 chữ) | M1–M6 | rút | mỗi mục tiêu một dòng (NT34) |
| Tiên quyết (572 chữ) | mục 6.3 | rút | bỏ địa chỉ mở, cận $1/(1-\alpha)$; thêm Bài 08 Mục 1.3 |
| Ký hiệu (27 dòng, 841 chữ) | 18 dòng | rút | mục 6.4 |
| Ví dụ 11.1 (CHEETAH.GS ba $q$) | Ví dụ 11.2 | giữ | ví dụ mở B2 |
| Định nghĩa 11.1 | Định nghĩa 11.1 | giữ, rút | |
| Mệnh đề 11.2 | Mệnh đề 11.22 (Mục 4.1) | giữ, chuyển | tính chất của B2 (bước 4) |
| Nhận xét 11.3 (Trong thực hành, Mục 1) | U1, U2 trong Mục 1.2–1.3 | thay bằng bảng ứng dụng | ứng dụng đã kiểm nguồn chính thức (mục 2.1) |
| Mục 1.2 (giới hạn nén khôi phục đúng) | T1 ở Mục 2.1 | rút | một đoạn dẫn Mệnh đề 10.2 |
| Bài tập 11.1 (đọc bảng, 5 hàng) | Bài tập 11.1 | giữ, sửa số | đủ 8 hàng Hình 11.14 (C3) |
| Ví dụ 11.2 (ba bộ ba đầu) | Ví dụ 11.3 | giữ | bước 6, đặt sau Thuật toán 11.6 (bản cũ đặt trước định nghĩa) |
| Định nghĩa 11.4 | Định nghĩa 11.5 | giữ | |
| Thuật toán 11.5 | Thuật toán 11.6 | giữ, tách hàm con TÌM-KHỚP-DÀI-NHẤT | GC29 |
| Ví dụ 11.3 (giải mã $(3,4,\mathrm b)$) | Ví dụ 11.4 | giữ | |
| Thuật toán 11.6 | Thuật toán 11.7 | giữ, hàm con CHÉP-TUẦN-TỰ | |
| Bổ đề 11.7 | Bổ đề 11.4 | giữ, chuyển lên Mục 2.1 | tính chất của bài toán trước thuật toán (NT-DSFA-14 bước 4) |
| Định lý 11.8; Mệnh đề 11.9 | Định lý 11.8; Mệnh đề 11.9 | giữ, rút lời | |
| Nhận xét 11.10 | Nhận xét 11.10 | giữ, thêm RFC 1951 | |
| Bài tập 11.2, 11.3 | Bài tập 11.2; — | giữ 11.2; bỏ 11.3 (v1) | 11.3 (100 chữ A) trùng nhận xét sau Mệnh đề 11.9 |
| Ví dụ 11.4 + 11.5 (LZ78) | Ví dụ 11.5 | gộp | vòng rút gọn, một ví dụ mã hóa và giải mã |
| Định nghĩa 11.11; Bổ đề 11.12 | Định nghĩa 11.11 | gộp | tính đóng với tiền tố thành một câu có lý do một dòng; chỉ dùng cho cây |
| Thuật toán 11.13 + 11.14 | Thuật toán 11.12 | gộp | vòng rút gọn |
| Định lý 11.15; Mệnh đề 11.16 | Định lý 11.13; Mệnh đề 11.14 | rút | chứng minh ≤ 150 từ |
| Nhận xét 11.17 (từ điển đầy) | Nhận xét 11.21 | gộp với 11.25 | mỗi `##` một "Trong thực hành" |
| Bài tập 11.4 (DAD…) | — | bỏ (v1) | trùng Ví dụ 11.5 (LZ78 mã hóa và giải mã); Mục 3 giữ Bài tập 11.3 |
| Ví dụ 11.6, 11.7 | Ví dụ 11.6 | gộp | |
| Ví dụ 11.8 | Ví dụ 11.7 | giữ (D7) | |
| Định nghĩa 11.18; Thuật toán 11.19, 11.20 | Định nghĩa 11.15; Thuật toán 11.16, 11.17 | giữ | |
| Bổ đề 11.21 | trong chứng minh Mệnh đề 11.18 | gộp | chỉ dùng ở đó |
| Mệnh đề 11.22; Định lý 11.23; Mệnh đề 11.24 | 11.18; 11.19; 11.20 | giữ, rút | |
| Nhận xét 11.25 (độ rộng mã cố định) | Nhận xét 11.21 | gộp | mã 9–12 bit của PDF nằm trong Nhận xét 11.21; Đọc thêm bỏ (v1) |
| Bài tập 11.5 (WED) | Bài tập 11.3 | giữ | 12 mã, 11 mục [tính lại ✓] |
| Bài tập 11.6 (toàn chữ a) | — | bỏ | trùng ý Bài tập 11.3 (một ký tự lặp) và Ví dụ 11.7 (mã chưa có); không mục tiêu nào mất bài tập |
| Ví dụ 11.9 (khối, DC) + 11.10 (năng lượng) | Ví dụ 11.8 | gộp | |
| Định nghĩa 11.26 | Định nghĩa 11.23 | giữ | |
| Bổ đề 11.27 (tổng cosine) | bước đầu chứng minh Mệnh đề 11.24 | gộp | chỉ dùng ở đó |
| Mệnh đề 11.28 | Mệnh đề 11.24 | giữ | |
| Định nghĩa 11.29 | Định nghĩa 11.25 | giữ (làm tròn, D4) | |
| Ví dụ 11.11, 11.12, 11.13 | Ví dụ 11.9 | gộp thành một vết theo hàm con | NT-DSFA-14 bước 6; sửa $4{,}12\to4{,}18$ (C4) |
| Mệnh đề 11.30 + 11.33 | Mệnh đề 11.28 | gộp | |
| Định lý 11.31 | Định lý 11.29 | giữ | |
| Định nghĩa 11.32 (AC, sai phân DC, zigzag, mã loạt $(r,s,a)$) | Định nghĩa 11.26 | sửa | mã theo DCT.C của NG (không sai phân DC), để mã khớp chương trình và số đo Hình 11.14 (C1) |
| Thuật toán 11.34 | Thuật toán 11.27 | sửa, tách hàm con | GC29; listing ≤ 20 dòng mỗi thủ tục |
| Nhận xét 11.35 | Nhận xét 11.31 | giữ, thêm sai phân DC, Huffman (Q9) | |
| Bài tập 11.7 (ô (7,7)) | — | bỏ (v1) | trùng phần lượng tử của Ví dụ 11.9 |
| Bài tập 11.8 (ba ô) | — | bỏ | Ví dụ 11.9 đã tính đủ các ô; Bài tập 11.4 giữ mục tiêu M4 |
| Bài tập 11.9 (cận sai số và số đo) | Bài tập 11.5 | sửa | thành bài chọn $q$ ở $\varepsilon=8$ (M5) |
| Bài tập 11.10 | Bài tập 11.4 | sửa | mã theo Định nghĩa 11.26 mới |
| Mục 5 phần chi phí ma trận (trong Mệnh đề cũ) | Mục 5.1 | tách | cải tiến 1 của B2 |
| Ví dụ 11.14 (ba bộ nén) | Ví dụ 11.12 | giữ | |
| Nhận xét 11.36 | — | bỏ (v1) | trùng bảng Mục 6 và Ví dụ 11.12 |
| Bài tập 11.11 | Bài tập 11.6 | giữ | |
| Tình huống 11.1 (danh mục) | Tình huống 11.1 | sửa | dùng Thuật toán 11.34; số mục 7.4 |
| Tình huống 11.2 (nén từ điển cho ảnh) | Tình huống 11.2 | giữ, rút | $96\,000$ và $72\,000$ byte [tính lại ✓] |
| Tình huống 11.3 (LZW tệp ngắn) | — | bỏ (v1) | trùng điểm hòa vốn của Mệnh đề 11.20; còn hai tình huống, một vi phạm giả thiết (GC-DSFA-12) |
| Tình huống 11.4 (Calgary) | — | bỏ | số đo $2{,}59$ bpc chỉ dựa trang chiếu CMU-I, kho $10^9$ byte là giả sử; U1 (RFC 1951) đã cho ứng dụng thật của gzip; GC-DSFA-12 cần tối thiểu hai tình huống, một vi phạm |
| Đoạn "Ứng dụng." cuối phần Tình huống | U1, U2 | chuyển | |
| Tóm tắt (884 chữ) | Tóm tắt (7 gạch) + 3 câu ôn | rút | GC-DSFA-14 |
| Nhận xét "Trong thực hành" Mục 5 (`jpeg_set_quality`, `dct_method`), Đọc thêm 11.38–11.40 (bản nháp) | — | bỏ (v1) | ứng dụng libjpeg-turbo còn ở danh mục Mục 1.3; 11.40 (Wyner–Ziv) không đúng với LZ77 cửa sổ, trường cố định (A4) |
| Tham khảo (495 chữ) | ≈ 350 | rút, thêm URL đã mở | |
| Hình `note-cau-truc-chuong-11.svg` | — | bỏ | bản đồ chủ đề không vào ghi chú |
| Hình `note-jpeg-duong-ong.svg`, `note-zigzag-khoi-luong-tu.svg`, `note-cheetah-byte-rms.svg` | H8, H9, H11 | sửa | bỏ ô sai phân DC; mã mới; thêm CLOWN.GS, đủ 8 hàng |

### 7.3 Ngân sách chữ (`wc -w`, không tính khối mã; nhắm 13 500; trần biên tập v1: 16 500)

| Phần | Cũ | Dự kiến | Sau biên tập v1 |
|---|---:|---:|---:|
| Đầu bài (dẫn, mục tiêu, tiên quyết, ký hiệu) | 1 820 | 1 200 | 1 168 |
| Mục 1 | 2 868 | 1 400 | 1 765 |
| Mục 2 | 4 562 | 2 400 | 2 976 |
| Mục 3 (cũ Mục 3 + 4) | 8 969 | 2 100 | 3 814 |
| Mục 4 | 7 488 (cũ Mục 5) | 2 700 | 3 423 |
| Mục 5 | — | 1 100 | 1 436 |
| Mục 6 | 1 748 | 600 | 804 |
| Đọc thêm | — | 450 | bỏ |
| Tình huống | 1 548 | 750 | 296 |
| Tóm tắt, câu hỏi ôn | 884 | 450 | 413 |
| Bài tập củng cố, tham khảo | 520 | 380 | 405 |
| **Tổng** | **30 407** | **13 530** | **16 500** |

Sau biên tập v1, cả tệp 18 024 (`wc -w`, kể cả 1 524 chữ trong khối mã). Khối mã khoảng 230 dòng (mục 10).

### 7.4 Tham chiếu từ Bài 12–13

`grep` trên `materials/lec-12/`, `materials/lec-13/`, `lecture-12-*.html`, `lecture-13-*.html` (2026-12-23): không có tham chiếu tới số hiệu Bài 11. Chỉ `planning/lec-12/outline.md` dòng 153 nhắc "Bảng băm dùng chuỗi và hệ số tải (Bài 06, Bài 11; người soạn tra số hiệu khối)" — tệp planning, không cần giữ số. Nội dung đó ở Bài 11 mới nằm trong Mệnh đề 11.14 và Nhận xét 11.10; báo người soạn Bài 12 nếu cần.

Số trong Tình huống 11.1 mới [tính lại ✓]: $\varepsilon=10$, hai ảnh mẫu; Thuật toán 11.34 chọn $q=4$ cho CHEETAH.GS ($11\,731$ byte), $q=5$ cho CLOWN.GS ($8\,636$); chung $q=4$: $21\,405$; theo cận $\beta(q)+\tfrac12$ (bộ lượng tử làm tròn) chỉ bảo đảm $q=2$: $32\,610$, tức chọn theo số đo tiết kiệm $12\,243$ byte ($37{,}5\,\%$). Giả thiết được thỏa: cạnh chia hết cho 8, ảnh xám. Chi phí kho $1\,000$ ảnh, tối đa 8 lần thử: $1{,}6\cdot10^{10}$ phép nhân dạng ma trận, $1{,}3\cdot10^{11}$ dạng định nghĩa.

## 8. Nguồn theo mục (trang; lỗi in đã tính lại)

| Mục | Nguồn chính | Nguồn phụ |
|---|---|---|
| 1 | NG tr. 168–172 (từ điển), 246–248 (mất dữ liệu), 266 (RMS), 287 (Hình 11.14) | CMU-L tc. 3–5; MIT 15-564 lec3 (động lực); danh mục ứng dụng: RFC 1950–1952, PNG 1.2, PDF32000 §7.4.4, §7.4.8, `jpeg.org`, libjpeg-turbo `libjpeg.txt` |
| 2 | NG tr. 173–184 (LZ77, LZSS), 208–209 (giới hạn) | CMU-LZ tc. 3–9; RFC 1951 |
| 3 | NG tr. 208–226 (LZ78, LZW, The Catch tr. 216–217) | CMU-LZ tc. 11–19; PDF32000 §7.4.4 |
| 4 | NG tr. 249–271 (DCT, lượng tử, zigzag, DCT.C) | CMU-L tc. 7–17; PDF32000 §7.4.8 |
| 5 | NG tr. 255–257 (nhân ma trận), 259–260 (chọn ma trận lượng tử), 287 | |
| 6 | NG tr. 170–172, 246–248 | `source.md` dòng 214–215 |
| Tham khảo | Ziv–Lempel 1977 (IEEE Trans. IT-23), Ziv–Lempel 1978 | (Đọc thêm bỏ ở biên tập v1; PDF32000 §7.4.4.2 dùng ở Nhận xét 11.21) |
| `exercises.md` | CMU-LZ tc. 4, 5, 7, 13, 16; CMU-L tc. 11 | |

Lỗi in và chỗ khác nguồn đã tính lại:
- NG Hình 11.9/11.10: $F_{07}$ in 19, giá trị đúng $-18{,}94$ (giữ chú thích của ghi chú cũ) [tính lại ✓].
- NG tr. 179 nói "two-byte token" cho 12+4 bit; với ký tự kèm theo là 24 bit (D5 cũ giữ).
- Bản cũ chỉ lấy 5 hàng Hình 11.14; ảnh trang 287 có 8 hàng ($q=1,2,3,4,5,10,15,25$) [đã đọc ảnh phóng to].
- NG tr. 261, 265: DCT.C không sai phân DC, không Huffman; ghi chú mới theo DCT.C cho mã hệ số.
- Thứ tự zigzag không rút ngắn khối Hình 11.9 với mã của NG: theo hàng 199 bit, zigzag 205 bit (9 so với 15 số 0 cuối) [tính lại ✓]; không viết "zigzag rút ngắn khối này"; zigzag lợi trung bình trên ảnh (NG tr. 263) — phát biểu lấy nguồn, không chứng minh.

## 9. Ví dụ xuyên suốt, tình huống, nhầm lẫn

- Ví dụ xuyên suốt: mục 0. Mỗi lần dùng lại trả lời câu hỏi mới: `aabaacabcabcb` cho LZ78 (từ điển), LZW (bỏ ký tự thô), Mục 6 (so ba bộ nén, cùng chuỗi); khối CHEETAH.GS cho DCT, lượng tử, mã, sai số, rồi nhân ma trận (Ví dụ 11.10); Hình 11.14 cho Mục 1, Mục 5, Tình huống 11.1.
- Tình huống (GC-DSFA-12; khung bài toán, mô hình hóa, kiểm giả thiết, áp dụng và chi phí, diễn giải, dẫn ngược): 11.1 danh mục $1\,000$ ảnh — thỏa; 11.2 nén từ điển cho ảnh chụp — **vi phạm** giả thiết cụm khớp dài; 11.3 LZW cho tệp 19 byte — **vi phạm** giả thiết đầu vào đủ dài.
- Nhầm lẫn có nguồn (GC11):
  1. "Bộ ba $(d,\ell,c)$ cần $\ell\le d$" — CMU-LZ tc. 6 đặt đúng câu hỏi $(2,9,\mathrm e)$; Bổ đề 11.4 trả lời.
  2. "Bộ giải mã LZW luôn có sẵn mục của mã vừa đọc" — NG tr. 216 "The Catch"; CMU-LZ tc. 16; Mệnh đề 11.18.
  3. "Bước DCT làm mất dữ liệu" — NG tr. 260 nói chỉ lượng tử hóa mất; PDF32000 §7.4.8 "It is this quantization…"; Mệnh đề 11.24 và 11.28.
  4. "Hệ số chất lượng cố định cho cùng sai số trên mọi ảnh" — NG Hình 11.14: cùng $q=5$, CHEETAH.GS $10{,}9$, CLOWN.GS $8{,}6$; Mục 5.2.

## 10. Gói mã `materials/lec-11/code/` (theo mẫu lec-13)

| Tệp | Hàm (khớp tên hàm con, GC29) | Bộ đếm |
|---|---|---|
| `lz77.py` | `tim_khop_dai_nhat`, `ma_hoa_lz77`, `chep_tuan_tu`, `giai_ma_lz77` | `so_sanh` (phép so ký tự), `ghi` |
| `lz78_lzw.py` | `tra_con`, `them_nut`, `ma_hoa_lz78`, `doc_cum`, `giai_ma_lz78`, `ma_hoa_lzw`, `giai_ma_lzw` | `tra` (phép tra từ điển), `them` |
| `dct_anh.py` | `dich_muc`, `dct_khoi`, `dct_ma_tran`, `luong_tu`, `ghi_he_so`, `doc_he_so`, `giai_luong_tu`, `idct_khoi`, `nen_anh`, `giai_nen_anh`, `do_sai_so`, `chon_he_so` | `nhan` (phép nhân), `bit` |
| `bo_dem.py` | lớp `BoDem` (như lec-08, lec-13) | |
| `check_practice.py` | chạy lại mọi số [tính lại ✓] của mục 3, 7.4 (70, 72, 90 bit; dãy mã LZW; $\hat F$ 30 số khác 0; 205 bit; $4{,}18$; $8\,192$ và $1\,024$ phép nhân; khối Hình 11.9 nhúng sẵn) | |
| `practice-README.md` | cách chạy bằng Python chuẩn (chỉ `math`), bảng số kỳ vọng | |

Ràng buộc: chỉ thư viện chuẩn; không đọc tệp ảnh NG (không có quyền phân phối), dùng khối Hình 11.9 chép tay và một ảnh tổng hợp nhỏ để thử `chon_he_so`; `check_practice.py` thoát mã 0 khi mọi số khớp. Ghi chú nhúng các hàm chính trong ```` ```python fold ```` ở 2.3, 3.3, 4.3 (≤ 40 dòng mỗi khối), phần còn lại trỏ tệp.

## 11. Bài tập

### 11.1 Trong ghi chú (cuối mỗi mục `##`; lời giải gập; BT-DSFA-1)

| Số | Mục | Nội dung | Mục tiêu | Số kiểm |
|---|---|---|---|---|
| 11.1 | 1 | đọc Hình 11.14 (đủ 8 hàng): tốc độ bit, $q$ lớn nhất đạt $\varepsilon=8$ cho từng ảnh | M1 | CHEETAH.GS $q=2$ ($2{,}30$ bpp), CLOWN.GS $q=4$ ($1{,}21$ bpp) [tính lại ✓] |
| 11.2 | 2 | số bit một bộ ba, điểm hòa vốn theo $W$, $L$ | M2 | $W=4\,096$, $L=15$: 24 bit, 3 ký tự |
| 11.3 | 2 | một trăm chữ A | M2 | (giữ bản cũ; người soạn tính lại) |
| 11.4 | 3 | LZ78 `DAD␣DADA␣DADDY␣DADO` | M3 | 9 cặp, cuối $(6,\mathrm O)$ [tính lại ✓] |
| 11.5 | 3 | LZW `␣WED␣WE␣WEE␣WEB␣WET` | M3 | 12 mã, 11 mục [tính lại ✓] |
| 11.6 | 4 | ngưỡng của ô $(7,7)$ | M4 | $Q_{77}=1+15q$ |
| 11.7 | 4 | một hệ số DCT và một đoạn mã loạt số 0 | M4 | người soạn tính theo Định nghĩa 11.26 |
| 11.8 | 5 | chọn $q$ cho hai ảnh ở $\varepsilon=8$; số lần thử; so với $q$ chung | M5 | riêng $28\,041$ byte; chung $q=2$ $32\,610$; thừa $4\,569$ ($16{,}3\,\%$) [tính lại ✓] |
| 11.9 | 6 | chọn phương pháp cho ba kho | M6 | (giữ bản cũ) |

### 11.2 `exercises.md` (chỉ CMU 15-499, BT-DSFA-2; BT-DSFA-7)

| Số | Nguồn | Nội dung | Mục tiêu | Recitation |
|---|---|---|---|---|
| 11.10 | CMU-LZ tc. 6 | bộ ba $(2,9,\mathrm e)$ sau `abcd` | M2 | có |
| 11.11 | CMU-LZ tc. 5 | hoàn tất vết LZ77 (hai bộ ba cuối) | M2 | có |
| 11.12 | CMU-LZ tc. 7 | LZSS kiểu gzip | M2 | không |
| 11.13 | CMU-LZ tc. 13 | hoàn tất vết LZ78 (cặp 5, 6) | M3 | có |
| 11.14 | CMU-LZ tc. 16 | mã chưa có trong từ điển LZW | M3 | có |
| 11.15 | CMU-L tc. 11 | biến đổi toàn ảnh và mã theo khối (giữ sửa 11.17(a) đã duyệt) | M4, M5 | có |

Recitation: trang tiêu đề + 5 bài × (đề, lời giải) = 11 trang. Mọi mục tiêu có ít nhất một bài (BT-DSFA-7).

## 12. Câu hỏi mở cho điều phối viên (kèm phương án đề xuất)

| Mã | Câu hỏi | Phương án đề xuất |
|---|---|---|
| C1 | Mã hệ số: giữ quy ước cũ $(r,s,a)$ kiểu JPEG kèm sai phân DC, hay theo DCT.C của NG? | **Theo DCT.C** (zigzag, loạt số 0 `00`+4 bit, mã số bit 3/4 bit + biên độ): khớp chương trình sinh Hình 11.14 và NG tr. 269–271; JPEG chỉ ở Nhận xét 11.31 (Q9). |
| C2 | Bộ đếm loạt số 0 mang qua ranh giới khối (như DCT.C) hay khép mỗi khối? | **Mang qua** như DCT.C; Ví dụ 11.9 ghi giả thiết khối sau mở bằng hệ số khác 0. |
| C3 | Hình 11.14 đủ 8 hàng làm đổi số của Bài tập 11.1 cũ. | Dùng đủ 8 hàng; số mới ở mục 11.1. |
| C4 | Sai số Ví dụ 11.9: bản cũ $4{,}12$ (so với $F$ đã làm tròn). | Ghi $4{,}18$ (bằng sai số điểm ảnh trước làm tròn, minh họa Mệnh đề 11.24) và $4{,}21$ sau làm tròn. |
| C5 | Zigzag không rút ngắn khối Hình 11.9 (205 so với 199 bit). | Nói thật trong Ví dụ 11.9 (một câu) và đưa vào câu hỏi tự kiểm tra Mục 4; lợi ích zigzag phát biểu theo NG tr. 263. |
| C6 | Hai cải tiến của B2 (nhân ma trận; chọn $q$) thay "sai phân DC + Huffman" của bản cũ. | Giữ đề xuất này: cả hai có giới hạn số, giả mã và chi phí; Huffman đã dạy ở Bài 10. |
| C7 | Bỏ Tình huống 11.4 (Calgary) và Bài tập 11.6, 11.8 cũ. | Bỏ (lý do ở mục 7.2). |
| C8 | ITU-T T.81 không đọc được (trả phí). | Không trích T.81; dùng `jpeg.org`, PDF32000 §7.4.8, NG. |
| C9 | Ví dụ 11.12 (Mục 6) hiện đủ sáu cặp LZ78, lộ lời giải Bài tập 11.13 (recitation). | Giữ (quyết định I.6 cũ); recitation 11.13 đòi vẽ cây và lập luận, không chỉ dãy cặp. |

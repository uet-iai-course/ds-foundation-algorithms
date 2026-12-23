# Nhật ký rà soát Bài 8

## Quy trình của vòng hiện tại

1. **Phân tích nguồn:** xác định MMDS Chương 4, mục 4.1–4.3 làm nguồn chuẩn; slide MMDS Streams 1–2 làm nguồn bố cục; hai bản PDF Stanford CS246 cục bộ làm đối chiếu (`stanford-cs246/16-streams.pdf`, CS246 ngày 26/02/2026, dùng tại phép đếm K01 và đường cong B11 tr.31–32; `stanford-cs246-2017/streams-2.pdf`, Jeffrey D. Ullman, tạo ngày 01/03/2017, dùng tại ví dụ Bloom 11 bit B05 tr.5–8). Các mốc được xác minh từ nội dung và metadata PDF cục bộ; không suy đoán niên khóa.
2. **Kiểm định storyboard:** đối chiếu từng trang với nguồn, thứ tự chu trình, dữ kiện truyền và tổng thời lượng 120+60 phút.
3. **Năm phản biện độc lập:** (i) góc nhìn sinh viên; (ii) chuyên gia giải thuật và khoa học dữ liệu; (iii) độ chính xác toán học và thuật toán; (iv) phản biện học thuật và giảng dạy; (v) kết nối và mạch viết.
4. **Chỉnh sửa tuần tự:** áp dụng từng quyết định vào HTML, outline và storyboard theo bảng phát hiện dưới đây.

## Bảng phát hiện của vòng hiện tại

| Mức độ | Trang | Vấn đề | Bằng chứng | Quyết định |
|---|---|---|---|---|
| nghiêm trọng | K03, K05 | Băm "gần đều" không bảo đảm tỷ lệ $a/b$ | Đặc tả chỉ yêu cầu hàm băm xấp xỉ đều; tỷ lệ $a/b$ chỉ đúng khi mỗi giá trị miền có xác suất đúng $1/b$ | Ghi rõ $h$ phải phân bố đều trên toàn miền $\{0,\ldots,b-1\}$ ở K03, K05, outline và storyboard; giữ điều kiện $h(K)<a$ |
| nghiêm trọng | X01 | Thiếu giả thiết nguồn của đề | Đề Ex.4.2.1 (tr.138) đặt định danh university duy nhất toàn cục; bản nháp bỏ sót | Thêm "định danh university là duy nhất toàn cục" vào X01; ghi rõ đáp án/rubric là lời giải giảng viên suy ra từ đề, không in trong sách |
| trung bình | mọi aside.notes | Internal ID và thời lượng rò rỉ vào ghi chú trình bày | Các notes còn chứa P01, K02/K03, K05, R03, R05–R07, B01, B05, B07, B12, X01 và các mốc phút | Xóa/diễn đạt lại toàn bộ mã nội bộ trong notes; mã chỉ còn trong `data-slide-id` và ba tệp planning; xóa mọi thời lượng phút trong notes, giữ trong planning |
| trung bình | B12 | Câu hỏi kiểm tra mâu thuẫn giả định ví dụ | Câu hỏi ngầm giả sử bit 3 của 118 bằng 1, mâu thuẫn với ví dụ 11 bit ở B05 nơi bit 3 của 118 bằng 0 | Đổi câu hỏi dùng một khóa ngoài $S$ khác với 118; notes nêu rõ lý do |
| trung bình | toàn deck | Khả năng tiếp cận: khóa phóng to và cỡ chữ `.tiny`, `.code` thấp | Viewport cũ đặt `maximum-scale=1,user-scalable=no`; `.tiny` là `0.7em`, `.code` là `0.73em` | Bỏ khóa phóng to; nâng `.tiny` lên `0.75em`, `.code` lên `0.76em`; kiểm lại mọi trang ở hai kích thước |
| nhẹ | B00, B11, Ex.4.3.3 | Dẫn nguồn chưa đồng bộ trang | B00 tr.139–140; B11 Stanford tr.31–32; Ex.4.3.3 tr.142 | Đồng bộ trang nguồn ở HTML, outline, storyboard |
| nhẹ | B05 | Quy ước vị trí bit và mô tả thay thế chưa rõ | Nguồn lấy bit lẻ/chẵn 1-based từ phải; mảng hiển thị 0–10 từ trái | Ghi rõ hai quy ước ở B05, storyboard và thuộc tính `alt` trong HTML |
| nhẹ | R00, B00, R03, R04, R07, B09, X04 | Cầu nối giữa các trang còn mỏng | Các trang chuyển ý chưa nêu rõ dữ kiện truyền | Bổ sung câu nối trong notes và storyboard; giữ tổng thời lượng |

## Hai đề xuất bị loại

1. **Ánh xạ Bloom lệch chỉ số** — bị loại. Nguồn `stanford-cs246-2017/streams-2.pdf` tr.5–8 xác nhận deck đúng: bit lẻ/chẵn lấy 1-based từ phải, mảng hiển thị chỉ số 0–10 từ trái; đây là hai quy ước trình bày khác nhau, không phải lỗi.
2. **$q^k$ là xác suất dương giả chính xác** — bị loại. Trong mảng hữu hạn, trạng thái các bit phụ thuộc nhau và các vị trí truy vấn có thể trùng, nên $q^k$ chỉ là xấp xỉ chuẩn; dạng mũ $(1-e^{-km/n})^k$ là xấp xỉ tiếp theo khi $n$ lớn. Chỉ FPR mảng chia (mảng độc lập) mới chính xác theo $n$ hữu hạn.

## Bài tập và giới hạn nguồn

- X01–X04 lấy trực tiếp từ MMDS Ex.4.2.1 (tr.138) và Ex.4.3.1–4.3.3 (tr.141–142); chỉ dịch, chia bước và thêm sản phẩm/rubric. Đã bỏ các yêu cầu phụ không có trong sách: điều kiện $h(K)<1$ ở X01, so sánh ở X02 và trường hợp $n/m=8$ ở X04.
- Sách không có bài tập hồ chứa trực tiếp; không tự tạo bài. R08 chỉ là câu kiểm tra trong phần giảng.
- Không tạo mã trình diễn hoặc notebook.

## Tài sản

- Sáu SVG trong `img/lec-08/` đều có `role="img"`, `title`, `desc`; nhãn tiếng Việt; không dùng màu làm tín hiệu duy nhất.
- Không dùng ảnh raster, phông chữ mạng hoặc thư viện ngoài kho.

## Quy trình biên tập đã áp dụng

- Tự biên tập theo `no-ai-slop/eval.md`: bỏ lời dẫn rỗng, câu hỏi tu từ, khẩu hiệu, nhận định không có nguồn và nhịp câu lặp máy móc. Đã áp dụng.
- Rà theo nguyên tắc Quill mà **không tạo `quill.json`**: chuỗi mô hình → mẫu theo khóa → hồ chứa → Bloom; thống nhất ký hiệu, thuật ngữ và câu nối. Đã áp dụng.

## Trạng thái kiểm định cuối

- Các lỗi chặn bàn giao và nghiêm trọng của vòng hiện tại (băm gần đều K03/K05; thiếu giả thiết X01) đã được xử lý trong deck, outline và storyboard.
- Hai lượt rà lại độc lập sau chỉnh sửa — độ chính xác toán học/thuật toán và kết nối/mạch viết — đã đọc lại HTML cùng ba tệp planning. Cả hai xác nhận không còn lỗi `chặn bàn giao` hoặc `nghiêm trọng`; các phép tính $1/29$, hồ chứa, ví dụ Bloom 11 bit, $q^k$, $k^*$ và bốn bài tập đều đạt.
- Kiểm tĩnh: 48 trang, 48 mã duy nhất, 48 ghi chú; 7 `<section>` ngoài; 11 tài nguyên cục bộ được tham chiếu và đều tồn tại; không có ảnh raster; không còn mã nội bộ hoặc thời lượng trong ghi chú; `git diff --check` sạch.
- Lệnh bắt buộc `python3 -m reloadserver 8765` không chạy vì môi trường thiếu mô-đun `reloadserver`. Dùng `/tmp/reloadserver.py 8765` làm máy chủ HTTP cục bộ thay thế; bài giảng tải thành công.
- Chromium ở $1280\times720$ và $800\times600$: duyệt đủ 48 trang; không lỗi console, lỗi trang, tài nguyên hỏng, tràn khung, chồng lấn, lỗi KaTeX hoặc chữ dưới 18 px; điều hướng bàn phím lên, xuống, phải đúng. Đã xem bản liên hệ toàn deck và kiểm riêng B05, B10, B11, X01, X03, X04.
- Codex Slides: dự án bền vững `20260827204905-b-i-8-d-ng-d-li-u-m-h-nh-l-y-m-u-v-l-c-skiv` vẫn là bản nháp 0 slide. Tệp HTML cuối đã tải thành material `20260830105531489-g5c4.html`; `open_codex_slides` trả liên kết workspace. Môi trường Codex hiện tại không có công cụ Browser để mở bề mặt này, nên không tuyên bố đã rà trực quan bằng Codex Slides; kiểm RevealJS cục bộ là bằng chứng trực quan cuối.

## Quyết định trước khi soạn ghi chú tự học

- Ba reader độc lập dùng `z-ai/glm-5.3-flash` qua OpenRouter đã hoàn tất kế hoạch, ánh xạ nguồn và bản đồ chủ đề; metadata runtime xác nhận đúng model và provider.
- Giữ 11 chủ đề `L08-N01`–`L08-N11`. MMDS Chương 4 mục 4.1–4.3 làm trục; Stanford 2017 chỉ cung cấp ví dụ Bloom 11 bit; Stanford 2026 đối chiếu chứng minh hồ chứa và đường cong FPR.
- Thêm một cầu nối ngắn về thay đổi ngưỡng lấy mẫu theo MMDS 4.2.4; không mở thành thuật toán mới. Không thêm ví dụ số ngoài nguồn.
- Chốt ranh giới: $q=1-(1-1/n)^{km}$ chính xác dưới $km$ phép băm iid; $q^k$ là xấp xỉ chuẩn cho FPR; dạng mũ cần $n$ lớn. Phép tính trực tiếp cho $(1-e^{-1/4})^2=0{,}048929\ldots$, nên sửa số 0,0493 in trong sách thành 0,0489; dùng khoảng 0,02158 cho $n/m=8,k=6$.
- Dùng $r$ cho số vị trí đã thấy ở hồ chứa để tránh xung đột với $n$ bit Bloom. Không thêm Rejection Sampling, Flajolet–Martin, moment, DGIM, cửa sổ hoặc bài hồ chứa tự dựng.

## Soạn, phản biện và kiểm định ghi chú tự học

- Writer chạy qua OpenRouter với `requested_model=observed_model=deepseek/deepseek-v4-flash-0731`, chỉ được ghi vào cây tạm đã giới hạn. Bản tạo ra được điều phối viên kiểm tra trước khi áp dụng vào kho.
- Đủ năm vai reviewer độc lập bằng `openrouter-mcp-reviewer`; mọi lượt được chấp nhận có `requested_model=observed_model=z-ai/glm-5.3-flash`, `provider=OpenRouter`:
  1. nguồn và truy nguyên;
  2. toán học–thuật toán;
  3. mạch sư phạm;
  4. kết nối, tính liên tục và ký hiệu;
  5. viewer, Markdown và khả năng tiếp cận.
- Reviewer nguồn ba lần đầu không tạo được báo cáo hợp lệ do hết vòng công cụ hoặc lỗi phân tích JSON. Lượt hẹp chỉ đọc bảng tám mệnh đề và bằng chứng trích đã hoàn tất hợp lệ. Góp ý trung bình về số tính lại được xử lý bằng cách ghi rõ $k=6$ và 0,02158 được suy ra từ công thức, không phải số chép từ bài tập. Góp ý nhẹ về chứng minh hồ chứa đã được đối chiếu lại với MMDS Streams 1 tr.18–21.
- Reviewer toán phát hiện số 0,0493 trong sách không khớp công thức. Tính lại cho $(1-e^{-1/4})^2=0{,}048929\ldots$; ghi chú dùng 0,0489 và nêu rõ sai khác với bản in. Các giá trị $p_3\approx0{,}030579$, $p_4\approx0{,}023969$ và $p_6\approx0{,}02158$ đều được tính lại.
- Reviewer sư phạm đề nghị thêm các điểm tự kiểm, nêu biên $r\le s$ và tránh dùng lại một ký hiệu cho hồ chứa và Bloom. Đã bổ sung tự kiểm ở các nút suy luận, dùng $r$ cho số phần tử đã thấy và $\rho=m/n$ cho tỷ số khóa trên bit.
- Reviewer kết nối xác nhận 11 chủ đề `L08-N01`–`L08-N11` tạo thành một tuyến liên tục. Deck được đồng bộ ký hiệu ở cụm hồ chứa và phép tối ưu Bloom. Thứ tự ví dụ–đặc tả của slide và đặc tả–ví dụ của ghi chú được giữ khác nhau có chủ ý theo hai chu trình trình bày trong `AGENTS.md`; không đảo nội dung để tạo đồng nhất hình thức.
- Reviewer viewer không có lỗi chặn hoặc nghiêm trọng. Các khối mã được gắn ngôn ngữ `text`, đường dẫn nguồn dùng HTTPS và mọi SVG được tải qua thẻ ảnh của viewer.
- Hai lượt `recheck` sau chỉnh sửa, một về toán–thuật toán và một về mạch viết, cùng xác nhận không còn lỗi `chặn bàn giao` hoặc `nghiêm trọng`. Các góp ý nhỏ cuối đã được áp dụng: biên $r\le s/r>s$, mô tả rõ hai miền ký hiệu, `tra cứu`, cách viết $1\,000$ và khuôn `exercise`/`solution` thống nhất.

### Biên tập cuối

- `$no-ai-slop`: bỏ nhãn nhấn rỗng, câu dẫn theo quy trình và nhịp kết luận lặp; giữ văn phong trực tiếp, có chủ thể và căn cứ. Tự kiểm theo `no-ai-slop/eval.md` không còn lời quảng bá, câu hỏi tu từ, nhận xét vô căn cứ hoặc chỉ dẫn dành cho người soạn trong nội dung công khai.
- `$quill`: rà lại đồ thị tiên quyết và tính liên tục mà không tạo `quill.json`. Chuỗi khái niệm giữ nguyên: mô hình dòng → sai lệch lấy mẫu từng bộ → lấy mẫu theo khóa → điều chỉnh ngưỡng → hồ chứa → Bloom → định cỡ → chọn cấu trúc → bài tập. Ký hiệu $r,s,n,m,k,\tau,\rho$ nhất quán giữa các phần và đã rà tác động sang deck.

### Bằng chứng kiểm định cuối

- Viewer tại `material-viewer.html?doc=materials/lec-08/lecture-note.md&deck=lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` vượt kiểm tra ở $1280\times720$ và $390\times844$: 48 mục lục khớp 48 heading; 325 biểu thức KaTeX, không lỗi; 6/6 SVG tải được và có văn bản thay thế; 11 khối gập đóng mặc định; 4 khối mã `text`; không lỗi console, lỗi trang, request hỏng hoặc tràn ngang.
- Điều hướng bàn phím mở được liên kết bỏ qua và khối gập. Chế độ in mở toàn bộ khối gập, ẩn mục lục cùng nhóm thao tác; hình không vượt khung. Viewer từ chối cả đường dẫn vượt thư mục và cặp `doc`/`deck` sai số bài.
- Deck được duyệt lại đủ 48 trang ở $1280\times720$ và $800\times600$ sau khi đồng bộ ký hiệu: không lỗi runtime và không trang tràn khung. Kiểm trực quan riêng trang B10 xác nhận $\rho$ cùng công thức hiển thị đúng.
- Mục Bài 8 trên `index.html` có đúng một liên kết ghi chú. Nhấp bằng bàn phím ở màn hình rộng và hẹp mở đúng tài liệu, đúng liên kết deck, đủ 6 hình và không lỗi KaTeX hay tràn ngang.
- `git diff --check` sạch. Không có `.env`, bí mật, thông tin xác thực, tệp tạm hoặc thay đổi ngoài phạm vi Bài 08 trong tập tệp chuẩn bị commit.

## Đồng bộ cuối deck–note — 2026-09-02

Giữ nguyên 48 trang, 48 notes/ID, 7 mạch ngoài, 42 trang giảng + 6 trang bài tập, thời lượng 120+60 phút và 6 SVG. Reader kế hoạch phiên `56486` và reader nguồn phiên `74176` đều dùng đúng `z-ai/glm-5.3-flash` qua OpenRouter; hai reader thống nhất không đổi cấu trúc hay phạm vi.

Writer `deepseek/deepseek-v4-flash-0731` chạy trong dossier tạm hẹp. Phiên `11325` áp dụng một phần sửa ký hiệu rồi chạm giới hạn công cụ; phiên `60882` cập nhật index rồi hết thời gian API khi biên tập notes. Hai phiên không được tính là hoàn tất. Theo ủy quyền của người dùng, Codex chính chỉ áp dụng các delta đã được hai reader phê duyệt và đưa toàn bộ kết quả qua năm reviewer.

### Delta đã áp dụng

- Dùng $r$ cho số vị trí đã xử lý của hồ chứa trong outline, storyboard và `reservoir-trace.svg`; giữ $n$ cho số bit Bloom. Sửa R02/R04 planning thành $r<s$, $r\ge s$ và $j\in\{1,\ldots,r\}$; xác suất biên là $s/r$.
- Chuẩn hóa thẻ index thành “Bloom filter” và nhãn “Ghi chú bài giảng”.
- Biên tập `$no-ai-slop` các notes P01, P02, A03, K01, K06, K07, R00, B00, B01, B05, B09, B11, C01, X00, X02, X05: bỏ đường dẫn nội bộ, nhãn quy trình và siêu bình luận; không đổi dữ kiện hay mệnh đề.
- Rà Quill xác nhận mạch mô hình dòng → lấy mẫu theo khóa → hồ chứa → Bloom filter → lựa chọn → bài tập vẫn liền mạch; không tạo `quill.json`.

### Năm reviewer và hai tái kiểm

- Nguồn `67059`: `GO`; xác nhận $r,s,n,m,k$, ví dụ Bloom 11 bit, $p_3,p_4,k^*$ và bốn bài MMDS.
- Toán–thuật toán `63413`: `GO`; tự tính lại K01, quy nạp hồ chứa, Bloom 11 bit, FPR, tối ưu $k$ và bốn bài.
- Góc nhìn sinh viên `86645`: phát hiện hai dòng R02/R04 còn dùng $n$ và ba đường dẫn nguồn nội bộ trong notes; đã sửa.
- Văn phong `3119`: `GO`; không còn lỗi trung bình. Góp ý nhẹ về các câu “Trang này/Cầu nối” đã được áp dụng rộng hơn trong notes.
- Kỹ thuật `22356`: `GO`; xác nhận 48 ID/notes, 7 section, 6 SVG, HTML/KaTeX và khả năng đọc. Các góp ý đổi ID R03/R02 hoặc thêm nội dung B05 bị bác vì thứ tự là chủ ý và ví dụ đã đủ trong hình/notes.
- Tái kiểm văn phong `1278`: `GO`; xác nhận toàn bộ notes đã sửa tự nhiên, không rò mã nội bộ hay đường dẫn.
- Tái kiểm delta `51649`: `GO`; xác nhận năm thay đổi ký hiệu, SVG, X02 và no-ai-slop trên đúng bản cuối.

Các phiên source/style `65709`, `42264` bị loại vì chạm giới hạn công cụ. Hai phiên tái kiểm `32810`, `40683` bị bác do sai số học: $(1-e^{-3/8})^3=0{,}030579\ldots$; với $585=1001001001_2$, vị trí lẻ 9,7,5,3,1 cho $01001_2=9$ và vị trí chẵn 10,8,6,4,2 cho $10010_2=18\equiv7\pmod{11}$. Kết quả này khớp nguồn và hai reviewer đầy đủ.

### Kiểm định phát hành

- Deck thật: 48 trang, 48 notes, 0 lỗi KaTeX; không tràn, lỗi console, lỗi trang hoặc request hỏng ở 1280×720, 800×600 và 720×900. Điều hướng bàn phím đạt; PDF có 48 trang.
- Viewer thật ở 1280×720 và 390×844: 48 heading, 37 mục lục, 325 công thức KaTeX, 6 SVG, 11 khối gập; không lỗi hay tràn. Bàn phím, in và hai cổng an toàn đường dẫn đều đạt; PDF viewer có 20 trang.
- Index có đúng một liên kết note Bài 08 và mở đúng deck/note.
- Dự án Codex Slides `20260827204905-b-i-8-d-ng-d-li-u-m-h-nh-l-y-m-u-v-l-c-skiv` truy xuất thành công nhưng vẫn draft 0 slide ở checkpoint `clarify`; không tuyên bố đã rà canvas Codex Slides.

## Bổ sung trang tiêu đề mạch 2026-10-14

Căn cứ: `AGENTS.md` mục "Trang tiêu đề mạch" và hai gạch đầu dòng về mạch mở đầu, mạch kết luận trong "Mẫu RevealJS bắt buộc"; yêu cầu người dùng 2026-10-14 bổ sung trang tiêu đề mạch cho các bài đã phát hành theo từng đợt có nhật ký. Đợt 2 gồm Bài 07–15; một tác tử soạn duy nhất ghi tệp (Claude Opus 5.5; loại tác tử và effort do điều phối ghi theo lệnh gọi Agent); không commit.

Trang thêm (6), mỗi trang là `<section>` trong đầu tiên của section ngoài, `class="strand-title"`, `id="mach-N"`. Mã `<tiền tố>00` đã thuộc trang nội dung đầu mạch nên dùng `<tiền tố>T`:

| N | Mã | Tên mạch | Dòng dẫn |
|---:|---|---|---|
| 2 | AT | Mô hình tính toán trên dòng | Muốn xử lý dòng không biết độ dài, phải đặc tả trạng thái hữu hạn cập nhật sau mỗi bộ đến. |
| 3 | KT | Lấy mẫu theo khóa | Muốn ước lượng tỷ lệ truy vấn lặp của mỗi người dùng, phải giữ hoặc bỏ mọi bộ của cùng một khóa. |
| 4 | RT | Lấy mẫu hồ chứa | Muốn giữ đúng một số bộ cố định khi chưa biết độ dài dòng, phải thay ngẫu nhiên theo vị trí. |
| 5 | BT | Lọc thành viên bằng Bloom filter | Muốn loại sớm khóa không thuộc tập cho phép, phải đổi một mảng bit hữu hạn lấy một tỷ lệ dương giả. |
| 6 | CT | Tổng kết và chuyển tiếp | Muốn chọn cấu trúc cho dòng truy vấn, phải đối chiếu đơn vị, bảo đảm và giới hạn của ba cấu trúc. |
| 7 | XT | Bài tập vận dụng | Muốn kiểm cách chọn khóa và định cỡ Bloom filter, phải giải bốn bài của giáo trình với dữ kiện giữ nguyên. |

Dòng dẫn 21–22 âm tiết; từ khóa 4 cụm; ghi chú diễn giả 82–98 âm tiết, viết từ nội dung các trang trong mạch. Số trang 48 → 55. Các trang nội dung đầu mạch (A00, K00, R00, B00, C00, X00) đều có nội dung, không phải trang tiêu đề phần một dòng, và tiêu đề khác tên mạch; giữ nguyên.

Trang Nội dung: bài chưa có trang này; thêm `P03` (`class="agenda-slide"`, `<h2>Nội dung</h2>`, `ol` 1–7) ngay sau trang bìa P00, tên trùng từng chữ với tên mạch; mạch 1 đặt tên "Mở đầu". Mặt trang khoảng 33 âm tiết; notes một câu cho mỗi mạch, nêu quan hệ suy luận. Mã `P03` theo dãy mã P của mạch mở đầu. Quyết định: thêm (0,5 phút lấy từ trang bìa).

Mạch 6 đặt tên "Tổng kết và chuyển tiếp" theo `AGENTS.md`, vì phần C gồm bảng đối chiếu, áp lại vào dòng truy vấn và nguồn, chưa có câu hỏi tự kiểm tra.

Cố ý chưa làm (việc của đợt sau): mạch mở đầu đầy đủ (Tiên quyết và quy ước, Vấn đề trung tâm, câu luận đề trên trang bìa); chuẩn mật độ mặt trang; mạch kết luận theo khuôn mới (bảng tổng kết ba cột, trả lời vấn đề trung tâm, câu hỏi tự kiểm tra, nguồn và tài liệu đọc). Bài 08 còn khối `<style>` riêng và không mang lớp `.course-deck` (có từ trước, ngoài phạm vi). Không sửa CSS, SVG, ghi chú bài giảng, index.

Kiểm tra: section mở/đóng 62/62; 55 `data-slide-id` và 6 `id` duy nhất. Chromium Playwright trên máy chủ cục bộ cổng 8771: ở 1600×900, `#/2` … `#/7` mở đúng trang tiêu đề mạch tương ứng (`id`, số thứ tự khớp); khối tiêu đề nằm trong khung (đáy lớn nhất 709 px trên 900 px), không cuộn ngang; 0 lỗi console, 0 `.katex-error`, không yêu cầu mạng ngoài; trang Nội dung đọc ra đúng tên các mạch. Ở 390×844, RevealJS chuyển sang chế độ cuộn và bỏ qua hash khi nạp; các trang được chụp sau khi cuộn tới phần tử, không tràn ngang. Đã tự xem ảnh. `git diff --check` sạch.

### Sửa sau rà lại đợt 2 (2026-10-14)

Theo báo cáo rà lại đợt 2 (không có phát hiện chặn bàn giao, nghiêm trọng hoặc trung bình), viết lại 6 ghi chú diễn giả của trang tiêu đề mạch: bỏ các câu lấy tài liệu hoặc trang làm chủ ngữ ("Phần này …", "Trang đầu …", "trang tiếp …", "Phần cuối …", "ở phần sau") theo `AGENTS.md` "Tiêu chuẩn trang chiếu và ghi chú diễn giả"; chủ ngữ mới là đối tượng, thuật toán hoặc kết quả; giữ ba ý kế thừa, nhiệm vụ, kết quả giao và độ dài 40–100 âm tiết (no-ai-slop, chế độ Edit). Dòng từ khóa: khoảng trắng trong mỗi cụm và trước dấu "·" đổi thành khoảng trắng không ngắt (`&nbsp;`), nên dấu "·" không đứng đầu dòng và không cụm nào bị tách ở 1600×900; không sửa CSS. Câu "Mỗi nhóm nộp một phiếu…" ở ghi chú XT thay bằng sản phẩm của lời giải: khóa đã chọn, phép tính xác suất và lập luận tối ưu. Từ khóa "Ba sản phẩm" ở AT đổi thành "Mẫu, hồ chứa, bộ lọc". Lý do đặt trang Nội dung P03 ngay sau bìa: bài không có trang mục tiêu đứng ngay sau bìa (P01 là trang tình huống dòng truy vấn, P02 là kết quả học tập), nên theo brief đặt P03 sau P00; sắp lại mạch mở đầu theo thứ tự mục tiêu → Nội dung → vấn đề trung tâm là việc của đợt sau. Kiểm lại: section mở/đóng cân bằng; `#/2` … `#/N` mở đúng trang tiêu đề mạch ở 1600×900; 0 lỗi console, 0 `.katex-error`; `git diff --check` sạch.

## Duyệt từng mạch, sửa ghi chú và gắn index (2026-10-28)

Yêu cầu người dùng (2026-10-28): duyệt lần lượt các trang Bài 08 theo mạch (mạch đã có trang tiêu đề chưa, trang có đạt và phục vụ chủ đề mạch không, trang muốn nói gì, còn vấn đề gì, đề xuất sửa); sửa để tiêu đề ngắn, học thuật, lập luận chặt, khái niệm không đột ngột; rà lại từ góc nhìn sinh viên; giảm chữ; dùng `no-ai-slop`; dùng hình nhắc lại dữ kiện thay cho dẫn chiếu ví dụ ở trang trước; sau mỗi phần sửa ghi chú bài giảng tương ứng, gắn lên `index.html`, commit và push theo mạch.

### Tác tử

Điều phối viên kiêm kiểm soát chất lượng: phiên chính Claude Opus 5.5 (`claude-opus-5-5`), effort `high`. Mọi tác tử con tạo bằng `Agent`, `subagent_type: "general-purpose"`, `model: "opus"`, `effort: "high"` (theo lời gọi công cụ); sửa tiếp bằng `SendMessage` cho cùng tác tử.

| Vai | Ghi tệp | Sản phẩm | Quyết định của điều phối viên |
|---|---|---|---|
| lập kế hoạch, rà deck theo mạch (55 trang, MMDS 4.1–4.3, mật độ, CSS) | không | `audit-deck-08.md` (scratchpad) | chấp nhận; đã tự kiểm khóa Bloom 29 → (7, 2) dương giả và 118 → (3, 5) bị loại trên mảng $10100101010$ |
| bản đồ chủ đề, rà ghi chú theo chuẩn giáo trình | không | `audit-note-08.md` | chấp nhận; đã kiểm `TOPIC_ID_PATTERN = /^[a-z0-9][a-z0-9-]*$/` (mã `L08-N01` không hợp lệ) và liên kết deck `../../lecture-08-…` sai dạng so với Bài 06 |
| biên tập deck | có | diff | xem từng bước |

Quyết định ký hiệu và quy trình chung ghi ở `decisions-08.md` (scratchpad), tóm tắt: hồ chứa là mảng $W$ (thay $S$); $S$, $m$ là tập khóa Bloom; khóa truy vấn $y$; $u$, $d$ cho số giá trị truy vấn xuất hiện một, hai lần (thay $x$ trùng phần tử dòng); $r$ là số phần tử đã đọc; $p_{FP}$ là xác suất dương giả thật, $p(k)$ là dạng mũ; không KaTeX trong tiêu đề; thứ tự mạch 1: P00 → P04 (mới) → P02 → P03 → P01.

### Bước chuẩn bị: chuyển sang CSS dùng chung và mục index

| Mức độ | Vị trí | Vấn đề | Quyết định |
|---|---|---|---|
| nghiêm trọng | `<head>` | khối `<style>` riêng (cỡ chữ `.88em`, `.small`, `.tiny`, lớp `.grid2`, `.card`, `.check`, `.trace`, `.code`) trái quy định chỉ dùng `lecture-style.css` | bỏ; gốc `.reveal.course-deck.lecture-stream`; trang nội dung `example-slide`; lớp chung `ex-grid2`, `ex-card`, `ex-equation`, `ex-table`, `ex-code`, `ex-note`; lớp riêng `stream-*` trong phạm vi `.lecture-stream` |
| nhẹ | CSS | `stream-question`, `stream-accent`, `stream-figure` trùng giá trị `ann-question`, `ann-accent`, `ann-figure` của Bài 07 | phương án A: giữ phạm vi hẹp, không chạm Bài 07; trùng lặp có chủ ý, việc nâng thành lớp chung để lượt sau (cần kiểm lại Bài 02, 03, 07) |
| nhẹ | P00, h1, giả mã, cấu hình | bìa chưa theo `title-slide`; `h1` ở A00, K00, R00, B00, C00, X00; giả mã `div.code`; thiếu khối nạp KaTeX cho cửa sổ ghi chú | theo mẫu Bài 07 |
| — | `index.html` | Bài 8 chưa có mục | thêm thẻ Bài 8 với liên kết deck; ghi chú để "Chưa có" cho tới khi qua kiểm định |

Không đổi chữ: tác tử biên tập so chữ đã bỏ thẻ của 55 trang kể cả ghi chú diễn giả, không trang nào khác. Kiểm của điều phối viên: đọc diff ba tệp; `check08.py` (Playwright Chromium, cổng 8772) 55 trang ở 1600×900 và 390×844: 0 lỗi console/trang, 0 `.katex-error`, 0 yêu cầu mạng ngoài, 0 phần tử vượt khung, không cuộn ngang; chữ thân nhỏ nhất 28 px trong khung 1280×720 (bảng 25 px, `ex-note` 24 px); P01 72 và X01 78 âm tiết vượt trần từ trước, xử lý ở mạch 1 và 7. Ảnh đã tự xem: P00, K01, X04 (1600×900). Bài 02, 03 ở hai khổ: không phần tử khớp `.lecture-stream`, không lỗi. `git diff --check` sạch.

### Mạch 1. Mở đầu

Trang đổi: P00 (câu luận đề), P04 (mới, "Tiên quyết và quy ước"), P02 ("Mục tiêu học tập"), P03 (sau mục tiêu; "Đọc trước:"), P01 ("Vấn đề trung tâm"). Thứ tự P00 → P04 → P02 → P03 → P01; deck 55 → 56 trang. Ghi chú bài giảng: thay phần đầu tệp bằng phần đầu chương theo khuôn (giới thiệu, liên kết deck tương đối, mục tiêu, tiên quyết chín nhóm, bảng ký hiệu 21 dòng, bản đồ chủ đề `lec-08-topic-01`…`17`); sửa chữ ở các mục cũ ($x\to u$, $B\to b$, $S\to W$). Chi tiết từng trang, âm tiết trước → sau ở `storyboard.md`, mục "Lượt duyệt từng mạch (2026-10-28)".

| Tác tử | Vai | Đầu ra | Quyết định |
|---|---|---|---|
| biên tập deck (tiếp tục bằng `SendMessage`) | sửa deck, storyboard, outline | diff | lượt 1: chấp nhận cấu trúc; lượt 2 sau rà lại: chấp nhận |
| người viết ghi chú (mới) | phần đầu chương, storyboard ghi chú, bản đồ chủ đề trong outline | diff | lượt 1: chấp nhận cấu trúc; lượt 2: chấp nhận |
| rà lại độ chính xác (mới) | số, công thức, nguồn, số hiệu dẫn | `recheck-acc-m1.md` | chấp nhận |
| rà lại mạch, sinh viên, `no-ai-slop` Detect (mới) | thứ tự mạch mở đầu, mật độ, giọng, kết nối | `recheck-story-m1.md` | chấp nhận |

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| độ chính xác, mạch | nghiêm trọng | P00, P01, ghi chú P01, P03; ghi chú bài giảng dòng 3 | khẳng định cả ba cấu trúc dùng bộ nhớ cố định, sai với lấy mẫu theo khóa (mẫu tăng theo dòng, MMDS §4.2.4) | sửa | luận đề 20 âm tiết «Băm khóa giữ trọn nhóm, hồ chứa giữ mẫu cỡ cố định, mảng bit loại hầu hết khóa ngoài tập.»; P01 "mẫu có $\approx r/10$ bộ"; ghi chú: trạng thái quyết định cỡ hằng, mẫu tăng theo dòng |
| độ chính xác, mạch | trung bình | P01, P02, mục tiêu 2 của ghi chú | $s/r$ thiếu $r\ge s$; "vị trí" dễ nhầm với ô của $W$ | sửa | "mỗi phần tử đã đọc … $s/r\ (r\ge s)$" |
| mạch | trung bình | P01 | câu trả lời của từng mạch thiếu điều kiện trên mặt trang; cụm tự đặt trước dấu hai chấm; "trạng thái truy vấn cần" gãy câu | sửa | bốn câu trần thuật mang giả thiết (băm đều; số ngẫu nhiên đều, độc lập; băm đều, độc lập); "trạng thái" giải nghĩa ở ghi chú P04 |
| mạch | trung bình | ghi chú P01 | số 6 hàm băm trông như lấy từ sách | sửa | nêu học phần chọn $k=6$ gần $k^*=8\ln2$; MMDS §4.3.1 dùng một hàm, Ví dụ 4.4 hai hàm |
| mạch | trung bình | ghi chú bài giảng, bản đồ chủ đề | gọi chủ đề bằng mã; đoạn "chu trình rút gọn" là thông tin soạn thảo | sửa | dùng tên và số mục; đoạn soạn thảo chuyển vào storyboard |
| mạch | trung bình | ghi chú bài giảng, mục tiêu và bản đồ | số mục dẫn chiếu chưa khớp thân bài cũ | tồn đọng có chủ đích | **điều kiện chặn công bố ghi chú**: kiểm lại mọi dẫn chiếu mục khi viết xong mạch 7 |
| mạch | trung bình | AT | lời dẫn "trạng thái hữu hạn", cụm khóa "Hợp đồng" | để sau | mạch 2 |
| độ chính xác, mạch | nhẹ (17 mục) | P04, P02, ghi chú P00, P02, P03; ghi chú bài giảng | độc lập chỉ cho hai biến cố; Định lý 06.7 ba bước; miền $\tau$; ba/bốn điều kiện không âm giả; Bài 02 chưa có ghi chú; quan hệ $x_i$ và bộ $t$; "Bài 9"; thuật ngữ Anh của hồ chứa; bảng thuật ngữ trong outline | sửa | theo bảng xử lý của hai tác tử; B06 dùng $x\in S$ cho khóa truy vấn để mạch 5 |

Ngoại lệ mật độ: P01 72 âm tiết, xếp loại trang đối chiếu (trần 80), lý do ở storyboard (bốn câu trả lời có điều kiện, số MMDS). Phần đầu chương của ghi chú 2 890 âm tiết (Bài 06: 2 466): bảng ký hiệu 21 dòng và tiên quyết cho Mục 4 (Bernoulli, tiêu chuẩn lõm chặt, cực tiểu theo dấu đạo hàm).

Kiểm của điều phối viên: đọc diff deck, ghi chú, outline, storyboard; đọc lại câu mở ghi chú sau sửa; `check08.py` toàn deck 56 trang ở 1600×900 và 390×844: 0 lỗi console/trang, 0 `.katex-error`, 0 yêu cầu mạng ngoài, 0 vượt khung, không cuộn ngang; mạch 1: P00 51, P04 57, P02 56, P03 39, P01 72 âm tiết; dòng dài nhất 20. Ảnh đã tự xem: P01, P03, P04 (1600×900). Trình xem ghi chú ở 1440×900, 390×844, in: 0 `.katex-error`, không lỗi trình xem, không cuộn ngang trang, liên kết deck tải được; lỗi CSP do máy chủ phát triển chèn script nội tuyến được loại; một cảnh báo KaTeX `\text{bị thay}` ở mục hồ chứa cũ, xử lý ở mạch 4. Ảnh đã tự xem: bảng ký hiệu (1440×900). `git diff --check` sạch.

### Mạch 2. Mô hình tính toán trên dòng

Trang đổi: AT (lời dẫn bỏ "trạng thái hữu hạn", cụm khóa), A05 (mới, "Ví dụ: ba truy vấn trên dòng cảm biến"), A00 (gộp A01; hình mới), A02 ("Chi phí: thuật toán dòng", bảng ba truy vấn), A06 (mới, "Bài tập: trạng thái của phương sai"); bỏ A01, A03; A04 (bảng giữ/bỏ theo người dùng) chuyển sang mạch 3 thành K01B, sau K01. Deck 56 trang. Hình mới `mo-hinh-dong.svg` (vẽ lại MMDS Hình 4.1; dòng viết "5, 3, 0, 4, 7, 2, 5, 1" với nhãn "$x_1=1$ đến trước"; kho lưu trữ nét đứt) và `bang-theo-nguoi-dung.svg`; xóa `stream-model.svg` (không còn trang nào dùng; mũi tên kết quả đi vào ô truy vấn, sai so với MMDS). CSS: thêm `.stream-tall` trong khối `.lecture-stream`. Ghi chú bài giảng: viết lại Mục 1 (1.1–1.6; Định nghĩa 08.1, Thuật toán 08.2, Định nghĩa 08.3, Nhận xét 08.4–08.5, Ví dụ 08.1–08.2, Bài tập 08.1), 2 823 âm tiết; phần bảng giữ/bỏ để dành cho Mục 2.

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| độ chính xác, mạch (điều phối viên phát hiện cùng lúc) | trung bình | A00, `mo-hinh-dong.svg`, ghi chú §1.2 | mũi tên thời gian chỉ sang trái (quy ước MMDS) nên theo hình $x_1=5$, ngược $x_1=1$ của A05 và vết $M$, $T$ | sửa | viết ngược dòng trên hình, nhãn "$x_1=1$ đến trước", sửa desc, alt, ghi chú |
| mạch | trung bình | A04 | phương án lấy mẫu theo người dùng xuất hiện trước lý do (sai lệch của lấy mẫu từng bộ, MMDS §4.2.1) | sửa | chuyển thành K01B sau K01 (đúng vai "phương pháp trước" của cụm thuật toán mạch 3); mạch 2 kết bằng A06 do học phần dựng: trạng thái $r,\sum x_i,\sum x_i^2$, $\sigma_8^2=129/8-(27/8)^2=4{,}734375$ (điều phối viên tự kiểm, và kiểm trực tiếp $37{,}875/8$) |
| mạch | trung bình | A02 | cột "Giá trị lớn nhất" dễ hiểu là mức tối đa; chỉ một truy vấn | sửa | bảng ba truy vấn: 1 từ/1 so sánh; 2 từ/2 phép cộng; $24+3$ từ/4 phép (bộ đệm vòng) |
| mạch | trung bình | A00 | truy vấn thường trực/tức thời chưa giải nghĩa | sửa | "(chạy liên tục)", "(hỏi một lần)" trên dòng Đầu ra |
| mạch | trung bình | toàn mạch, ghi chú | "truy vấn" hai nghĩa | sửa | ghi chú §1 nêu hai nghĩa; dữ liệu gọi "truy vấn tìm kiếm"; mặt trang mạch 3 xử lý ở lượt sau |
| mạch | trung bình | ghi chú KT | còn "Hợp đồng", "trạng thái hữu hạn"; chưa nhận đầu ra mạch 2 | sửa | viết lại; lời dẫn KT để mạch 3 |
| độ chính xác, mạch | trung bình | ghi chú §1 | Nhận xét 08.4 lấy cửa sổ 24 số làm phản ví dụ cho bộ nhớ không đổi theo $r$; Nhận xét 08.5 nói hồ chứa dùng băm; Thuật toán 08.2 thiếu trường hợp biên | sửa | phản ví dụ "chép cả dòng"; Mục 3 lấy ngẫu nhiên từ số rút; $r=0$ trả $-\infty$ |
| độ chính xác | nhẹ | A05, ghi chú | quy mô 10 số/giây, 3,5 TB thuộc cảm biến độ cao mặt biển (§4.1.2), không phải cảm biến nhiệt độ | sửa | tiêu đề "dòng cảm biến"; câu quy mô nêu đúng loại cảm biến |
| độ chính xác | nhẹ | A02, ghi chú | trạng thái cửa sổ đếm thiếu | sửa | tổng chạy, vị trí ghi, số đếm $\min(r,24)$ |
| độ chính xác | nhẹ | K01B | số rút của An (0) khác $h(\text{An})=1$ ở K02 | để sau | mạch 3 |
| mạch | nhẹ (11 mục khác) | AT, A00, A02, outline, storyboard, ghi chú §1 | thuật ngữ Anh, thứ tự câu, meta description, chủ ngữ là bộ trang chiếu, "từ máy" chưa giải nghĩa | sửa | theo bảng xử lý của hai tác tử |

Thời lượng tạm 121,5 phút (K01B mang 2,5 phút sang mạch 3), cân lại ở mạch 3. Ghi chú diễn giả A05, A00 đúng 150 âm tiết (trần).

Kiểm của điều phối viên: đọc diff deck, SVG, ghi chú, planning; `check08.py` toàn deck 56 trang ở 1600×900 và 390×844: 0 lỗi console/trang, 0 `.katex-error`, 0 yêu cầu mạng ngoài, 0 vượt khung, không cuộn ngang; mạch 2: AT 37, A05 59, A00 57, A02 58 (trần 80), A06 28 âm tiết; dòng dài nhất 19. Ảnh đã tự xem: A05, A00 (trước và sau sửa hình), A02, A04/K01B (1600×900). Trình xem ghi chú ở ba khổ: 0 `.katex-error`, không lỗi trình xem, không cuộn ngang trang. Hình trong trình xem kế thừa `min-width: 900px` của CSS trình xem nên cuộn ngang trong khung riêng ở 1440 và 390 (có ở mọi bài, không thuộc phạm vi lượt này). `git diff --check` sạch.

### Mạch 3. Lấy mẫu theo khóa

Trang đổi: KT (lời dẫn ≤ 20 âm tiết/dòng; ghi chú nhận đầu ra mạch 2), K01 ("Ví dụ: ba bộ truy vấn của An", tính tay $1/100$, $18/100$, $1/19$), K09 (mới, "Sai lệch của mẫu từng bộ", $d/(10u+19d)$), K01B (bảng giữ/bỏ chuyển từ mạch 2), K02 ("Hàm băm thay bảng nhãn", hình mới), K04 ("Thuật toán: lấy mẫu theo khóa", gộp đặc tả K03), K05 ("Tính đúng: …"), K06 ("Chọn khóa lấy mẫu"), K07 ("Chi phí: …"), K08 ("Ngưỡng băm và khóa nhiều bộ"); bỏ K00, K03; ghi chú A06 thêm câu nối. Deck 55 trang. Hình: `bam-theo-nguoi-dung.svg` (mới), `bang-theo-nguoi-dung.svg` vẽ lại; xóa `key-sampling.svg` (tỷ lệ 30%, không còn trang nào dùng). Tỷ lệ $1/10$ ($b=10$, $a=1$) thống nhất trong cả mạch theo quyết định của điều phối viên; ví dụ 30% của slide MMDS Streams 1 chỉ nhắc trong ghi chú. Ghi chú bài giảng: ba mục cũ 2–4 thay bằng "## 2. Lấy mẫu theo khóa" (2.1–2.5; Mệnh đề 08.6, Nhận xét 08.7, Định nghĩa 08.8, Thuật toán 08.9, Mệnh đề 08.10, Nhận xét 08.11, Hệ quả 08.12, Thuật toán 08.13, Mệnh đề 08.14; Ví dụ 08.3–08.7; Bài tập 08.2–08.3), 4 627 âm tiết.

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| độ chính xác, mạch | nghiêm trọng | K01 ↔ K01B, K02, hai SVG, ghi chú K01B, K02, K05; Ví dụ 08.4, 08.5, 08.7 | dữ kiện An đổi giữa các trang: K01 ba bộ, các trang sau hai bộ "đồ thị" ("băm" thuộc Bình), nên "tỷ lệ lặp của An trên mẫu là $1/2$" sai (thực là 1) | sửa | một dòng năm bộ dùng chung: (An, "đồ thị"), (Bình, "lọc"), (An, "băm"), (An, "đồ thị"), (Chi, "lọc"); vẽ lại hai hình; tính lại Ví dụ 08.4 (bảng 3 hàng), 08.5 (3, 4, 5 bộ), 08.7 (điều phối viên tự chạy lại: $r=4$ xóa Bình, $\tau=6$; $r=5$ xóa Chi, $\tau=3$) |
| độ chính xác | trung bình | ghi chú, Thuật toán 08.13 | chi phí bỏ sót tới $b$ lần giảm $\tau$ qua giá trị trống khi $b$ rất lớn | sửa | bước dọn dạng nhảy theo MMDS §4.2.4 (chỉ mục theo giá trị băm, $\tau\gets v-1$); kiểm lại bất biến Mệnh đề 08.14 |
| mạch | trung bình | K01, K09 | "tỷ lệ lặp" chưa định nghĩa; mẫu số thiếu bước; lý do $1/29\ne1/19$ chỉ ở ghi chú | sửa | "1 trong 2 truy vấn được gõ lại"; mẫu số $u/10+d/100+18d/100$; một dòng lý do |
| mạch | trung bình | K04, KT | $a$, $b$ chưa có tên; "phát vào dòng mẫu" dịch sát chữ | sửa | "số ngăn $b$", "ngưỡng $a$", "đưa $t$ vào mẫu" |
| độ chính xác, mạch | trung bình / nhẹ | ghi chú K06; ghi chú bài giảng sau Mệnh đề 08.10 | giả thiết "đều theo từng khóa" chỉ cho xác suất biên, ngầm dùng độc lập giữa các khóa | sửa | nêu giả thiết thêm; phản ví dụ họ hàm hằng; "hàm luôn trả 0" thêm $1\le a<b$ |
| mạch | trung bình | A06 → KT | thiếu câu nối | sửa | câu cuối ghi chú A06 |
| mạch | trung bình | K04 | giả mã lệch dấu tiếng Việt trên ảnh chụp | không sửa | do phông monospace của máy chụp headless; mã nguồn NFC; Bài 07 cùng hiện tượng |
| độ chính xác | nhẹ | mở Mục 2, kết Mục 1 | "mọi thống kê trên mọi phần tử có trạng thái cỡ hằng" khái quát quá mức | sửa | "một số thống kê, như giá trị lớn nhất, trung bình và phương sai" |
| mạch | nhẹ (12 mục) | K02, K06, K07, K08, K09, ghi chú | 1,6 GB chưa thuyết phục; dòng nguồn trên mặt trang K07; nhãn Câu hỏi trước dữ kiện ở K08; tên cột K09 | sửa | theo bảng xử lý của tác tử biên tập; "thời gian"/"thời điểm" trong bộ (người dùng, truy vấn, …): deck giữ "thời gian" (khớp "time" của MMDS), ghi chú đồng bộ ở lượt sau |
| mạch | nhẹ | RT | "xác suất biên" đột ngột | để sau | mạch 4 |

Thời lượng tạm 117 phút (mạch 3: 24 phút); 3 phút còn lại phân ở mạch 4–5.

Kiểm của điều phối viên: đọc diff deck, SVG, ghi chú, planning; tự kiểm công thức $dp/(u+(2-p)d)$ với $p=1/10$ cho $d/(10u+19d)$; `check08.py` toàn deck 55 trang ở 1600×900 và 390×844: 0 lỗi console/trang, 0 `.katex-error`, 0 yêu cầu mạng ngoài, 0 vượt khung, không cuộn ngang; mạch 3 cao nhất K01B 58, K01 56, K06 55 âm tiết; dòng dài nhất 20. Ảnh đã tự xem: K01, K02 (trước sửa), K01B (sau sửa). Trình xem ghi chú ở ba khổ: 0 `.katex-error`, không lỗi trình xem, không cuộn ngang trang. `git diff --check` sạch.

### Mạch 4. Lấy mẫu hồ chứa

Trang đổi: RT (lời dẫn không KaTeX, bỏ "xác suất biên"), R00 ("Mẫu cỡ cố định", ví dụ $s=2$ của slide MMDS Streams 1 tr.18), R01 ("Ý tưởng lấy mẫu hồ chứa", so với mẫu theo khóa), R03 ("Ví dụ: vết chạy hồ chứa hai ô"), R04 ("Thuật toán: …", gộp đặc tả R02; giả mã dùng $W$, khởi tạo $r$), R05 ("Tính đúng: …"), R06, R07 ("Chứng minh: xác suất có mặt, phần tử mới/cũ"; giả thiết quy nạp và tính độc lập của $j$ hiện trên mặt trang), R08 ("Chi phí: …"), R09 (mới, "Hồ chứa và mẫu theo khóa" + câu hỏi An 10 bộ); bỏ R02. Deck 55 trang. Hình mới `reservoir-mini.svg`, `reservoir-step.svg`; `reservoir-trace.svg` nâng cỡ chữ. CSS: biến `--r-code-font` trong khối `.lecture-stream` (Consolas, "SF Mono", "Liberation Mono", "Noto Mono", "Courier New", monospace) vì `monospace` phân giải thành DejaVu Sans Mono làm tách dấu tiếng Việt trong giả mã. Ghi chú bài giảng: "## 5." cũ thay bằng "## 3. Lấy mẫu hồ chứa" (Định nghĩa 08.15, Thuật toán 08.16, Định lý 08.17, Mệnh đề 08.18 mọi tập con đồng khả năng (bổ sung), Mệnh đề 08.19, Nhận xét 08.20–08.21, Ví dụ 08.8–08.10, Bài tập 08.4), 3 291 âm tiết; hết cảnh báo KaTeX `\text{bị thay}`; ghi chú đồng bộ "thời gian" trong bộ (người dùng, truy vấn, thời gian).

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| mạch | trung bình | K04, R04, B04 | giả mã tách dấu tiếng Việt (phông DejaVu Sans Mono) | sửa | ngăn xếp phông có tiếng Việt trong phạm vi `.lecture-stream`; tác tử rà đã thử bằng Playwright; điều phối viên xem ảnh R04 sau sửa. Bài 07 còn lỗi, đề xuất nâng thành lớp chung ở lượt sau |
| mạch | trung bình | R00, R03, ghi chú | tên phần tử a, x, c, y, z in nghiêng KaTeX, trùng $a$, $x_i$, $y$ | sửa | chữ đứng |
| mạch | trung bình | R01 | so sánh với mẫu theo khóa sai (mẫu theo khóa không rút số mới mỗi quyết định) | sửa | giống ở quy tắc ngưỡng $j\le s$ / $h(K)<a$; khác ở rút lại mỗi vị trí và có thể thay |
| mạch | trung bình | R04, R05, R07, R08, ghi chú | "độc lập với lịch sử" mơ hồ | sửa | "độc lập với các lần rút trước (và với nội dung $W$)" |
| mạch | trung bình | R08, Mệnh đề 08.19 | "mô hình RAM" lệch mô hình đếm của các mạch trước | sửa | đếm phép toán mỗi phần tử, rút một số đều tính 1 phép, bộ nhớ bằng từ máy |
| mạch | trung bình | `reservoir-step.svg`, R07 | chú thích $4/5$ thiếu điều kiện; R07 chật | sửa | "khi $x_i$ đang ở ô 1"; R07 bỏ hình (trùng R06), thêm dòng ví dụ $\frac24\cdot\frac45=\frac25$ |
| độ chính xác | nhẹ | Nhận xét 08.20 | "lệch như Mục 2.1" sai vì hồ chứa không giữ vị trí độc lập | sửa | dẫn tỷ số $\frac{dp_2}{up+2dp-dp_2}$ với $p_2=\frac{s(s-1)}{r(r-1)}$; bằng $d/(u+d)$ khi và chỉ khi $p_2=p$; lệch xuống khi $s<r$ (điều phối viên tự kiểm) |
| độ chính xác | nhẹ | ghi chú R07 | mô tả sai phép tính của slide MMDS tr.21 | sửa | $(1-\frac{s}{r+1})+\frac{s}{r+1}\cdot\frac{s-1}{s}=\frac{r}{r+1}$ |
| mạch, độ chính xác | nhẹ (9 mục) | R00, R06, R09, `reservoir-mini.svg`, Mệnh đề 08.18 | "khi được giữ"; dòng ví dụ R06; R09 7 dòng → 6; desc hình; biến $y$ trùng khóa truy vấn Bloom → $\ell$ | sửa | — |
| mạch | trung bình | BT | lời dẫn dùng "hữu hạn", "dương giả" chưa định nghĩa | để sau | mạch 5 |

Tác tử độ chính xác tự kiểm vết chạy, $2/3$, $2/4$, $2/5$, bước quy nạp, Mệnh đề 08.18 (liệt kê 12 kết cục với $r=4$, $s=2$), phản ví dụ phụ thuộc ($1/6$), số lần ghi kỳ vọng ($920{,}53$; cận $1\,020{,}04$ và $1\,021{,}03$), $\binom{990}{90}/\binom{1000}{100}\approx6{,}6\cdot10^{-11}$; không có phát hiện từ mức trung bình trở lên. Điều phối viên tự kiểm $100(H_{10^6}-H_{100})\approx920{,}53$.

Thời lượng tạm 116 phút (mạch 4: 25 phút); mạch 5–6 nhận phần còn lại.

Kiểm của điều phối viên: đọc diff deck, CSS, SVG, ghi chú, planning; `check08.py` toàn deck 55 trang ở 1600×900 và 390×844: 0 lỗi console/trang, 0 `.katex-error`, 0 yêu cầu mạng ngoài, 0 vượt khung, không cuộn ngang; mạch 4 cao nhất R00, R01, R05 58 âm tiết; R09 6 dòng. Ảnh đã tự xem: R04 (trước và sau đổi phông), R07 (trước sửa). Tác tử biên tập mở Bài 02, 03 ở hai khổ sau khi đổi CSS: không phần tử khớp `.lecture-stream`, không lỗi. Trình xem ghi chú ở ba khổ: 0 `.katex-error`, không lỗi trình xem, không cảnh báo KaTeX. `git diff --check` sạch.

### Mạch 5. Lọc thành viên bằng Bloom filter

Trang đổi: BT (lời dẫn bỏ "hữu hạn", "dương giả" chưa định nghĩa, cấu trúc "đổi A lấy B"), B00 ("Lọc theo danh sách cho phép", ≥ 20 GB so với 1 GB), B02 ("Ý tưởng Bloom filter", so với mạch 3, nhận xét bit 0), B05 ("Ví dụ: Bloom filter 11 bit, thêm ba khóa", tính tay 159), B05B (mới, "…, kiểm tra hai khóa": 118 bị loại, 29 dương giả), B01 ("Đặc tả Bloom filter", Định nghĩa dương giả/âm giả ngay sau ví dụ), B03, B04 ("Thuật toán: xây Bloom filter / kiểm tra thành viên"), B06 ("Tính đúng: không có âm giả", hai giả thiết, chứng minh trên mặt trang), B07 ("Xác suất một bit bằng 1", mô hình phi tiêu, $k=1$: 0,1175), B08 ("Xác suất dương giả"), B09 ("Ảnh hưởng của số hàm băm", câu hỏi $p(k)\to1$ thay Bài tập 4.3.2 của phần thực hành), B10 ("Số hàm băm tối ưu", "Ý nghĩa:" $q=1/2$; chứng minh đầy đủ ở ghi chú bài giảng và bài tập 4.3.3), B11 ("Ví dụ: tám bit mỗi khóa"), B12 ("Chi phí: Bloom filter", câu hỏi $2\cdot10^9$ địa chỉ: $p(6)\approx0{,}2198$, chọn $k=3$). Deck 56 trang. Hình mới `bloom-11bit-them.svg`, `bloom-11bit-mini.svg`; sửa `bloom-pipeline.svg` (đường nhánh loại thiếu `fill="none"` tô đen che chữ — lỗi có từ trước; nét đứt cho nhánh loại) và `fpr-curve.svg` (vạch $k^*\approx5{,}545$, chữ 26); xóa `bloom-11bit.svg` (không còn dùng). Ghi chú bài giảng: các mục cũ 6–9 thay bằng "## 4. Lọc thành viên bằng Bloom filter" (4.1–4.7; Định nghĩa 08.22, Thuật toán 08.23–08.24, Định lý 08.25, Bổ đề 08.26, Mệnh đề 08.27, Định lý 08.28 chứng minh đủ bước xét dấu bằng tính lõm chặt và phản đối xứng, Hệ quả 08.29, Nhận xét 08.30–08.31, Ví dụ 08.11–08.16, Bài tập 08.5), 4 337 âm tiết; ký hiệu giá trị băm ở Mục 2 đổi $v\to c$ để $v$ chỉ khóa chèn.

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| độ chính xác, mạch, người viết ghi chú | trung bình | B08 mặt trang và ghi chú | lý do của xấp xỉ $q^k$ sai: "$k$ vị trí có thể trùng" (vị trí trùng đã được tính đúng trong $(X/n)^k$) và "bit phụ thuộc ⇒ ≥" sai chiều | sửa | "Xấp xỉ thứ nhất: $p_{FP}=\mathbb E[(X/n)^k]\ge q^k$" (Jensen); "Xấp xỉ thứ hai: … $p(k)\le q^k$"; khớp Mệnh đề 08.27 |
| mạch | trung bình | B05B | chú thích hình không khớp nét vẽ; cột Bit của 118 trái phép dừng sớm | sửa | chú thích theo nét; "0 (dừng)" |
| mạch | trung bình | B10 | dòng Chứng minh thiếu bước xét dấu | sửa | điểm dừng duy nhất, âm trước dương sau $k^*$ |
| mạch | trung bình | ghi chú bài giảng, Định lý 08.28 | thiếu câu nêu hướng trước khi đổi biến | sửa | câu hướng đi + kiểm số $\lambda'(5)<0<\lambda'(6)$ với $n/m=8$ |
| độ chính xác | nhẹ | ghi chú bài giảng (~1034) | lý do các bit phụ thuộc chưa đúng | sửa | $\Pr[B[c]=B[c']=0]=(1-2/n)^{km}<(1-1/n)^{2km}$: tương quan âm; Mệnh đề 08.27 không cần độc lập. Báo cáo rà lại viết bất đẳng thức ngược chiều; người viết ghi chú và điều phối viên kiểm: $1-2/n<(1-1/n)^2$ |
| độ chính xác | nhẹ | ghi chú B11, Ví dụ 08.16 | 0,0235 của slide MMDS Streams 2 tr.14 | sửa | slide viết sai công thức $(1-e^{-1/6})^2$; đúng $(1-e^{-6/8})^6=0{,}0216$; slide CS246 2026 tr.32–33 đã sửa |
| độ chính xác, mạch | nhẹ (9 mục) | B07, B10 ghi chú, B12, B01, B09, B11, `bloom-pipeline.svg`, Ví dụ 08.14 | $B[\ell]\to B[c]$; $x=k\rho\to z$; B12 61 → 45 âm tiết; Đầu ra nêu mảng $B$; hai thẻ B09 chỉ phân biệt bằng màu → "giúp"/"hại"; "mảng đầy gấp đôi" | sửa | — |
| mạch | nhẹ | CT | lời dẫn 22 âm tiết | để sau | mạch 6 |

Sự cố trong lượt viết Mục 4: người viết ghi chú dùng một regex đổi ký hiệu qua ranh giới `$…$` làm hỏng chữ ở Mục 2 trong bản làm việc chưa commit, rồi khôi phục tệp về HEAD bằng `git checkout` (chỉ mất phần sửa của chính nó) và làm lại bằng thay thế chính xác từng dòng; điều phối viên đã yêu cầu không dùng regex qua `$…$` và không dùng `git checkout` lên tệp ở các lượt sau. Diff cuối chỉ chạm các dòng dự định.

Tác tử độ chính xác tự kiểm: mảng 11 bit (khớp Ullman 2017 tr.6), khóa 29, bảng $p(k)$ với $k=1..10$, $k^*$, liệt kê $11^6$ kết cục ($q=0{,}435526$, $p_{FP}=0{,}195081$), chứng minh Định lý 08.28. Điều phối viên tự kiểm $1-e^{-1/8}$, $(1-e^{-1/4})^2$, $p(5)$, $p(6)$, $2^{-5{,}545}$, $p(2)$ và $p(3)$ với $n/m=4$, $(1-e^{-6/11})^2\approx0{,}1768$.

Thời lượng: mạch 5 40,5 phút; tổng tạm 113 phút với mạch 6 cũ (5 phút); mạch 6 cần khoảng 12 phút.

Kiểm của điều phối viên: đọc diff deck, SVG, ghi chú, planning; `check08.py` toàn deck 56 trang ở 1600×900 và 390×844: 0 lỗi console/trang, 0 `.katex-error`, 0 yêu cầu mạng ngoài, 0 vượt khung, không cuộn ngang; mạch 5 cao nhất B01 55, B06 53 âm tiết; dòng dài nhất 19. Ảnh đã tự xem: B05, B05B (1600×900). Trình xem ghi chú ở ba khổ: 0 `.katex-error`, không lỗi trình xem, không cảnh báo KaTeX. `git diff --check` sạch.

### Mạch 6. Tổng kết và chuyển tiếp

Trang đổi: CT (lời dẫn ≤ 20 âm tiết/dòng), C00 ("Kết quả và giả thiết không được bỏ", bảng ba cột theo mẫu), C03 (mới, "Thuật toán, bảo đảm và chi phí", bảng bốn cột), C01 ("Câu trả lời cho vấn đề trung tâm", có điều kiện và số của tình huống mở đầu), C04, C05 (mới, "Câu hỏi tự kiểm tra, câu 1–2 / 3–4", mở bằng "Câu hỏi: trả lời và nêu kết quả đã dùng."; câu 1 → mục tiêu 1, câu 2 → mục tiêu 2 kể cả giả thiết dùng ở bước quy nạp, câu 3–4 → mục tiêu 3), C02 ("Nguồn và tài liệu đọc": MMDS 2020 ấn bản 3 §§4.1–4.3 tr.131–142 và §4.5.5 tr.148–150, slide MMDS, CS246 2026, Ullman 2017, ghi công http://www.mmds.org, liên kết trình xem ghi chú, dòng nối Bài 09 có liên kết deck); ghi chú R00, R01, R04, R05, R07, R08 thêm nguồn MMDS §4.5.5; K01 "tỷ lệ truy vấn tìm kiếm lặp". Deck 59 trang; phần giảng 120 phút (6,5 + 12 + 24 + 25 + 40,5 + 12). Ghi chú bài giảng: "## 10." cũ thay bằng "## 5. Chọn cấu trúc theo câu hỏi" (bảng 9 kết quả, bảng 5 thuật toán, trả lời vấn đề trung tâm, Ví dụ 08.17), "## Tình huống áp dụng và ứng dụng" (Tình huống 08.1–08.3, 08.3 vi phạm giả thiết: xóa địa chỉ bằng đặt bit 0; liên kết Bài 09 Mục 2, Mục 5), "## Tóm tắt chương" (8 câu tường thuật, kết quả theo mục, công thức và thuật toán cần nhớ, giả thiết hay bị quên); mọi dẫn chiếu "Mục k" đã khớp thân bài (điều kiện chặn công bố ghi ở mạch 1 đã gỡ cho phần đã viết). Cả chương 22 062 âm tiết (còn chứa "## 11." và "Tóm tắt nguồn" cũ, xử lý ở mạch 7).

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| độ chính xác | trung bình | ghi chú C02 | "sách không trình bày thuật toán [hồ chứa]" sai: MMDS §4.5.5 tr.148–149 có kỹ thuật chọn vị trí với xác suất $s/n$ và quy nạp; hộp tr.150 nối với lấy mẫu theo khóa | sửa | điều phối viên đối chiếu pdftotext (dòng 829–899 của bản văn bản chương 4); thêm §4.5.5 vào C02 (mặt trang và ghi chú), ghi chú mạch 4 và Mục 3 của ghi chú bài giảng; "không có bài tập hồ chứa" giữ (bài tập §4.5.6 chỉ về mômen) |
| độ chính xác | trung bình | ghi chú bài giảng, Tình huống 08.1 | dùng Mệnh đề 08.10(b) cho ngưỡng giảm dần như thể chính xác | sửa | gần đúng khi mỗi khóa rất nhỏ so với $G$; trường hợp cực đoan khóa có hơn $G$ bộ luôn bị loại (điều phối viên kiểm lập luận) |
| độ chính xác, mạch | trung bình / nhẹ | C01 | "$1/29$" thiếu điều kiện; hồ chứa thiếu $r\ge s$; "băm đều" gắn cả vào không âm giả | sửa | "cho An $1/29$"; "$r\ge s$"; tách câu không âm giả (chỉ cần mảng chỉ được đọc, cùng hàm băm) với câu khoảng 2% (cần băm đều, độc lập) |
| độ chính xác, mạch | nhẹ (8 mục) | C00, C04, K01, tóm tắt chương, Tình huống 08.3 | hàng dương giả thiếu $y\notin S$; C04 câu 2 chưa kiểm phần quy nạp; "truy vấn" hai nghĩa ở K01; khẳng định mới về tập trung quanh $a/b$ ở tóm tắt; Tình huống 08.3 chép lời giải Bài tập 08.5 | sửa | — |
| mạch | nhẹ | C02 | liên kết tới deck Bài 09 khi Bài 09 chưa có trên index | giữ | CLAUDE.md cho phép dòng nối khi `sources/source.md` hỗ trợ (dòng 401, 423, 443); tệp tồn tại, HTTP 200 |
| mạch | nhẹ | ghi chú bài giảng | nhãn "Dẫn ngược lý thuyết" ngoài khuôn | giữ | AGENTS.md §"Ứng dụng ngược về lý thuyết"; ghi chú Bài 06 dùng cùng nhãn |

Ngoại lệ mật độ (trần 80): C00 74 và C03 61 (bảng tổng kết), C01 76 (trang đối chiếu, như P01); lý do ở storyboard. Tác tử mạch rà thêm toàn deck 59 trang từ góc nhìn sinh viên: lập luận giữa các mạch liền, lỗi các lượt 1–5 đã sửa; còn lại ở mạch 7 ("Sản phẩm:", $p_3$, $p_4$, X01 78 âm tiết).

Kiểm của điều phối viên: đọc diff deck, ghi chú, planning; tự kiểm $16\ln2\approx11{,}09$, $2^{-11{,}09}\approx4{,}6\cdot10^{-4}=0{,}0214^2$; `check08.py` toàn deck 59 trang ở 1600×900 và 390×844: 0 lỗi console/trang, 0 `.katex-error`, 0 yêu cầu mạng ngoài, 0 vượt khung, không cuộn ngang; liên kết trình xem ghi chú và deck Bài 09: HTTP 200. Trình xem ghi chú ở ba khổ: 0 `.katex-error`, không lỗi trình xem, không cảnh báo KaTeX. `git diff --check` sạch.

### Mạch 7. Bài tập vận dụng

Trang đổi: XT (lời dẫn bỏ nhận xét biên soạn), X01 ("Bài tập: chọn khóa lấy mẫu", dữ kiện trước câu hỏi, ý (a)–(c) bằng `ol.stream-alpha`), X02 ("Bài tập: dương giả với ba và bốn hàm băm", $p(k)$), X03 ("Bài tập: chia mảng bit", quy ước $k\mid n$ và băm đều, độc lập ghi là của học phần), X04 ("Bài tập: số hàm băm tối ưu"), X04B (mới, "Lời giải:" cùng tiêu đề: $\lambda'=\phi(\theta)/(1-\theta)$, $\phi$ lõm chặt trên $(0,1/2)$, phản đối xứng, quy tắc số nguyên); bỏ X00, X05 (trang điều phối lớp). Deck 58 trang; thực hành 60 phút (XT 0,5; X01 14,5; X02 10; X03 15; X04 12; X04B 8). Đề giữ đúng MMDS Ex.4.2.1 (§4.2.5, tr.138), Ex.4.3.1–4.3.2 (§4.3.4, tr.141), Ex.4.3.3 (tr.142); tác tử biên tập và tác tử độ chính xác đối chiếu nguyên văn. CSS: `ol.stream-alpha` trong khối `.lecture-stream` (theme ghi đè `type="a"`). Lượt sửa cuối cùng lượt này: P03 "Đọc trước:" thêm §4.5.5; alt hình K01B khớp năm bộ; ghi chú B06 nêu hai điều kiện tự thỏa của Định lý 08.25; ghi chú B05 ghi năm 2017 (ngày cũ lấy từ siêu dữ liệu PDF). Ghi chú bài giảng: "## 11." cũ thay bằng "## Bài tập củng cố" (ba mức; Bài tập 08.6–08.14, mỗi bài có `hint` và `solution`; Bài tập 08.10–08.13 là bốn bài MMDS, 08.14 mở rộng theo hộp tr.150) và "Tóm tắt nguồn" cũ thay bằng "## Hướng dẫn đọc thêm và tài liệu tham khảo"; đầu Mục 1 thêm hình `cau-truc-chuong.svg` và đoạn đọc hình (AGENTS.md §"Cấu trúc bắt buộc của một chương", mục 7).

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| mạch | trung bình | X01 | dữ kiện chen giữa câu hỏi và danh sách ý | sửa | dữ kiện lên trước; X02, X03 cùng mẫu |
| kiểm định cuối | trung bình | ghi chú (F1) | chữ hai nghĩa: $k$ chỉ số tổng, $p$ tỷ lệ giữ, $T$, $c$ | sửa | $k\to i$, $p\to\eta$, $T\to A$; gạch đầu dòng ký hiệu cục bộ sau bảng ký hiệu |
| kiểm định cuối | trung bình | ghi chú, đầu Mục 1 (F6) | thiếu hình cấu trúc chương có đoạn đọc hình | sửa | `cau-truc-chuong.svg` (ba nhánh, câu hỏi và bảo đảm từng nhánh, hội tụ Mục 5); điều phối viên đã xem ảnh. Lượt đầu điều phối viên bỏ qua yêu cầu này vì tìm sai từ khóa trong AGENTS.md; đã đính chính |
| kiểm định cuối | trung bình | B06, C00, C01 ↔ Định lý 08.25 (F3) | deck hai giả thiết, ghi chú bốn | hòa giải | mặt trang giữ hai giả thiết; ghi chú diễn giả B06 và ghi chú bài giảng nêu hai điều kiện còn lại tự thỏa trong mô hình của bài (hàm tất định; truy vấn sau khi ghi xong) |
| kiểm định cuối, mạch | trung bình | X04 (F4) | câu điều phối lớp trong ghi chú diễn giả | sửa | bỏ |
| kiểm định cuối | trung bình | `review-log.md` (F2) | thiếu mục mạch 7, bảng kiểm định ghi chú và bảng nguồn theo mục | sửa | mục này và hai bảng dưới |
| kiểm định cuối, mạch, độ chính xác | nhẹ (16 mục) | ghi chú (F7, F9–F14), storyboard (F5, F15, F16), alt K01B (F8), X04B, P03, outline, tham khảo | trực giác sau định nghĩa; thiếu "Trong thực hành" sau Mệnh đề 08.14 và "Bỏ …" sau Mệnh đề 08.27; năm câu no-ai-slop; "slide" chưa dịch; câu nối lặp; "định cỡ 1%"; ngày Ullman; năm bản Blum–Hopcroft–Kannan; §1.3.5 tr.13–14; "đáp án và rubric" trong outline | sửa | — |
| kiểm định cuối | nhẹ | trình xem ghi chú | CSS chung của trình xem đặt hình rộng tối thiểu 900 px nên ở 1440 mép phải hình cần cuộn ngang trong khung riêng | tồn đọng | có ở mọi bài; sửa cần đổi `material-viewer.css` dùng chung, ngoài phạm vi lượt này |
| kiểm định cuối | nhẹ | ghi chú, đầu Mục 1 | đoạn mở Mục 1 lặp ý đoạn giới thiệu chương | tồn đọng | không chặn; để lượt rà văn phong ghi chú sau |

Tác tử kiểm định cuối (mới, `general-purpose`, `model: "opus"`, `effort: "high"`) kiểm độc lập toàn deck theo `slide_authoring_standard.md` và ghi chú theo AGENTS.md §"Kiểm định ghi chú bài giảng" (`final-verify-08.md`), rồi kiểm lại sau lượt sửa (`final-verify-08-r2.md`): không phát hiện chặn bàn giao hay nghiêm trọng; mọi phát hiện từ mức trung bình đã xử lý; ghi chú đủ điều kiện liên kết trên index; deck đạt.

#### Kiểm định ghi chú bài giảng (AGENTS.md §"Kiểm định ghi chú bài giảng")

| Mục kiểm | Kết quả | Bằng chứng |
|---|---|---|
| Cấu trúc chương bắt buộc (tiêu đề, giới thiệu ≤ 1 đoạn và liên kết deck, mục tiêu, tiên quyết, bảng ký hiệu, bản đồ chủ đề, Mục 1–5, tình huống, tóm tắt, bài tập ba mức, tham khảo) | đạt | đủ 11 phần; liên kết deck tương đối, HTTP 200 |
| `note-topic-id` | đạt | 17 mã `lec-08-topic-01`…`17`, chữ thường, mỗi mã một lần; trình xem chấp nhận và ẩn |
| Đánh số | đạt | bộ đếm chung 08.1–08.31; Ví dụ 08.1–08.17; Bài tập 08.1–08.14; Tình huống 08.1–08.3; mọi dẫn chiếu khớp |
| Định lý bốn phần, thuật toán đủ thành phần, chứng minh có bước và $\square$ | đạt | Định lý 08.17, 08.25, 08.28; Thuật toán 08.2, 08.9, 08.13, 08.16, 08.23, 08.24 |
| Mục 1 mở đúng mẫu (kết quả bài trước, bài toán có số, điều chương xây dựng, hình cấu trúc chương) | đạt | `cau-truc-chuong.svg` và đoạn đọc hình |
| Ví dụ số trước phát biểu tổng quát, ví dụ giải sau; "Trong thực hành"; đoạn kết mục | đạt | mỗi mục 1–4; Nhận xét 08.5, 08.11, 08.21, 08.31 và đoạn sau Mệnh đề 08.14 |
| Tình huống ≥ 2, một tình huống vi phạm giả thiết, dẫn ngược lý thuyết | đạt | Tình huống 08.1–08.3; 08.3 xóa địa chỉ bằng đặt bit 0 |
| Tóm tắt chương 5–8 câu, kết quả theo mục, công thức cần nhớ, giả thiết hay quên | đạt | 8 câu |
| Bài tập ba mức có gợi ý và lời giải, gồm bài của phần thực hành; mỗi mục tiêu có bài | đạt | Bài tập 08.6–08.14; ánh xạ mục tiêu ở đầu phần bài tập |
| Tham khảo có ghi công `http://www.mmds.org` | đạt | — |
| Giọng văn (không lấy tài liệu làm chủ ngữ; "chúng ta"/"ta" đúng chỗ; không "hãy" ngoài đề; không "Đáp án") | đạt | grep chuỗi cấm = 0 |
| Mỗi chữ một nghĩa | đạt sau sửa F1 | — |
| Độ dài | đạt | 24 159 âm tiết (khung 12 000–32 000) |
| Hiển thị 1440×900, 390×844, in | đạt | 0 `.katex-error`, không lỗi trình xem, không cuộn ngang trang, 40 khối gập mở bằng bàn phím và hiện khi in; lỗi CSP do `reloadserver` chèn script nội tuyến được loại (tác tử biên tập kiểm lại bằng `python3 -m http.server`: không lỗi) |

#### Nguồn và giáo trình đã tham khảo theo mục

| Mục ghi chú / mạch deck | Nguồn nội dung | Tham khảo cách dẫn dắt |
|---|---|---|
| Mở đầu, Mục 1 / mạch 1–2 | MMDS 3e §4.1 tr.131–135 (Hình 4.1, Ví dụ 4.1), §1.3.5 tr.13–14 | CLRS 4e §2.1 (bất biến vòng lặp cho Thuật toán 08.2); giọng *Học máy thống kê* |
| Mục 2 / mạch 3 | MMDS §4.2 tr.136–138; slide MMDS Streams 1 tr.12–16; CS246 2026 tr.13–14 (phép đếm sai lệch) | CLRS 4e §2.1 (Mệnh đề 08.14) |
| Mục 3 / mạch 4 | MMDS §4.5.5 tr.148–149 và hộp tr.150; slide MMDS Streams 1 tr.18–21 | Blum–Hopcroft–Kannan, bản 04/01/2018, §6.1 tr.181 (đọc thêm) |
| Mục 4 / mạch 5 | MMDS §4.3 tr.139–142 (Ví dụ 4.3–4.4); slide MMDS Streams 2 tr.4–14; Ullman 2017 tr.5–8 (ví dụ 11 bit); CS246 2026 tr.32–33 (đường cong) | — |
| Mục 5, tình huống, tóm tắt / mạch 6 | tổng hợp các nguồn trên; ghi chú Bài 09 Mục 2, Mục 5 (liên kết bài sau) | ghi chú Bài 06 (mẫu tình huống, tóm tắt) |
| Bài tập / mạch 7 | MMDS Ex.4.2.1, 4.3.1–4.3.3 | — |

## Tổng kết lượt duyệt từng mạch (2026-10-28)

- Tám commit: fac2f73 (chuẩn bị CSS, index), 1ab32b4 (mạch 1), 3227ef2 (2), 8e0138e (3), 1465082 (4), 6de9aa6 (5), e8f2595 (6) và commit mạch 7 (kèm bật liên kết ghi chú trên index).
- Deck 55 → 58 trang, vẫn 7 mạch; mỗi mạch trừ mở đầu có trang tiêu đề mạch khớp `#/N`; phần giảng 120 phút, thực hành 60 phút. Thêm P04, A05, A06, K09, K01B (chuyển từ A04), B05B, R09, C03, C04, C05, X04B; bỏ A01, A03, K00, K03, R02, X00, X05.
- Hình mới: `mo-hinh-dong.svg`, `bang-theo-nguoi-dung.svg`, `bam-theo-nguoi-dung.svg`, `reservoir-mini.svg`, `reservoir-step.svg`, `bloom-11bit-them.svg`, `bloom-11bit-mini.svg`, `cau-truc-chuong.svg`; sửa `reservoir-trace.svg`, `bloom-pipeline.svg`, `fpr-curve.svg`; xóa `stream-model.svg`, `key-sampling.svg`, `bloom-11bit.svg`. Không raster.
- Ghi chú bài giảng viết lại thành chương giáo trình: 4 943 → 24 159 âm tiết; liên kết trên `index.html`.
- Lỗi nội dung tìm được và đã sửa: bộ nhớ "cố định" gán cho lấy mẫu theo khóa; dữ kiện An lệch giữa các trang; lý do của xấp xỉ $q^k$ (B08) sai; chứng minh $k^*$ thiếu bước xét dấu; khẳng định "sách không trình bày hồ chứa" sai (MMDS §4.5.5); mũi tên thời gian của hình mô hình dòng ngược thứ tự $x_1$; chi phí hạ ngưỡng thiếu số lần giảm $\tau$; số 0,0493 của sách và 0,0235 của slide MMDS được tính lại (0,0489; 0,0216).
- Tồn đọng: (1) lớp `stream-question`, `stream-accent`, `stream-figure` và ngăn xếp phông mã trùng ý với `ann-*` của Bài 07 (Bài 07 còn lỗi tách dấu tiếng Việt trong giả mã) — nên nâng thành lớp chung, cần kiểm Bài 02, 03, 07; (2) CSS chung của trình xem đặt hình tối thiểu 900 px; (3) đoạn mở Mục 1 lặp ý giới thiệu chương; (4) deck Bài 09 được liên kết từ C02 nhưng chưa qua lượt duyệt mới.

Kiểm của điều phối viên trước commit mạch 7: đọc diff deck, CSS (một dòng `ol.stream-alpha`), ghi chú, planning, index; `check08.py` toàn deck 58 trang ở 1600×900 và 390×844: 0 lỗi console/trang, 0 `.katex-error`, 0 yêu cầu mạng ngoài, 0 vượt khung, không cuộn ngang, không dòng > 20 âm tiết; năm trang trên 60 âm tiết đều có ngoại lệ trần 80 (P01 72, C00 74, C03 61, C01 76, X01 68). Ảnh đã tự xem: X01, X04B (1600×900), `cau-truc-chuong.svg`. Trình xem ghi chú ở ba khổ: 0 `.katex-error`, không lỗi trình xem. `git diff --check` sạch.

## Lượt biên tập theo bản đánh giá giảng dạy (2026-10-28)

Yêu cầu người dùng (2026-10-28): ghi bản đánh giá giảng dạy 58 slide do người dùng gửi vào một tệp markdown, rồi lần lượt duyệt và chỉnh sửa theo mục tiêu và mười nguyên tắc biên tập của bản đánh giá (mỗi slide một thông điệp; trực quan trước công thức; ví dụ nhỏ chạy tay; phân biệt giả thiết, định lý, chứng minh, kết luận; ký hiệu và điều kiện biên chính xác; không đồng nhất kỳ vọng với giá trị luôn xảy ra hay xấp xỉ với đẳng thức; chứng minh dài chia bước; 16:9 chữ đủ lớn; không hình trang trí; ghi chú giảng viên và câu hỏi khi có giá trị). Bản đánh giá ghi ở `danh-gia-giang-day.md` (cùng thư mục; bỏ phần rác của trang gốc, đổi ký hiệu toán sang `$…$`). Làm theo mạch, commit và push sau mỗi mạch; ghi chú bài giảng đồng bộ cùng mạch.

### Tác tử

Điều phối viên: phiên chính Claude Opus 5.5, effort high. Tác tử con bằng `Agent`, `subagent_type: "general-purpose"`, `model: "opus"`, `effort: "high"`; tiếp tục bằng `SendMessage`.

| Vai | Ghi tệp | Sản phẩm | Quyết định của điều phối viên |
|---|---|---|---|
| lập kế hoạch (mới) | không | `plan-guide-08.md` (scratchpad): quyết định chung, bảng 58 mục, kế hoạch theo mạch, hình mới, số đã kiểm, lỗi của bản đánh giá | chấp nhận; đã tự kiểm $-\ln(0{,}01)/(\ln2)^2\approx9{,}59$, $p(7)\approx0{,}01003$ với $n/m=9{,}585$, $0{,}0214^2\approx4{,}6\cdot10^{-4}$ |
| biên tập deck (tiếp tục) | có | diff | xem từng mạch |
| người viết ghi chú (tiếp tục) | có | diff | xem từng mạch |
| rà lại độ chính xác; rà lại mạch, sinh viên, `no-ai-slop` (tiếp tục) | không | `recheck-acc-g<N>.md`, `recheck-story-g<N>.md` | xem từng mạch |

### Quyết định chung

| Mục | Quyết định | Lý do |
|---|---|---|
| Hoạt cảnh, hiện từng bước, ẩn lời giải, kéo-thả (slide 5, 10, 14, 18, 24, 35, 50, 54) | bác bỏ hình thức; thay bằng trang kế tiếp cùng tiêu đề (B05A → B05B; X01 → X01B; X02 → X02B; X03 → X03B; X04B → X04C) hoặc lời giải trong ghi chú diễn giả | CLAUDE.md "No `fragment`"; AGENTS §trang bài tập |
| Hình, câu hỏi, sơ đồ trên trang tiêu đề mạch (slide 6, 11, 21, 31, 46, 53) | bác bỏ; nội dung đưa vào trang nội dung (ví dụ A07) | AGENTS §Trang tiêu đề mạch |
| Ẩn kết quả khỏi trang Vấn đề trung tâm (slide 5) | bác bỏ | AGENTS: trang Vấn đề trung tâm nêu câu trả lời có điều kiện của từng mạch; C01 thu hồi các số |
| Đổi cấu trúc hai bảng tổng kết (slide 47, 48) | bác bỏ | AGENTS: hai bảng bắt buộc của mạch kết |
| Chia hai buổi 90 phút | bác bỏ | 120 phút giảng + 60 phút thực hành trong một HTML |
| Nhãn, tiêu đề tiếng Anh trên mặt trang | bác bỏ | mặt trang tiếng Việt |
| Nội dung ngoài nguồn trên mặt trang (Flink/Spark, Counting Bloom filter, Welford, concept drift, cluster sampling) | bác bỏ trên mặt trang; Welford và mất chữ số chỉ ở ghi chú bài giảng ("Trong thực hành", dẫn Welford 1962, ghi là bổ sung ngoài nguồn chính) | nguồn nội dung ở `sources/` |
| Dữ liệu tự đặt thay ví dụ xuyên suốt (userID được phép, khảo sát 100 chỗ, mảng 12–16 bit, tỷ lệ 30%) | bác bỏ | ví dụ xuyên suốt đã có: ba bộ của An, dòng năm bộ, mảng 11 bit, lọc thư MMDS |
| Giải trước bài tập trên trang giảng (đạo hàm $k^*$ ở B10; bảng $2\cdot10^9$ địa chỉ ở B12) | bác bỏ | chứng minh $k^*$ thuộc Bài tập 4.3.3; B12 là câu hỏi có lời giải trong ghi chú |
| Lỗi của bản đánh giá (13 chỗ; ví dụ slide 41 "vị trí truy vấn trùng nhau" là nguồn sai số của $q^k$ — sai, đã sửa ở lượt trước; slide 43 $\ell(k)$ trùng ký hiệu, "Ý nghĩa rất đẹp", dẫn "slide 58"; "độc lập với lịch sử"; slide 51 mục tiêu 1% với $k=7$ cho $1{,}004\%$) | không đưa vào deck | chi tiết ở `plan-guide-08.md` mục (v) |
| Trang mới | A07, B05A, X01B, X02B, X03B, X04C (58 → 64 trang) | ví dụ chạy tay; lời giải trang kế tiếp |
| Ghi chú bài giảng | đồng bộ theo mạch, không thêm khối đánh số mới | không dời số hiệu |
| Thời lượng | phần giảng đúng 120 phút sau mạch 5 (storyboard ghi mạch 5 là 40,5 phút nhưng các trang cộng 40: sửa) | — |

### Mạch 1. Mở đầu

Không đổi. Slide 1 (bìa thành sơ đồ có biểu tượng) bác bỏ: bìa theo mẫu `title-slide`, ba đầu ra đã có trong câu luận đề. Slide 2 (ba khối và bảng ký hiệu) một phần: P04 đã có dòng Ký hiệu, thêm khối sẽ vượt trần 60 âm tiết và 6 dòng; phân biệt "hàm băm chọn ngẫu nhiên một lần rồi cố định" và "rút số mới ở mỗi vị trí" đặt ở K02 và R01 (mạch 3, 4). Slide 3 đã đạt. Slide 4 (sơ đồ ba nhánh thay mục lục) bác bỏ: trang Nội dung phải là danh sách đánh số khớp trang tiêu đề mạch; sơ đồ ba nhánh có ở ghi chú bài giảng (`cau-truc-chuong.svg`). Slide 5 bác bỏ trên mặt trang; phân biệt bảo đảm tất định và bảo đảm xác suất đặt ở ghi chú diễn giả C00 (mạch 6). Tác tử rà mạch đồng ý cả năm quyết định.

### Mạch 2. Mô hình tính toán trên dòng

Trang đổi: A07 (mới, "Trạng thái và phép cập nhật", sau A00): định nghĩa trạng thái, phép cập nhật, phép trả lời; ví dụ cửa sổ 4 số trên năm số đầu của dòng MMDS Hình 4.1 khi $x_5=4$ đến; hình mới `trang-thai-cap-nhat.svg` (trạng thái trước, khối cập nhật, trạng thái sau, mũi tên nét đứt quay lại cho $x_6$; ô vừa ghi khung đậm). AT: cụm khóa thêm "Phép cập nhật"; ghi chú AT, A05, A00, A02 chỉnh để nối với A07. A06 giữ (Welford không lên mặt trang). Deck 59 trang; mạch 2 13 phút (tổng tạm 120,5, cân ở mạch 5). Ghi chú bài giảng: §1.4 thêm vết cửa sổ 4 số và hình; Bài tập 08.1 thêm bảng $r,\sum x_i,\sum x_i^2$ sau từng phần tử và đoạn "Trong thực hành" về mất chữ số trong float64 (dòng cộng $10^9$: mỗi $x_i^2$ làm tròn tới bội 128, tổng thiếu đúng 129, kết quả $0{,}0$) và phương pháp Welford ($V_8=37{,}875$; $4{,}7343749866$ trên dòng cộng $10^9$); tham khảo Welford (1962), *Technometrics* 4(3), 419–420.

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| mạch | nhẹ | ghi chú AT | 109 âm tiết, vượt 100 của trang tiêu đề mạch | sửa | 100 |
| mạch | nhẹ | A07, hình | nhãn "số đếm 4" sau 5 số dễ hiểu lầm | sửa | "số trong bộ đệm 4" (bằng $\min(r,4)$) |
| mạch | nhẹ | ghi chú A07, ghi chú bài giảng | dãy $1,5,2,7,4$ ghi "do học phần dựng" nhưng lấy từ MMDS Hình 4.1 | sửa | chỉ cỡ cửa sổ 4 do học phần chọn |
| độ chính xác | nhẹ | ghi chú bài giảng, đoạn mất chữ số | chữ số mất khi làm tròn $x_i^2$ và tổng, không phải ở phép trừ | sửa | nêu ulp 128 và 1 024, tổng thiếu 129 |
| mạch | nhẹ | ghi chú A00; A07 thứ tự định nghĩa trước hình | câu nối vấp; thứ tự | sửa / giữ | câu viết lại; thứ tự giữ vì A05 ngay trước đã cho trực quan có số |
| mạch | nhẹ | ghi chú A07 | 151 âm tiết (mức 150) | chấp nhận | mức nhẹ theo CLAUDE.md |

Kiểm của điều phối viên: đọc diff deck, SVG, ghi chú, planning; tự chạy lại $4{,}734375=303/64$, công thức ngây thơ cho $0{,}0$ và Welford cho $4{,}7343749866244345$ trên dòng cộng $10^9$ (float64); `check08.py` toàn deck 59 trang ở hai khổ: 0 lỗi console/trang, 0 `.katex-error`, 0 mạng ngoài, 0 vượt khung, không cuộn ngang, không dòng > 20 âm tiết; mạch 2: A07 50 âm tiết, 4 dòng. Ảnh đã tự xem: A07 (1600×900). Trình xem ghi chú ở ba khổ: 0 `.katex-error`, không lỗi. `git diff --check` sạch. Hai báo cáo rà lại: không phát hiện từ mức trung bình trở lên.

### Mạch 3. Lấy mẫu theo khóa (lượt bản đánh giá)

Trang đổi: K01 (bảng xác suất thay bằng hình cây `cay-hai-bo-do-thi.svg`: bốn lá $1/100$, $9/100$, $9/100$, $81/100$, hệ số 2, có mặt $19/100$; dòng cuối dẫn $1/19$), K09 (dòng cuối "tỷ số hai số đếm kỳ vọng là $1/29$, không phải $1/2$"; ghi chú dạng $\frac{\eta d}{u+(2-\eta)d}$ và kiểm $\eta=1$), K02 (dòng "$h$ được chọn ngẫu nhiên một lần trước dòng, rồi cố định"; dòng kết chuyển vào ghi chú), K05 (nhãn "Mệnh đề (tất định)", "Mệnh đề (xác suất)"; ghi chú "số khóa được giữ trong một lần chạy là ngẫu nhiên"); ghi chú KT ("cụm"), K01B. Giữ K04, K06, K07, K08 (thanh 10 ngăn, thanh 100 ngăn, kéo-thả: bác bỏ theo quyết định chung). Ghi chú bài giảng: hình cây và đoạn đọc hình ở Ví dụ 08.3; Nhận xét 08.7 thêm kiểm $\eta=1$ và lý do tỷ lệ trên mẫu không có kỳ vọng bằng $1/29$ (không xác định khi mẫu không có truy vấn của An); §2.2 thêm "cụm", câu số khóa được giữ là ngẫu nhiên; Nhận xét 08.11 phân biệt chọn $h$ một lần với rút số mới ở Mục 3.

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| mạch | trung bình | K02 | trang chật ở 1600×900 sau khi thêm dòng: tiêu đề sát mép trên, dòng cuối sát chân trang | sửa | dòng kết (lặp nội dung hình) chuyển vào ghi chú; 50 → 41 âm tiết |
| mạch | nhẹ | K05 | nên có nhãn phân biệt tất định/xác suất | sửa | "Mệnh đề (tất định)." / "Mệnh đề (xác suất)." |
| độ chính xác | — | K01, K09, K02, K05 | — | — | không phát hiện; tác tử tự kiểm bốn lá, $1/29$, dạng $\eta$, "với mọi $h$ cố định" |

Điều phối viên đọc diff ghi chú bài giảng của mạch này thay cho vòng rà ghi chú riêng (các đoạn thêm ngắn, không đổi kết quả): đúng và khớp deck. Kiểm: `check08.py` toàn deck 59 trang: 0 lỗi, 0 `.katex-error`, 0 mạng ngoài, 0 vượt khung, không dòng > 20 âm tiết; ảnh đã tự xem: K01, K02 (1600×900). Trình xem ghi chú ở ba khổ (người viết ghi chú chạy): không lỗi. `git diff --check` sạch.

### Mạch 4. Lấy mẫu hồ chứa (lượt bản đánh giá)

Trang đổi: R04 (dòng "Trường hợp biên: $s=1$ giữ một phần tử, nhận $x_r$ với xác suất $1/r$" đặt dưới hình nhỏ ở cột phải), R07 (dòng "Lưu ý: $s/(r+1)$ là xác suất nhận $x_{r+1}$; khi $x_i\in W$, $1/(r+1)$ là xác suất $j$ trúng ô của $x_i$" — điểm bản đánh giá cho là sinh viên dễ nhầm nhất); ghi chú R00 (kiểm $5\cdot\frac25=2=s$; dòng a…g chỉ ở slide MMDS), R03 ([z, c] là một kết cục), R04 (MMDS §4.5.5 dùng cơ chế này cho biến AMS, Bài 09), R05 (dẫn Mệnh đề 08.18 mọi tập $s$ vị trí đồng khả năng), R07, R09 ($\Pr[\text{không bộ nào của An}]=\binom{990}{100}/\binom{1000}{100}\approx0{,}347$). Giữ RT, R01, R06, R08 (bảng khảo sát 100 chỗ, sơ đồ $j$ hai màu, đánh số dòng giả mã, biểu đồ số lần ghi: bác bỏ theo quyết định chung; sơ đồ $j$ và ô của phần tử cũ đã có ở `reservoir-step.svg`). Không hình mới. Ghi chú bài giảng: Nhận xét 08.20 thêm gạch đầu dòng phân biệt $s/(r+1)$ và $1/(r+1)$; lời giải Bài tập 08.4 thêm xác suất 0,347 (Mệnh đề 08.18); Nhận xét 08.21 thêm câu hồ chứa chọn đều trên toàn lịch sử, ưu tiên giai đoạn gần cần cửa sổ (ghi chú Bài 09, Mục 6 và 8).

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| mạch | nhẹ | R04 | chật sau khi thêm dòng trường hợp biên | sửa | dòng chuyển sang cột phải dưới hình nhỏ |
| độ chính xác | nhẹ | R07 | $1/(r+1)$ là xác suất có điều kiện khi $x_i\in W$ | sửa | "khi $x_i\in W$" trên dòng Lưu ý |
| độ chính xác, mạch | nhẹ | ghi chú R00, R03, R04, R05 | dòng a…g không có ở MMDS §4.5.5; "hồ chứa cặp khác"; ghi chú lặp mặt trang; tài liệu làm chủ ngữ | sửa | — |

Điều phối viên tự kiểm $\binom{990}{100}/\binom{1000}{100}=0{,}346928$; đọc báo cáo phần ghi chú (các đoạn thêm ngắn, dẫn Mệnh đề 08.18 có sẵn). `check08.py` toàn deck 59 trang: 0 lỗi, 0 `.katex-error`, 0 mạng ngoài, 0 vượt khung, không dòng > 20 âm tiết. Ảnh đã tự xem: R07 (1600×900). Hai báo cáo rà lại: không phát hiện từ mức trung bình trở lên. `git diff --check` sạch.

### Mạch 5. Lọc thành viên bằng Bloom filter (lượt bản đánh giá)

Trang đổi: B05A (mới, trước B05B, cùng tiêu đề "Ví dụ: Bloom filter 11 bit, kiểm tra hai khóa": nhắc $h_1$, $h_2$, hình mảng trơn `bloom-11bit-mang.svg`, "Câu hỏi:" tự tính $(h_1,h_2)$ của 118 và 29 — thay cho đề xuất "hiệu ứng xuất hiện từng bước"), B05B (trang lời giải: dòng "Lời giải:"), B01 (bảng 2×2 thực tế × trả lời thay hai dòng định nghĩa; ghi chú nghĩa của "dương"), B03 (159 và 585 cùng đặt bit 7; $m$ là số khóa phân biệt), B04 (ví dụ 118 dừng ở bit 3, 29 đọc bit 7 và 2), B06 (ví dụ xóa 585 bằng đặt bit 9, 7 về 0 làm 159 thành âm giả, mảng $10100100000$; Counting Bloom filter không lên deck vì ngoài nguồn), B07 (hình phi tiêu `phi-tieu-8-bia.svg`: 4 phi tiêu, 3 bit bằng 1; dòng ví dụ $k=1$ chỉ còn ở B08), B11 (thay số $p(5)$, $p(6)$; $k^*$ và $2^{-5{,}545}$; nhãn hai vùng trên `fpr-curve.svg`; ghi chú: $0{,}0216$ là xác suất cho một địa chỉ ngoài $S$ cố định, không phải tỷ lệ thư rác hay xác suất hậu nghiệm), ghi chú B05B, B10, B12. Giữ BT, B00, B02, B05, B08 (lý do sai của bản đánh giá ở slide 41 không đưa vào), B09, B10 mặt trang (không giải trước Bài tập 4.3.3). Deck 60 trang; mạch 5 39,5 phút (B05A 2, B05B 1,5); phần giảng đúng 120 phút (6,5 + 13 + 24 + 25 + 39,5 + 12); con số 40,5 cũ trong storyboard và outline là cộng sai (40), đã sửa. Ghi chú bài giảng: bảng 2×2 sau Định nghĩa 08.22; hình phi tiêu ở Ví dụ 08.13; phản ví dụ xóa 585 sau Định lý 08.25; alt và đoạn đọc `fpr-curve.svg`; Nhận xét 08.31 (đổi $k$ phải xây lại mảng); sau "Ý nghĩa:" của Định lý 08.28 (mảng 11 bit, $k^*\approx2{,}54$, 5/11 bit bằng 1); Ví dụ 08.16 (nghĩa của 0,0216).

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| mạch | trung bình | B05B | trang lời giải thiếu nhãn "Lời giải:" | sửa | dòng "Lời giải:" dưới tiêu đề |
| mạch | nhẹ | B05A, B05B | 1 phút không đủ để sinh viên tự tính | sửa | 2 + 1,5 phút (tổng không đổi) |
| mạch | nhẹ | B05A; B07; ghi chú B06 | "lần lượt" lẻ/chẵn; dòng ví dụ trùng B08; tài liệu làm chủ ngữ | sửa | — |
| độ chính xác | nhẹ | ghi chú B10 | mảng 11 bit dùng $k=2$, gần $k^*$, không phải $k^*$ | sửa | — |

Điều phối viên tự kiểm phản ví dụ âm giả (xóa 585 → $B[7]=0$ → 159 bị loại); hai tác tử tự kiểm mọi số (118 → (3,5), 29 → (7,2), $3{,}31$, $(11/3)\ln2$, $p(5)$, $p(6)$, chiều nhãn hai vùng). `check08.py` toàn deck 60 trang ở hai khổ: 0 lỗi, 0 `.katex-error`, 0 mạng ngoài, 0 vượt khung, không dòng > 20 âm tiết. Ảnh đã tự xem: B01, B07 (1600×900). Trình xem ghi chú ở ba khổ: không lỗi. `git diff --check` sạch.

### Mạch 6. Tổng kết và chuyển tiếp (lượt bản đánh giá)

Trang đổi: C01 (dòng mạch 3 «… mẫu từng bộ: tỷ số hai số đếm kỳ vọng $1/29\ne1/2$» thay "tỷ số kỳ vọng" dễ đọc thành kỳ vọng của tỷ số; dòng không âm giả tách riêng và nêu đủ "mảng chỉ đọc và cùng hàm băm", không gắn xác suất; 78 âm tiết, trần 80 của trang đối chiếu), C04 (câu 2 hỏi cả bộ thứ 7 và bộ thứ 999, giả thiết dùng ở quy nạp); ghi chú C00 (hai loại bảo đảm: tất định và xác suất — đề xuất slide 5 của bản đánh giá đặt ở đây), C01 (khóa có hơn $s$ bộ: không cấu trúc nào vừa giữ trọn khóa vừa giữ cỡ ≤ $s$), C04, C05 (định cỡ ngược $n/m=-\ln p/(\ln2)^2$: $p=0{,}01$ cần $\approx9{,}59$ bit/khóa, $k^*\approx6{,}64$; $k=7$ cho $p(7)\approx0{,}01004$, hơi trên 1%; 10 bit/khóa với $k=7$ cho $0{,}0082$), C02 (đọc thêm Mệnh đề 08.18 và lời giải số hàm băm tối ưu). Giữ CT (trang tiêu đề mạch), C00, C03 (cấu trúc bảng bắt buộc), mặt trang C05, C02. Không hình mới; thời lượng không đổi. Ghi chú bài giảng: Mục 5.1 mở bằng đoạn hai loại bảo đảm; Mục 5.2 "tỷ số hai số đếm kỳ vọng … khi $u=d=1$" và câu khóa có hơn $s$ bộ; Nhận xét 08.31 thêm định cỡ ngược; Bài tập 08.7 thêm bộ thứ 999.

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| mạch, độ chính xác (điều phối viên lưu ý trước) | trung bình | C01 | "tỷ số kỳ vọng $1/29$" đọc thành kỳ vọng của tỷ số — đúng cách hiểu bản đánh giá dặn tránh; thiếu $u=d=1$ | sửa | "tỷ số hai số đếm kỳ vọng"; $u=d=1$ (ba bộ của An) ở ghi chú |
| độ chính xác | nhẹ | C01 | câu không âm giả thiếu "cùng hàm băm" | sửa | "Với mảng chỉ đọc và cùng hàm băm, …" |
| mạch | nhẹ | C04 | câu 2 hơi kém tự nhiên | giữ | câu sửa vượt 20 âm tiết/dòng |

Điều phối viên tự kiểm $p(7)\approx0{,}00819$ tại $n/m=10$ và $p(6)\approx0{,}01014$ tại $n/m=9{,}585$; tác tử độ chính xác kiểm lại toàn bộ số định cỡ và lời giải C04. `check08.py` toàn deck 60 trang: 0 lỗi, 0 `.katex-error`, 0 mạng ngoài, 0 vượt khung, không dòng > 20 âm tiết. Trình xem ghi chú ở ba khổ: không lỗi. `git diff --check` sạch.

### Mạch 7. Bài tập vận dụng (lượt bản đánh giá)

Trang đổi: X01B, X02B, X03B (mới, trang lời giải ngay sau đề, cùng tiêu đề, nhãn "Lời giải:" — thay cho đề xuất "hiện đáp án ở lần bấm tiếp theo"); X04B tách thành X04B "Bài tập: số hàm băm tối ưu, điểm dừng" và X04C "…, xét dấu" (mới) theo đề xuất slide 58A/58B; X03 thêm hình `chia-mang-bit.svg` (mảng chung 64 bit với $h_2$, $h_3$ trùng bit 30; bốn mảng 16 bit); X04 thêm dòng "Gợi ý:" ba bước; ghi chú XT (mức độ bốn bài), X01–X04C (gợi ý ở trang đề, lời giải và tiêu chí đối chiếu ở trang lời giải; X01B phân biệt trung bình theo học phần với tỷ lệ theo bản ghi; phản ví dụ mã sinh viên 123 ở hai trường do học phần đặt; X02 dự đoán trước khi tính; X04C $\phi'$, $\phi''$). Đề giữ nguyên văn MMDS (Ex.4.2.1 §4.2.5 tr.138; Ex.4.3.1–4.3.2 §4.3.4 tr.141; Ex.4.3.3 tr.142). Deck 64 trang; thực hành đúng 60 phút (chuyển phút chữa sang trang lời giải); phần giảng 120 phút. Ghi chú bài giảng: Bài tập 08.11 thêm hình và lời giải "chính xác dưới mô hình" cho mảng chia, $\mathbb E[(X/n)^k]$ cho mảng chung; Bài tập 08.13, 08.10, 08.12 khớp các trang lời giải; ba câu đồng bộ cuối (G5).

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| độ chính xác | nhẹ | `chia-mang-bit.svg` | thiếu nhãn $h_3$ cho mũi tên thứ hai vào bit 30 | sửa | hai nhãn riêng $h_2$, $h_3$ |
| mạch | nhẹ | X04C | thiếu nhãn "Lời giải (tiếp):" | bác bỏ | không thuộc danh sách nhãn; hậu tố ", xét dấu" của tiêu đề đã nói rõ |
| mạch | nhẹ (4 mục) | ghi chú X04B, X04C, X02, X01B | tài liệu làm chủ ngữ; thiếu $\phi'$; gợi ý dự đoán; phân biệt trung bình theo học phần | sửa | điều phối viên tự kiểm $\phi'=-\ln(1-\theta)-\ln\theta-2$ |
| kiểm định cuối | trung bình (G1) | `review-log.md` | thiếu mục mạch 7, bảng kiểm định cuối | sửa | mục này |
| kiểm định cuối | trung bình (G2) | `review-log.md` | năm đề xuất chung chưa có quyết định ghi trong kho; danh sách lỗi của bản đánh giá chỉ ở scratchpad | sửa | hai bảng dưới |
| kiểm định cuối | nhẹ (G3, G4) | `outline.md` | danh mục SVG lỗi thời; phút B05A/B05B lệch storyboard | sửa | 16 tệp SVG hiện có kèm trang dùng; B05A 2, B05B 1,5 |
| kiểm định cuối | nhẹ (G5) | ghi chú bài giảng | ba câu chỉ có ở ghi chú diễn giả B03, B05B, X01B | sửa | Thuật toán 08.23 (khóa lặp không đổi mảng), Ví dụ 08.12 (hai bit của 29 do hai khóa khác nhau đặt), Bài tập 08.13 (a) |

#### Quyết định cho các đề xuất chung còn lại của bản đánh giá (G2)

| Đề xuất (mục "Những điểm ưu tiên" và phần cuối bản đánh giá) | Quyết định | Thực hiện |
|---|---|---|
| Sơ đồ so sánh băm cố định với rút số ngẫu nhiên liên tục (slide 15–17) | một phần, bằng chữ | K02 "$h$ được chọn ngẫu nhiên một lần trước dòng, rồi cố định"; R01 "khác ở chỗ $j$ rút lại ở mỗi vị trí"; Nhận xét 08.11 của ghi chú nối hai cơ chế. Không thêm hình riêng: K02 đã có hình băm, R06 có `reservoir-step.svg`; thêm trang sẽ vượt 120 phút |
| Bảng so sánh cấu hình theo bit/khóa, xác suất dương giả, chi phí truy vấn (slide 44–45) | một phần | B11 thay số $p(5)$, $p(6)$ và đường cong có nhãn hai vùng; B12 giữ dạng câu hỏi ($2\cdot10^9$ địa chỉ) với lời giải trong ghi chú — bảng hai kịch bản trên mặt trang sẽ lộ lời giải; định cỡ ngược ở ghi chú C05 và Nhận xét 08.31 |
| Hồ chứa cho mẫu không hoàn lại đều trên mọi tập con cỡ $s$ | chấp nhận ở ghi chú | Mệnh đề 08.18 (có từ lượt trước); ghi chú diễn giả R05 và R09 ($\Pr[\text{không bộ nào của An}]\approx0{,}347$ dùng tính chất này); C02 trỏ tới |
| Ba hoạt động tại lớp: chạy tay vết hồ chứa, tự tính dương giả của 29, tự suy ra $k^*$ | chấp nhận | R03 (vết hai ô, trang riêng), B05A (câu hỏi tự tính trước trang lời giải B05B), X04 → X04B → X04C (đề, gợi ý, lời giải hai bước) |
| Chia thành hai buổi 90 phút | bác bỏ | 120 phút giảng + 60 phút thực hành trong cùng HTML |

#### Lỗi và điểm lệch của chính bản đánh giá (không đưa vào deck)

1. Slide 41: lý do của xấp xỉ $q^k$ "các vị trí truy vấn có thể trùng nhau" sai; khi biết $X$, xác suất qua lọc đúng bằng $(X/n)^k$ kể cả khi vị trí trùng; sai số đến từ thay $\mathbb E[(X/n)^k]$ bằng $(\mathbb E X/n)^k$ (Jensen: $p_{FP}\ge q^k$); $\mathbb E[(X/n)^k]$ là biểu thức chính xác dưới mô hình, không phải "chính xác hơn".
2. Slide 43: $\ell(k)$ trùng ký hiệu đã dùng; "Ý nghĩa rất đẹp" là câu khen; "slide 58" là dẫn chiếu số trang.
3. Slide 47, 50: "độc lập với lịch sử" mơ hồ (đã đổi thành "độc lập với các lần rút trước"); "không xóa bit cần thiết" thiếu chính xác — đặt bất kỳ bit nào về 0 cũng có thể gây âm giả.
4. Slide 51: mục tiêu 1% với $k=7$ nguyên cho $p(7)\approx1{,}004\%$, hơi vượt; 10 bit/khóa cho $0{,}82\%$ (đã ghi ở ghi chú C05 và Nhận xét 08.31).
5. Slide 29: "mô hình RAM chuẩn" lệch mô hình đếm của bài.
6. Slide 32: MMDS ghi địa chỉ "20 bytes or more", nên "từ 20 GB".
7. Slide 17: "hàm băm đủ đều" mơ hồ; giả thiết đúng: với mỗi khóa $K$, $h(K)$ đều trên $\{0,\ldots,b-1\}$ theo cách chọn $h$.
8. Slide 37: giả mã thiếu tham số $k$.
9. Slide 46: gán cho phần mở đầu câu hỏi "Vì sao…?" mà deck không có.
10. Bảng định hướng chung: "mỗi vị trí có xác suất $s/r$" thiếu $r\ge s$.
11. Slide 16: ví dụ 30% lệch tỷ lệ $1/10$ thống nhất của bài.
12. Thời lượng hai buổi 90 phút trái quy định.
13. Giọng văn ("Tôi đề xuất", "Hãy", "rất quan trọng", "cực kỳ quan trọng") không đưa vào mặt trang hay ghi chú diễn giả.

Mọi số khác của bản đánh giá khớp phép tính lại của tác tử lập kế hoạch và các tác tử độ chính xác.

#### Kiểm định cuối của lượt bản đánh giá

Tác tử kiểm định độc lập (`final-verify-08-guide.md`): deck 64 trang đạt danh mục `slide_authoring_standard.md` (không vượt khung, không `.katex-error`, không lỗi console hay mạng ngoài, trang tiêu đề mạch khớp `#/N`, không `fragment`, không KaTeX trong tiêu đề, năm SVG mới đủ `role`/`title`/`desc`, chữ ≥ 22 px trừ chỉ số dưới; năm trang trên 60 âm tiết đều có ngoại lệ trần 80); thời lượng 120 + 60 phút cộng đúng; ghi chú bài giảng vẫn đạt §"Kiểm định ghi chú bài giảng" (17 mã chủ đề, bộ đếm liên tục, dẫn chiếu đúng, Welford ghi là bổ sung ngoài nguồn chính, hiển thị sạch ở ba khổ); không phát hiện chặn bàn giao hay nghiêm trọng; G1–G5 đã xử lý trước commit.

Kiểm của điều phối viên trước commit mạch 7: đọc diff deck, SVG, ghi chú, planning; `check08.py` toàn deck 64 trang ở 1600×900 và 390×844: 0 lỗi, 0 `.katex-error`, 0 mạng ngoài, 0 vượt khung, không dòng > 20 âm tiết; ghi chú X01B 171 âm tiết (lời giải, dưới 250). Trình xem ghi chú ở ba khổ: không lỗi. `git diff --check` sạch.

## Tổng kết lượt biên tập theo bản đánh giá giảng dạy (2026-10-28)

- Bảy commit: d770f33 (bản đánh giá, mạch 1–2), 1f4667e (3), 0079f23 (4), ad2abb7 (5), bf23b6c (6) và commit mạch 7.
- Deck 58 → 64 trang (A07, B05A, X01B, X02B, X03B, X04C); phần giảng 120 phút, thực hành 60 phút; vẫn 7 mạch.
- Hình mới: `trang-thai-cap-nhat.svg`, `cay-hai-bo-do-thi.svg`, `bloom-11bit-mang.svg`, `phi-tieu-8-bia.svg`, `chia-mang-bit.svg`; sửa `fpr-curve.svg`; không raster.
- Ghi chú bài giảng 24 159 → 26 270 âm tiết; không thêm khối đánh số; liên kết trên index giữ nguyên.

## Trang bài toán đầu mạch (2026-10-29)

Yêu cầu người dùng (2026-10-29): "với mỗi mạch, sau slide tiêu đề nên có một slide nêu vấn đề/bài toán, có minh hoạ trực quan để làm rõ vấn đề cần giải quyết".

Tác tử (Opus 5.5, effort high, `general-purpose`, tiếp tục bằng `SendMessage`): lập kế hoạch (`plan-problem-08.md`, scratchpad; chấp nhận), biên tập deck, người viết ghi chú, rà lại độ chính xác (`recheck-acc-p.md`), rà lại mạch và sinh viên (`recheck-story-p.md`).

| Mạch | Trang bài toán ngay sau trang tiêu đề | Hình | Chỉnh trang kế tiếp |
|---|---|---|---|
| 2 | A08 (mới) "Truy vấn trên dòng cảm biến": Nhu cầu, dòng $1,5,2,7,4,0,3,5$, giả thiết một lượt và bộ nhớ nhỏ hơn lịch sử | `bai-toan-cam-bien.svg`: lưới ba truy vấn × tám thời điểm toàn dấu "?", cột lịch sử 3,5 TB mỗi ngày tăng theo $r$ so với bộ nhớ cố định | A05 đổi tiêu đề "Ví dụ: trạng thái của ba truy vấn", bỏ phần trùng |
| 3 | K10 (mới) "Tỷ lệ truy vấn lặp trên mẫu": Nhu cầu, định nghĩa tỷ lệ lặp, câu hỏi "giữ $1/10$ nào" | `bai-toan-ty-le-lap.svg`: dòng năm bộ (ba bộ của An đậm), ô "tỷ lệ lặp 1/2", thanh dòng so với phần lưu được tỷ lệ 10 : 1 | K01 rút hai dòng đầu thành một dòng phương án |
| 4 | R00 (giữ, thêm hình) | `bai-toan-mau-co-dinh.svg`: dòng a x c y z k c, xác suất cần $2/5$, $2/7$, hồ hai ô "?" | — |
| 5 | B00 (giữ, thêm hình) | `bai-toan-loc-thu.svg`: hai cột tỷ lệ 20 : 1 (≥ 20 GB so với 1 GB), luồng thư → "địa chỉ ∈ S?" → tra đĩa quá chậm | — |
| 6 | C06 (mới) "Hai dòng và ba câu hỏi": chỉ "Câu hỏi:" — không lộ lời giải, không khái niệm mới | `hai-dong-ba-cau-hoi.svg`: dòng truy vấn và dòng thư, ba câu hỏi đánh số | C01 bỏ dòng mở trùng; gạch đầu dòng mẫu từng bộ nêu "ba bộ của An" cho $1/29$ |
| 7 | X01 (giữ đề nguyên văn MMDS, thêm hình) | `grades-hai-truong.svg`: hai trường cùng mã học phần CS101 và mã sinh viên 123 | — |

"Bài toán:" không thuộc danh sách tiền tố tiêu đề cho phép, nên tiêu đề trang mới là cụm danh từ. Deck 64 → 67 trang; `#/2`…`#/7` không đổi; phần giảng 120 phút (thêm A08 1,5, K10 1,5, C06 1; bớt 4 phút ở A05, A00, K01, K01B, R09, B03, C01), thực hành 60 phút. Ghi chú bài giảng: sáu hình chèn ở đầu Mục 1, Mục 2, §3.1, §4.1, Mục 5 và đề Bài tập 08.13, mỗi hình có đoạn đọc hình và nguồn số liệu; không khối đánh số mới; 27 265 âm tiết.

| Vai | Mức độ | Trang chiếu / vị trí | Vấn đề | Quyết định | Xử lý |
|---|---|---|---|---|---|
| mạch | nhẹ | K10, R00, B00, C06 | chữ trên trang lặp nhãn trong hình | sửa | rút: K10 53, R00 51, B00 29, C06 16 âm tiết |
| mạch | nhẹ | K10 | dòng "An: tỷ lệ lặp 1/2" nên là định nghĩa | sửa | "Tỷ lệ lặp: số truy vấn gõ lại chia cho số truy vấn khác nhau; với An là $1/2$." |
| độ chính xác | nhẹ | C01 | $1/29$ thiếu điều kiện trên mặt trang | sửa | "Mẫu từng bộ, với ba bộ của An: tỷ số hai số đếm kỳ vọng $1/29\ne1/2$." (74 âm tiết, trần 80) |
| mạch | nhẹ | K10 | tô đậm bộ của An gợi ý rất nhẹ hướng giải | giữ | cần để đọc tỷ lệ lặp của An trên hình |

Tác tử độ chính xác kiểm nguồn (MMDS §4.1.2 tr.133, §4.2.1 tr.136, §4.3.1 tr.139, Ex.4.2.1; slide Streams 1 tr.18), tỷ lệ vẽ (200 : 10, 700 : 70) và khớp hình–chữ–alt: không phát hiện từ mức trung bình trở lên. Tác tử mạch xác nhận mỗi mạch 2–7 có đúng một trang bài toán ngay sau trang tiêu đề, hình không lộ lời giải, trang kế tiếp không lặp.

Kiểm của điều phối viên: đọc diff; ảnh đã tự xem A08, K10, B00, C06 (1600×900); `check08.py` toàn deck 67 trang ở 1600×900 và 390×844: 0 lỗi console/trang, 0 `.katex-error`, 0 mạng ngoài, 0 vượt khung, không dòng > 20 âm tiết; năm trang trên 60 âm tiết đều có ngoại lệ trần 80 (P01 72, C00 74, C03 61, C01 74, X01 68). Trình xem ghi chú ở 1440×900, 390×844, in: 0 `.katex-error`, không lỗi, 20 hình tải được. `git diff --check` sạch.

## Nghĩa của giữ và bỏ trên K01 (2026-10-29)

Phản hồi người dùng về K01 "Ví dụ: ba bộ truy vấn của An": "giữ với bỏ nghĩa là gì, slide chưa rõ".

| Tác tử | Vai trò | Loại, mô hình, effort | Quyết định của điều phối viên |
|---|---|---|---|
| biên tập (một tác tử, hai lượt qua SendMessage) | sửa K01, K10, `bai-toan-ty-le-lap.svg`, ghi chú §2 và §2.1, storyboard | Agent general-purpose, opus, high | chấp nhận sau lượt hai |
| rà lại | độ chính xác, mạch K10 → K01 → K09 → K01B, no-ai-slop Detect | Agent general-purpose, opus, high | chấp nhận cả 6 phát hiện |

Thay đổi: K01 nêu cơ chế rút số cho từng bộ, phạm vi "xét hai bộ “đồ thị” của An" và dòng **Quy ước:** "số $0$ thì giữ, tức ghi bộ vào mẫu; số khác thì bỏ, tức không ghi vào mẫu." (27 → 46 âm tiết, dưới trần 60, lý do ghi ở storyboard). K10 hỏi "lưu $1/10$ nào vào mẫu" để "giữ" được định nghĩa ở K01. Ghi chú bài giảng §2.1 thêm định nghĩa giữ/bỏ khớp Định nghĩa 08.1 (bộ bị bỏ không vào bộ nhớ làm việc; đọc một lần, kho lưu trữ không được đọc để trả lời).

| mức độ | vị trí | vấn đề | trạng thái |
|---|---|---|---|
| trung bình | K01 | bản sửa đầu bỏ dòng nêu phạm vi hai bộ "đồ thị" | đã sửa |
| trung bình | ghi chú §2.1 | câu mới lệch Định nghĩa 08.1 (kho lưu trữ; mẫu ≠ bộ nhớ làm việc) | đã sửa |
| nhẹ | K01 Quy ước | hai vế đổi động từ "ghi vào mẫu"/"không được lưu" | đã sửa |
| nhẹ | K01 ghi chú GV | "độc lập nên bốn lá" sai quan hệ nhân quả | đã sửa |
| nhẹ | K01 ghi chú GV | "mẫu thường thấy" mơ hồ | đã sửa, dùng $18/19$ |
| nhẹ | K10 ghi chú, storyboard | "cách giữ từng bộ"; khẳng định "giữ xuất hiện lần đầu ở K01" | đã sửa |

Kiểm tra: `check08.py` toàn deck 67 trang không lỗi console, KaTeX, mạng ngoài, tràn khung; điều phối viên xem ảnh K01, K10 ở 1600×900 và K01 ở 390×844. `notecheck08.py`: viewer ở 1440×900, 390×844 và in không lỗi KaTeX, không lỗi console, không tràn ngang trang. `git diff --check` sạch.

## Mạch 3 giải thích kỹ hơn (2026-10-29)

Phản hồi người dùng: "mạch "Lấy mẫu theo khóa" vẫn khó hiểu, cần giải thích kĩ hơn".

| Tác tử | Vai trò | Loại, mô hình, effort | Quyết định của điều phối viên |
|---|---|---|---|
| đọc theo góc nhìn sinh viên | chẩn đoán chỗ vấp (chỉ đọc) | Agent general-purpose, opus, high | chấp nhận; 5 nghiêm trọng, 8 trung bình, 6 nhẹ dùng làm danh sách việc |
| lập kế hoạch, sau đó biên tập (một tác tử, nhiều lượt qua SendMessage) | kế hoạch trang; sửa deck, SVG, CSS, ghi chú, storyboard, outline | Agent general-purpose, opus, high | kế hoạch chấp nhận kèm điều chỉnh; mỗi lượt sửa được điều phối viên kiểm diff và ảnh |
| rà độ chính xác (hai lượt) | số liệu, xác suất, MMDS | Agent general-purpose, opus, high | chấp nhận các phát hiện |
| rà mạch, sinh viên, no-ai-slop Detect | vai trò/kết nối, mật độ, văn phong | Agent general-purpose, opus, high | chấp nhận, trừ một đề xuất bị bác |

Thay đổi chính: mạch 3 từ 11 lên 15 trang (deck 67 → 71). Thêm K11 (đếm trên 100 người như An, $1/29$), K12 (chọn hàm $h_\omega(\text{tên})=(\text{mã}+\omega)\bmod10$ trước dòng; xác suất theo phép chọn hàm), K13 (khóa, ngăn, ngưỡng; hình mới `ngan-va-nguong.svg`; ví dụ $a=3$), K14 (vết $a=5$ trên năm bộ, tỷ lệ lặp đúng trên mẫu). Sửa KT, K10, K01, K09, K01B, K02, K04, K05, K06, K07; P01, P04, C06. Đại lượng ước lượng là tỷ lệ lặp của người dùng điển hình (MMDS §4.2.1). Truy vấn mẫu "băm" đổi thành "đệ quy" ở deck, ba SVG và ghi chú. Thời gian: mạch 3 24,5 → 27 phút; R01, B04, B09, B11, C03 mỗi trang bớt 0,5; tổng 120 + 60. CSS: thêm `table.stream-even` và `.stream-pick` trong khối Bài 08, phạm vi `.lecture-stream`, chỉ K12 dùng; không deck khác bị ảnh hưởng. Ghi chú bài giảng §2 đồng bộ (27 325 → 28 751 token), không thêm khối đánh số.

Quyết định đổi so với lượt trước: dùng 30% ($a=3$) và thanh 10 ngăn làm bước tổng quát (trước đây bác khi dùng thay ví dụ xuyên suốt); dòng "$h$ được chọn ngẫu nhiên một lần trước dòng" chuyển từ K02 sang K12 và mở rộng thành ví dụ; câu hạ ngưỡng ở K07 chuyển vào ghi chú; câu hỏi "bảng tăng theo…" ở K01B chuyển vào ghi chú GV.

| mức độ | nguồn | vị trí | vấn đề | trạng thái |
|---|---|---|---|---|
| nghiêm trọng | sinh viên | K01B, K02, K05 | chưa kiểm rằng lấy mẫu theo người sửa được sai lệch | đã sửa (K01B Diễn giải, K14) |
| nghiêm trọng | sinh viên | KT, K10, K06 | "tỷ lệ của mỗi người" không ước lượng được cho người bị bỏ | đã sửa: người dùng điển hình |
| nghiêm trọng | sinh viên | K04, K05 | "đều theo cách chọn $h$" không có trực quan | đã sửa (K12) |
| nghiêm trọng | sinh viên | K09 | $1/29$ không có cách đọc | đã sửa (K11, nhãn tử/mẫu) |
| nghiêm trọng | sinh viên | K04, K06 | khóa dùng trước định nghĩa | đã sửa (K13 trước K04) |
| trung bình | sinh viên | K04, K02, K01→K01B, K09→K01B, A06→K10, P01/K07/K08, K07, K05 | $a,b$ không gắn ví dụ; lý do bỏ bảng; đổi đơn vị rút; chẩn đoán; cỡ mẫu; hạ ngưỡng đột ngột; phản ví dụ | đã sửa (A06→K10 chỉ ở ghi chú GV; phản ví dụ K05 ở ghi chú GV) |
| nghiêm trọng | độ chính xác | ghi chú sau Mệnh đề 08.10, GV K05, K14 | "người được giữ là mẫu ngẫu nhiên, đại diện" vượt giả thiết đều theo từng khóa | đã sửa: kỳ vọng tổng/(a/b); đại diện từng lần chạy cần thêm độc lập từng cặp |
| trung bình | độ chính xác | ghi chú ~dòng 547 | "cần" độc lập; ví dụ An–Bình–Chi sai chiều | đã sửa: độc lập từng cặp là đủ; điểm yếu $h_\omega$ là cùng số dư |
| trung bình | độ chính xác (lượt 2) | §2.1, K02, K07, GV K01/K02/K07 | gọi mẫu là "đầu ra ghi nối tiếp" trái Định nghĩa 08.1, Nhận xét 08.4 | đã sửa: mẫu là phần trạng thái tăng theo dòng trong ngân sách $1/10$; trạng thái quyết định cỡ hằng; bảng là trạng thái thêm ngoài ngân sách |
| trung bình | mạch | K02↔K07 | lý do bỏ bảng mâu thuẫn với cỡ mẫu | đã sửa (cùng mục trên) |
| trung bình | mạch | K14, K12, K02→K12, K13, K01B, K06 | ý nghĩa người dùng điển hình; "mã"; câu nối; K13 quá tải; K01B 61; K06 64 | đã sửa; định nghĩa khóa giữ ở K13 (K02, K01B không còn chỗ), K06 ngoại lệ bảng so sánh 63 ≤ 80, K12 bảng giá trị 6 dòng theo check08 |
| nhẹ | cả hai | nhiều trang | 17 điểm nhẹ | đã sửa, trừ: "dùng $a=5$ cho K13" bác (giữ $a=3$ theo ví dụ 30% MMDS; K14 cần $a=5$ để Chi được giữ); chữ ký K04 giữ (dòng Đầu vào đã ghi miền $h$) |

Kiểm tra: `check08.py` toàn deck 71 trang, 1600×900 và 390×844: không lỗi console, KaTeX, mạng ngoài, tràn khung; số trang tiêu đề mạch khớp `#/N`. Mạch 3: mọi trang ≤ 60 âm tiết trừ K06 (63, ngoại lệ bảng so sánh), ≤ 20 âm tiết/dòng. Điều phối viên xem ảnh K11, K12 (cả 390), K13, K14, K02, K01. `notecheck08.py`: viewer 1440×900, 390×844, in: 0 lỗi. `git diff --check` sạch.

## Động lực và khó khăn của mạch 3 (2026-10-29)

Phản hồi người dùng: "vấn đề ở đây là 'tại sao phải giải quyết vấn đề đó', động lực để giải bài toán đó là gì, khó khăn chính ở đâu?"

| Tác tử | Vai trò | Loại, mô hình, effort | Quyết định |
|---|---|---|---|
| biên tập (hai lượt qua SendMessage) | thêm K15, sửa KT, K10, K02, hai SVG, đoạn mở Mục 2 ghi chú, storyboard, outline | Agent general-purpose, opus, high | chấp nhận sau lượt hai; bác của tác tử về thuật ngữ "truy vấn tùy ý" được chấp nhận (giữ "truy vấn tức thời" đã định nghĩa ở A00) |
| rà lại gộp (độ chính xác + mạch/sinh viên + no-ai-slop Detect) | KT, K15, K10, K02, Mục 2 | Agent general-purpose, opus, high | chấp nhận cả 13 phát hiện |

Thay đổi: K15 "Mẫu cho truy vấn tức thời" (mới, hình `mau-truy-van-tuc-thoi.svg`): truy vấn thường trực có trạng thái riêng cỡ hằng; nhu cầu nghiên cứu người dùng điển hình bằng truy vấn tức thời chưa biết khi bộ đến (MMDS §4.1.3, §4.2.1); không lưu được cả dòng nên cần mẫu $1/10$ đại diện. K10: khó khăn chính (hai bản "đồ thị" ở $r=1$, $r=4$; bộ $r=1$ phải quyết định khi đến vì giữ tạm là lưu cả dòng). K02: mâu thuẫn "cùng người cùng quyết định, không lưu nhãn theo người". Ghi chú bài giảng: đoạn động lực (có cửa sổ trượt §4.1.3 vượt ngân sách) và đoạn "Khó khăn chính". Deck 71 → 72; mạch 3 vẫn 27 phút (K15 +1,5; K01B, K09, K05 mỗi trang −0,5).

| mức độ | vị trí | vấn đề | trạng thái |
|---|---|---|---|
| nghiêm trọng | K15 Nhắc lại | "truy vấn biết trước có trạng thái cỡ hằng" khái quát quá (A06) | đã sửa: truy vấn thường trực như giá trị lớn nhất, phương sai |
| trung bình | hình K15 | "số người gõ mỗi truy vấn" cần khóa truy vấn | đã sửa: số truy vấn của mỗi người trong tháng |
| trung bình | K15 dòng cuối; ghi chú | "giữ mẫu đại diện" như đã đạt; "cách còn lại" bỏ qua cửa sổ trượt | đã sửa ("cần mẫu"; câu cửa sổ trượt); cụm "trong ngân sách" để ở ghi chú GV vì dòng vượt 20 âm tiết |
| trung bình | K10 | dòng mặt trang lặp hình | đã sửa: dòng nêu lý do |
| trung bình | K02 | mất ý "tăng theo số người dùng" | đã sửa (hai dòng; "Nhắc lại Bài 02" vào câu "Tương tự…" và ghi chú GV) |
| trung bình | ghi chú | "mọi câu hỏi đến sau mọi quyết định" sai thời điểm | đã sửa |
| nhẹ | ghi chú, K15, KT, K10, storyboard | giọng "ta", lặp cuối Mục 1, siêu diễn ngôn, thiếu mục đích, trùng lặp, thiếu nguồn §4.2.4, quy ước đếm | đã sửa |

Kiểm tra: `check08.py` 72 trang không lỗi; KT `#/3/1`, K15 `#/3/2`; K15 56, K10 58, K02 48 âm tiết (đếm cả nhãn), ghi chú GV ≤ 150. Điều phối viên xem ảnh K15, K10, K02 ở 1600×900. `notecheck08.py` ba khổ 0 lỗi. `git diff --check` sạch.

## Động lực và khó khăn của mạch 4 (2026-10-29)

Yêu cầu người dùng: "các mạch khác cũng xử lý tương tự" (ba câu: vì sao phải giải, động lực, khó khăn chính trên mặt trang đầu mạch).

| Tác tử | Vai trò | Loại, mô hình, effort | Quyết định |
|---|---|---|---|
| lập kế hoạch mạch 4, sau đó biên tập (SendMessage) | kế hoạch; sửa RT, R00, R10 mới, R01, SVG `bai-toan-mau-co-dinh.svg`, ghi chú Mục 3, storyboard, outline | Agent general-purpose, opus, high | kế hoạch chấp nhận kèm 7 quyết định (`decisions-strand4-motivation`); bản sửa chấp nhận sau lượt hai |
| rà lại gộp (độ chính xác + mạch/sinh viên + no-ai-slop Detect) | RT, R00, R10, R01, Mục 3 | Agent general-purpose, opus, high | 0 chặn, 0 nghiêm trọng, 4 trung bình, 10 nhẹ: chấp nhận tất cả |

Thay đổi: R00 nêu giới hạn kế thừa (cỡ kỳ vọng $ar/b$; vài trăm triệu bộ mỗi ngày với $1/10$ thêm vài chục triệu bộ mỗi ngày, MMDS §4.1.2, §4.2.4), nhu cầu ($s/r$ ở mọi $r\ge s$) và hai ứng dụng (vị trí cho ước lượng mômen §4.5.5; một hồ mỗi khóa không quá $s$ bộ, khung tr.150). R10 "Ví dụ: ba cách giữ mẫu hai ô" (mới): lưu cả dòng, giữ 2 phần tử đầu, giữ với xác suất $2/5$ ($\Pr[N\ne2]\approx0{,}65$ ở $r=5$, $0{,}74$ ở $r=7$); khó khăn chính: mục tiêu $s/r$ giảm sau mỗi phần tử, độ dài dòng chưa biết, chỉ $s$ ô và bộ đếm $r$; phần tử đã giữ phải có lúc bị bỏ. Ghi chú bài giảng: ba đoạn mở Mục 3 (giới hạn kế thừa, ứng dụng, "Khó khăn chính nằm ở …"), Ví dụ 08.8 thêm cách 2 và 3. Deck 72 → 73; mạch 4 vẫn 24 phút (R10 +2; R01, R03, R04, R06 mỗi trang −0,5).

| mức độ | vị trí | vấn đề | trạng thái |
|---|---|---|---|
| trung bình | R10 | $\lvert W\rvert>2$ trái hình "hồ W: 2 ô", deck/ghi chú khác ký hiệu | đã sửa: $N$ định nghĩa trên trang |
| trung bình | R10, ghi chú | "$r$ chưa biết", "chỉ với $s$ ô" bỏ sót bộ đếm | đã sửa |
| trung bình | R00 | "chặn mỗi khóa ở $s$ ô" đọc như cỡ hằng tổng | đã sửa: một hồ mỗi khóa |
| trung bình | R00 | "Nhắc lại" đưa số mới | đã sửa: nêu phép tính |
| nhẹ | R10, R00 hình, ghi chú GV RT/R00/R10, ghi chú bài giảng | 10 điểm (đúng/sai từng ô, câu kết, nhãn "cần", âm tiết ghi chú, "một dạng của…", "khóa vượt ngân sách", chủ ngữ tài liệu, xác suất có mặt, "tối đa $s$ mỗi khóa") | đã sửa; R10 giữ hai dòng sau bảng vì gộp vượt 20 âm tiết/dòng |

Mật độ: R00 58, R10 78 (bảng so sánh, trần 80, ngoại lệ ghi storyboard), RT 40. Kiểm tra: `check08.py` 73 trang không lỗi; RT `#/4/1`, R10 `#/4/3`; `notecheck08.py` ba khổ 0 lỗi; điều phối viên xem ảnh R00, R10 1600×900. `git diff --check` sạch.

## Động lực và khó khăn của mạch 2 (2026-10-29)

Yêu cầu người dùng: "các mạch khác cũng xử lý tương tự".

| Tác tử | Vai trò | Loại, mô hình, effort | Quyết định |
|---|---|---|---|
| lập kế hoạch mạch 2 (kèm kiểm nhẹ mạch 1, 6, 7), sau đó biên tập (SendMessage) | kế hoạch; sửa A08, ghi chú GV AT, A08, A06, P00, C06; ghi chú Mục 1; storyboard, outline | Agent general-purpose, opus, high | kế hoạch chấp nhận toàn bộ (`decisions-strand2-motivation`); bản sửa chấp nhận sau lượt hai |
| rà lại gộp (độ chính xác + mạch/sinh viên + no-ai-slop Detect) | P01, AT, A08, A05, A00, A06, KT, K15, Mục 1 | Agent general-purpose, opus, high | 0 chặn, 0 nghiêm trọng, 3 trung bình, 10 nhẹ: chấp nhận tất cả |

Thay đổi: A08 "Truy vấn trên dòng cảm biến": Nhắc lại Bài 02 (tổng và số đếm trên tệp đọc lại được); Nhu cầu tìm hiểu đại dương qua độ cao mặt biển (MMDS §4.1.2); mỗi dòng 10 số mỗi giây, ba truy vấn trên hình; khó khăn: trả lời dùng số đã qua, giữ hết một triệu dòng vượt bộ nhớ, đọc kho lưu trữ quá chậm (§4.1.1). Bỏ dòng "Giả thiết:" (A00 phát biểu hình thức) và các chữ lặp hình. Ghi chú GV nói rõ học phần ghép ba truy vấn của Ví dụ 4.1 (cảm biến nhiệt độ, một số mỗi giờ) lên dòng độ cao mặt biển. Ghi chú bài giảng Mục 1: đoạn động lực (MMDS tr.131, §4.1.1, §4.1.2: cảm biến, truy vấn tìm kiếm, lượt nhấp) và đoạn "Khó khăn chính nằm ở …" (phép đếm $3{,}73\cdot10^{11}$ so với $1{,}7\cdot10^6$, do học phần tính). Ghi chú GV P00, C06 đồng bộ với mạch 3, 4 mới; mạch 1, 6, 7 không đổi mặt trang. Mạch 2 vẫn 13 phút (A08 +0,5; A02 −0,5). Lệch có chủ ý: trang bài toán mở bằng "Nhắc lại:" (tiền lệ K15, R00).

| mức độ | vị trí | vấn đề | trạng thái |
|---|---|---|---|
| trung bình | A08, ghi chú | ghép Ví dụ 4.1 (nhiệt độ, mỗi giờ) với dòng độ cao không nói rõ | đã sửa |
| trung bình | ghi chú bài giảng | "tỷ lệ nhấp" dịch sai "click rate" | đã sửa: số lượt nhấp tăng đột ngột |
| trung bình | ghi chú bài giảng | "giả thiết đó" quy chiếu sai | đã sửa |
| nhẹ | A08, ghi chú GV A08/A06, ghi chú bài giảng, storyboard | 10 điểm (chủ ngữ "một triệu dòng", câu mạnh hơn sách, tên "(tổng, số lượng)", lặp số liệu, câu chung chung, "được đặt", chủ ngữ tài liệu, chuỗi lý do) | đã sửa |

Kiểm tra: `check08.py` 73 trang không lỗi; AT `#/2/1`; A08 57 âm tiết (4 dòng, dài nhất 20), ghi chú GV 150. `notecheck08.py` ba khổ 0 lỗi. Điều phối viên xem ảnh A08 1600×900 và đối chiếu trích "billions of clicks" (§4.1.2). `git diff --check` sạch.

## Động lực và khó khăn của mạch 5 (2026-10-29)

Yêu cầu người dùng: "các mạch khác cũng xử lý tương tự".

| Tác tử | Vai trò | Loại, mô hình, effort | Quyết định |
|---|---|---|---|
| lập kế hoạch mạch 5, sau đó biên tập (SendMessage) | kế hoạch; sửa BT, B00 (+ `bai-toan-loc-thu.svg`), B13 mới, B02, ghi chú GV B01; ghi chú Mục 4; storyboard, outline | Agent general-purpose, opus, high | kế hoạch chấp nhận kèm 7 quyết định (`decisions-strand5-motivation`); bản sửa chấp nhận sau lượt hai |
| rà lại gộp (độ chính xác + mạch/sinh viên + no-ai-slop Detect) | R09, BT, B00, B13, B02, B05, B01, Mục 4–4.2 | Agent general-purpose, opus, high | 0 chặn, 0 nghiêm trọng, 5 trung bình, 12 nhẹ: chấp nhận tất cả; riêng đề xuất thêm lập luận đếm "bất khả" vào ghi chú GV B13 bị bác (giữ quyết định không khẳng định bất khả) |

Thay đổi: BT dòng dẫn nêu khó khăn trước giải pháp ("Muốn lọc trong bộ nhớ nhỏ hơn tập nhiều lần, phải cho phép nhận nhầm …"). B00: Nhắc lại lấy mẫu được bỏ phần lớn bộ; Nhu cầu chặn thư rác theo danh sách tin cậy $S$; hình (nhãn "bảng lưu S") cho bảng lưu và tra đĩa; dòng cuối: lấy mẫu $1/20$ của $S$ vẫn buộc tra đĩa (lập luận của học phần, cận trên, ghi trong ghi chú GV). B13 "Lỗi một phía của bộ lọc" (mới): 8 bit mỗi địa chỉ so với từ 160 bit; Nhu cầu "chắc chắn không thuộc" luôn đúng; bảng 2×2 so mẫu $1/20$ với bộ lọc cần (sai ngược chiều); đặt tên lỗi một phía (one-sided error). B02: một hàm băm, 8 bit mỗi địa chỉ, xác suất qua bộ lọc chưa đến $1/8$ ($1-e^{-1/8}\approx0{,}1175$). Ghi chú bài giảng Mục 4: đoạn động lực (MMDS §4.3 tr.139, 80% là số sách dẫn lại, publish–subscribe, quảng cáo) và đoạn "Khó khăn chính" (ba cách trực tiếp, §4.4.1 tr.142 trong ngữ cảnh đếm phần tử phân biệt, lỗi một phía). Deck 73 → 74; mạch 5 vẫn 37,5 phút (B13 +1,5; B02, B01, B10 mỗi trang −0,5). Chương 31 032 token.

| mức độ | vị trí | vấn đề | trạng thái |
|---|---|---|---|
| trung bình | ghi chú GV B00, ghi chú, storyboard | §4.4.1 trích tr.143, thiếu ngữ cảnh | đã sửa: tr.142, bài toán đếm phần tử phân biệt |
| trung bình | tài liệu tham khảo ghi chú | gán Bài tập 08.10–08.12 nhầm cho §4.4.1 | đã sửa |
| trung bình | BT | "phải cho phép nhận nhầm" quá rộng | đã sửa: "trong bộ nhớ nhỏ hơn tập nhiều lần" |
| trung bình | B00 | dòng cuối không nối "Nhắc lại", "địa chỉ không thấy" mơ hồ | đã sửa (hai dòng) |
| trung bình | B13 | chỉ có chữ, ý "sai ngược chiều" chỉ ở ghi chú | đã sửa: bảng 2×2 |
| nhẹ | B13, B02, ghi chú GV B13/B01, ghi chú bài giảng | 12 điểm ("thường dài", phép chia 8 bit, đặt tên lỗi một phía, xác suất cho một địa chỉ, câu điều hướng, "Mục 4.5–4.7", "hơi ít hơn 1/8", 19/20 thư hợp lệ, "cái giá", độ dài chương, "dương giả (còn gọi là nhận nhầm)") | đã sửa |

Mật độ: BT 37, B00 58, B13 63 (bảng so sánh, trần 80, ngoại lệ ghi storyboard), B02 55. Kiểm tra: `check08.py` 74 trang không lỗi; `notecheck08.py` ba khổ 0 lỗi; điều phối viên xem ảnh B00, B13 1600×900, kiểm tham chiếu Ví dụ 08.14 và không còn "tr.143". `git diff --check` sạch.

## Sửa ghi chú theo chuẩn 2026-11 (đợt A4, giai đoạn 1, 2026-11-11)

Căn cứ: `prompt_fix_lecture_notes.md`; `AGENTS.md` §"Cấu trúc bắt buộc" mục 5, 6, 10. Điều phối viên: Claude Opus 5.5, effort high, không soạn hay rà.

### Tác tử (lấy từ lời gọi công cụ)

| Vai trò | Loại | Mô hình | Effort | Ghi |
|---|---|---|---|---|
| Rà văn phong (đợt duyệt toàn học phần, bản chưa đổi) | general-purpose | opus | high | không |
| Rà chuẩn giáo trình và kế hoạch tách bài tập; sau đó kiểm tra lại mạch, văn phong (hai lượt) | general-purpose | opus | high | không |
| Rà độ chính xác (ba lượt) | general-purpose | opus | high | không |
| Biên tập (ba vòng, SendMessage) | general-purpose | opus | high | ghi chú, `exercises.md` |

### Phát hiện và quyết định

| mức độ | vị trí | vấn đề | quyết định |
|---|---|---|---|
| nghiêm trọng | Ví dụ 08.14, sau Ví dụ 08.16, mục tham khảo, quy ước đọc | đính chính sách và trang chiếu trong thân bài | chấp nhận: xóa; ghi dưới đây |
| trung bình | khoảng 27 câu | câu nguồn gốc số liệu | chấp nhận: xóa hoặc "Giả sử …" |
| trung bình | toàn chương | bản đồ chủ đề; câu về vị thế ("Câu trả lời của chương đều có điều kiện", "chưa phải định nghĩa"); lời bàn nguồn, nguồn làm chủ ngữ | chấp nhận |
| trung bình | Bài tập 08.2 | gọi $d/(10u+19d)$ là tỷ số trên mẫu | chấp nhận: tỷ số hai số đếm kỳ vọng |
| trung bình | danh sách phương án ở Mục 2, 3, 4.1 | treo trên câu phủ định; câu "bước nào dùng giả thiết nào" bị xóa theo | chấp nhận: câu dẫn khẳng định; khôi phục câu |
| trung bình | Nhận xét 08.30 | gọi $p_{FP}$ là tỷ lệ | chấp nhận: xác suất của một địa chỉ cố định, số thư là kỳ vọng |
| nhẹ | ký hiệu $n$, $p$, $N$, $x$; tiên quyết (Chebyshev, luật số lớn, đơn điệu chặt, ký hiệu tiệm cận theo CLRS §3.2); phản ví dụ "đọc bit 7, bằng 0, và dừng"; Ví dụ 08.15 tính $p_{FP}$ bằng công thức cặp bit; Ví dụ 08.7 trước Thuật toán 08.13; Tình huống 08.3 thêm mô hình hóa và chi phí; mục tiêu 3 có bảo đảm không âm giả | chấp nhận |
| — | thêm câu vào Bài tập 08.3–08.5 để phủ mục tiêu con | bác bỏ: thêm dữ kiện tự dựng |
| — | bảng chi phí 4 cột cho 08.13, 08.16, 08.23, 08.24 | bác bỏ (nhẹ) |

Số liệu và chi tiết bị bỏ theo hàng đợi đã duyệt (không thuộc khối có số hiệu): tầng lọc $7/8$ và ý thêm máy (§4.4.1); "hàng tỷ lượt" Yahoo!; ví dụ $r=8$, 4 bit; chi tiết Welford (thiếu 129, $V_8=37{,}875$, sai số $1{,}3\cdot10^{-8}$); ước tính 80% thư rác.

Đính chính so với nguồn (chuyển khỏi ghi chú): MMDS Ví dụ 4.4 in $0{,}0493$ cho $k=2$, tính lại $(1-e^{-0{,}25})^2=0{,}048929$; trang chiếu MMDS Streams 2, tr.14 in $(1-e^{-1/6})^2=0{,}0235$ (công thức sai), trang chiếu CS246 2026 tr.32–33 đã sửa thành $(1-e^{-3/4})^6=0{,}0216$. Nguồn gốc số liệu chuyển khỏi ghi chú: các câu ở dòng 75, 112, 114, 247, 271, 333, 339, 349, 407, 428, 447, 453, 461, 623, 641, 734, 751, 947, 971, 1004, 1132, 1134, 1372, 1393 của bản trước sửa (commit trước `e5a5117`) ghi số liệu nào do người soạn dựng để tính tay; nguyên văn giữ trong lịch sử git.

### Kết quả kiểm tra

- Độ dài: ghi chú 31 037 → 26 628; `exercises.md` 2 356 (Bài tập 08.6–08.14 chuyển nguyên văn; hình của 08.11 chuyển từ gợi ý lên đề).
- Khối có số hiệu: 66 khối giữ số, loại và tên; 65 dẫn chiếu trong ghi chú và tệp bài tập trỏ tới khối có thật; 10 dẫn chiếu từ ghi chú và tệp bài tập Bài 09 tới Bài 08 còn đúng nghĩa.
- Grep: 0 "chưa phải", "Bản đồ chủ đề", "Bài này", "Mục này", "sách in", "do học phần"; `git diff --check` sạch.
- Trình duyệt (`http.server`, Playwright Chromium): ghi chú và `exercises.md` ở 1600×900, 390×844, 0 lỗi console, 0 request hỏng, 0 `.katex-error`, không tràn ngang, khối gập mở khi in.
- Giai đoạn 2: 08.6–08.9 và 08.14 là bài tự dựng; MMDS §4.1–4.3 chỉ có bốn bài (đã là 08.10–08.13). Dự kiến thay bằng BHK Bài 6.1 câu 2, 6.2, 6.3, 6.4 (giáo trình ghi chú dẫn làm nguồn) và bỏ 08.14.

## Tệp bài tập theo chuẩn 2026-11 (đợt A4, giai đoạn 2, 2026-11-11)

Căn cứ: `AGENTS.md` §"Cấu trúc bắt buộc" mục 10 và quyết định người dùng 2026-11-11 (bài tập chỉ lấy từ giáo trình). MMDS §4.1–4.3 chỉ có Bài 4.2.1, 4.3.1, 4.3.2, 4.3.3; năm bài tự dựng (08.6–08.9, 08.14) thay bằng bài BHK §6.6 (giáo trình ghi chú dẫn làm nguồn) và bỏ 08.14 (số cuối, không tạo khoảng trống).

### Tác tử (lấy từ lời gọi công cụ)

| Vai trò | Loại | Mô hình | Effort | Ghi |
|---|---|---|---|---|
| Đề xuất bài thay (tác tử rà chuẩn của giai đoạn 1) | general-purpose | opus | high | không |
| Soạn (tác tử biên tập của giai đoạn 1, SendMessage) | general-purpose | opus | high | `exercises.md`, dòng liên kết và tham khảo của ghi chú, `outline.md`, `storyboard.md` |
| Rà độ chính xác (hai lượt) | general-purpose | opus | high | không |
| Rà vai sinh viên năm hai | general-purpose | opus | high | không |
| Rà sư phạm và văn phong, `no-ai-slop` Detect | general-purpose | opus | high | không |

### Danh sách bài

| Bài | Nguồn | Mức | Mục tiêu |
|---|---|---|---|
| 08.6 | BHK Bài 6.3, §6.6, tr.204 (thay bài tự dựng) | nhận biết | 2 |
| 08.7 | BHK Bài 6.2, tr.204 (thay) | nhận biết | 2 |
| 08.12 | MMDS Bài 4.3.3 (mức "!!"), §4.3.4, tr.142 (recitation) | nhận biết | 3 |
| 08.8 | BHK Bài 6.1 câu 2, tr.204 (thay) | tính toán hoặc chứng minh | 2 |
| 08.9 | BHK Bài 6.4, tr.204 (thay) | tính toán hoặc chứng minh | 2 |
| 08.10 | MMDS Bài 4.3.1, §4.3.4, tr.141 (recitation) | tính toán hoặc chứng minh | 3 |
| 08.11 | MMDS Bài 4.3.2 (mức "!"), tr.141 (recitation) | tính toán hoặc chứng minh | 3 |
| 08.13 | MMDS Bài 4.2.1, §4.2.5, tr.138 (recitation) | vận dụng | 1 |

Bỏ: 08.14 (dựng từ phần văn của hộp "A General Stream-Sampling Problem", MMDS tr.150; ý hồ chứa theo khóa vẫn ở Nhận xét 08.21). Mục 5 của ghi chú (chọn cấu trúc theo câu hỏi) không có bài sách riêng; Bài tập 08.13 (MMDS 4.2.1) áp dụng quy trình ba bước của Mục 2.3. 08.12 trùng Định lý 08.28 và Hệ quả 08.29 nên xếp mức nhận biết, kiểm tra lại trên $n/m=10$ (chưa có trong ghi chú). Câu nguồn gốc dữ kiện trong 08.11 và 08.13 cũ ("U1, U2 là tên đặt chỗ", "mã 123 là ví dụ của học phần") đã bỏ; giả thiết của 08.11 viết thành "Giả sử $k$ chia hết $n$ và các hàm băm đều, độc lập".

### Phát hiện chính và quyết định

| mức độ | bài | vấn đề | quyết định |
|---|---|---|---|
| trung bình | 08.12 | đề là Định lý 08.28, sai mức | chấp nhận: mức nhận biết; kiểm tra lại $n/m=10$ ($p(6)\approx0{,}008436>p(7)\approx0{,}008194\ge2^{-k^*}\approx0{,}008193$) |
| trung bình | 08.8, 08.7 | gợi ý thay lời giải | chấp nhận: gợi ý bước mở đầu |
| trung bình | 08.6 | đề có/không, câu bên lề, dẫn sai Định nghĩa 08.8 | chấp nhận: động từ nhiệm vụ, cắt câu, chuyển mục tiêu 2 |
| trung bình | 08.13 | lời giải (a) vòng vo | chấp nhận: rút gọn |
| nhẹ | 08.9, 08.10, 08.11 | ký hiệu $T$ trùng Mục 1, bộ nhớ của tổng, cận $p(6)$ ngoài đoạn giảm, câu khái quát từ một ví dụ | chấp nhận |

### Kết quả kiểm tra

- Các lượt rà tính lại mọi số (ví dụ: 08.7 sách "a b a" cho $2/3$; 08.8 dòng $1,2,2$ cho $1/9$, $4/9$, $4/9$; 08.9 $9/16$; 08.10 $p(3)=0{,}030579$, $p(4)=0{,}023969$, trùng $q^k$ tới chín chữ số khi $n=8\cdot10^9$; 08.11 $0{,}024556<0{,}025354<0{,}026450$).
- `exercises.md`: 8 bài, 8 hint, 8 solution; 64 dẫn chiếu "Loại 08.k" trong ghi chú và tệp bài tập trỏ tới khối có thật.
- Trình duyệt (`http.server`, Playwright Chromium): ghi chú và `exercises.md` ở 1600×900, 390×844, 0 lỗi console, 0 request hỏng, 0 `.katex-error`, không tràn ngang, khối gập mở khi in.
- `index.html`: thẻ Bài 8 thêm liên kết "Bài tập".


## Rà soát deck theo nguyên tắc deck mới và đối chiếu ghi chú bài giảng (2026-11-13)

**Bối cảnh.** Yêu cầu người dùng (2026-11-13): kiểm tra các deck 01–10 xem deck nào chưa tuân thủ các nguyên tắc của deck mới và chưa khớp với ghi chú bài giảng, ghi bảng phát hiện đầy đủ vào `review-log.md` của từng bài, thời điểm phát hiện là ngày 2026-11-13. Đợt này chỉ đọc: deck, ghi chú và `exercises.md` không đổi (HEAD `45ddcf9`; md5 deck `594829f3`, ghi chú `e0c76fbe`, `exercises.md` `06fb4764`, trùng nhau lúc bắt đầu và lúc kết thúc lượt rà).

**Căn cứ.** `AGENTS.md` dòng 1–190 và 381–650; `slide_authoring_standard.md`; `CLAUDE.md` của học phần ("Course-specific rules", "Writing", "Deck structure and content"); `../CLAUDE.md` ("Writing course content", "The author's voice", gồm các luật 2026-11-04 và 2026-11-09); quy ước tác giả 2026-10-28/29 (`planning/lec-08/review-log.md` mục "Trang bài toán đầu mạch", `planning/lec-08/danh-gia-giang-day.md` "Định hướng chung"); quy ước của deck làm lại từ ghi chú (Bài 09 ngày 2026-11-04, Bài 10 ngày 2026-11-08): deck là bản tóm lược của ghi chú, ký hiệu theo bảng ký hiệu của ghi chú, mục tiêu khớp ghi chú, trang bài toán có hình sau mỗi trang tiêu đề mạch, chứng minh tách trang, mỗi bài recitation có trang "Lời giải:", dẫn chiếu khối ghi chú và bài tập trỏ đúng khối hiện tại.

**Tác tử (theo lời gọi công cụ).** Vai trò: rà soát chỉ đọc (quy tắc deck mới và đối chiếu ghi chú), một tác tử riêng cho Bài 08; loại `general-purpose`, mô hình `opus` (Opus 5.5), effort `high`; `no-ai-slop` chế độ Detect. Không ghi tệp trong kho, không commit. Mười tác tử của mười bài chạy song song (đều chỉ đọc). Điều phối viên: phiên Opus 5.5.

**Quét cơ học của điều phối viên** (Playwright, 1600×900 và 390×844, máy chủ tĩnh cục bộ): 74 trang, 7 section ngoài; trang tiêu đề mạch `mach-2…7` mở đúng `#/2…7`; 0 lỗi console/trang, 0 request hỏng, 0 `.katex-error`, 0 `fragment`; mã nguồn không có `<style>`, `style=""`, `.dense`; dẫn chiếu `08.k` của deck so với khối hiện có của ghi chú và `exercises.md` (đều tồn tại; loại khối và nội dung do tác tử kiểm). Các cờ quét được tác tử kiểm lại; cờ giả ghi ở mục "Đã kiểm" bên dưới.

**Điều phối viên kiểm lại trên tệp gốc:** §2.5 (note:638) và Thuật toán 08.13 (note:660) không có trang; $\tau$ chỉ xuất hiện 2 lần, trong ghi chú diễn giả; deck còn 19 cụm "do học phần …". Đúng như báo cáo.

**Quyết định của điều phối viên:** **chấp nhận** báo cáo làm bảng phát hiện của bài. Mọi phát hiện ở trạng thái **mở**; deck chưa được sửa. Cột "phát hiện" ghi thời điểm phát hiện.

**Kết luận:** cần sửa. Cấu trúc deck mới đạt (bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm, sáu trang tiêu đề mạch, trang bài toán có hình sau mỗi trang tiêu đề, hai bảng tổng kết, tự kiểm tra, nguồn). Deck soạn trước đợt A4 (2026-11-11) nên còn lệch ghi chú mới: Mục 2.5 của ghi chú (ngưỡng giảm dần) không có trang nào; Định lý 08.25 bị rút từ bốn còn hai điều kiện; nhãn kết quả lệch loại khối; các bảng tổng kết lệch bảng ở §5.1. Ghi chú diễn giả còn khoảng 25 câu xuất xứ số liệu và ba câu đính chính sách, đúng những câu mà đợt A4 đã xóa khỏi ghi chú.

**Số phát hiện:** chặn bàn giao 0 · nghiêm trọng 1 · trung bình 8 · nhẹ 15.

Số dòng `html:` là dòng của thẻ `<section>` của trang (mỗi trang nằm trên một dòng, trừ P04, P03, P01, K04, R04, B03, B04 và các trang tiêu đề mạch).

| mức độ | trang chiếu | vấn đề | bằng chứng | đề xuất sửa | phát hiện |
|---|---|---|---|---|---|
| nghiêm trọng | KT…K08 (mạch 3), R00, RT, K07, C00, C03 | Lệch ghi chú: thiếu nội dung của ghi chú. Mục 2.5 «Ngưỡng băm khi ngân sách cố định» (Ví dụ 08.7, Thuật toán 08.13, Mệnh đề 08.14 có chứng minh) không có trang phục vụ. `outline.md` xếp mục này là `cầu nối`, không phải Đọc thêm. Deck chỉ nhắc $\tau$ trong ghi chú diễn giả và không định nghĩa nó trên trang nào | note:638–705; hai bảng §5.1 có hàng «Bất biến theo ngưỡng (Mệnh đề 08.14)» và «Ngưỡng giảm dần (Thuật toán 08.13)» (note:1350, 1361); Tóm tắt note:1474, 1479; outline.md:118 «`lec-08-topic-06` \| cầu nối \| 2.5»; html:67 ghi chú K07 «MMDS §4.2.4, tr.138 giữ ngân sách bằng ngưỡng $\tau$ hạ dần (sách viết $t$)»; html:79 ghi chú R00 «Hạ ngưỡng $\tau$ giữ được ngân sách…» | Thêm sau K08 một đến hai trang: «Ví dụ: hạ ngưỡng trên năm bộ» (bảng của Ví dụ 08.7, $G=3$, $\tau$: 9→6→3) và «Thuật toán: lấy mẫu theo khóa với ngưỡng giảm dần» (Đầu vào/Đầu ra, giả mã ba bước, bất biến «mẫu = các bộ đã đọc có $h\le\tau$» của Mệnh đề 08.14, chi phí $O(\log G)$). Thêm hàng tương ứng vào C00 và C03. Nối RT/R00 với trường hợp biên «khóa hơn $G$ bộ bị bỏ trọn» như note:711 | 2026-11-13 |
| trung bình | B06, C00, C01, C05, P01 | Lệch ghi chú: giả thiết của Định lý 08.25. Deck nêu hai điều kiện, ghi chú nêu bốn và cho phản ví dụ của từng điều kiện. Quy tắc 2026-11-09 (lời bàn về kỹ thuật): ghi chú diễn giả B06 tuyên bố hai điều kiện còn lại «tự thỏa», trong khi ghi chú đưa phản ví dụ cho điều kiện 4 (truy vấn lúc đang xây) và điều kiện 2 (đổi hàm băm) | html:128 «Giả thiết: sau khi xây, mảng chỉ được đọc; truy vấn dùng cùng $h_1,\ldots,h_k$»; ghi chú B06 «Định lý 08.25 của ghi chú bài giảng có thêm hai điều kiện… nên hai điều kiện này tự thỏa»; note:1101–1114 (bốn điều kiện), 1122–1129 (bốn phản ví dụ), 1352, 1380; html:146 C00 «mảng chỉ được đọc; cùng $h_1,\ldots,h_k$»; html:148 C01; html:150 ghi chú C05 | B06: «**Giả thiết:** không xóa bit; cùng hàm băm và cùng mảng; hàm băm tất định; mọi phép ghi xong trước truy vấn.» (gom hai dòng nếu cần); bỏ câu «tự thỏa» trong ghi chú diễn giả, thay bằng phản ví dụ điều kiện 2 «truy vấn dùng $(h_1+1)\bmod11$: khóa 25 đọc bit 6, bằng 0» và điều kiện 4 (mảng tạm 00100101000). C00/C01: «khi bốn điều kiện về trạng thái được giữ» | 2026-11-13 |
| trung bình | R05, B06, B10, B07, B08, C05 (ghi chú) | Lệch ghi chú: loại khối. Deck gắn nhãn «Mệnh đề.» cho ba kết quả mà ghi chú phát biểu là Định lý, và không gắn nhãn cho Bổ đề 08.26 và Mệnh đề 08.27. Ghi chú diễn giả C05 gọi cùng kết quả là «định lý», trái với mặt trang B10 | html:93 R05 «**Mệnh đề.** Nếu mỗi $j$ đều…» ↔ note:819 Định lý 08.17; html:128 B06 «**Mệnh đề.** Nếu $y\in S$…» ↔ note:1101 Định lý 08.25; html:132 B10 «**Mệnh đề.** Với $n,m$ cố định…» ↔ note:1226 Định lý 08.28; html:150 ghi chú C05 «(định lý số hàm băm tối ưu)»; html:129, 130 ↔ note:1148, 1168 | Đổi thành «**Định lý.**» ở R05, B06, B10, có thể kèm số hiệu một lần mỗi trang: «(Định lý 08.17)», «(Định lý 08.25)», «(Định lý 08.28)». B07: «**Bổ đề.** $\Pr[B[c]=0]=(1-1/n)^{km}$…»; B08: «**Mệnh đề.**» trước công thức $p_{FP}=\mathbb E[(X/n)^k]$ | 2026-11-13 |
| trung bình | C00, C03 | Lệch ghi chú: các bảng tổng kết lệch bảng §5.1. C00 thiếu các hàng Mệnh đề 08.6, Hệ quả 08.12, Mệnh đề 08.14. Hàng mẫu theo khóa thiếu «khóa nhận diện đúng đơn vị». Hàng dương giả ghi «$n$ lớn; $p_{FP}\approx(1-e^{-km/n})^k$», còn ghi chú ghi $p(k)\le q^k\le p_{FP}$. C03 thiếu hàng «Ngưỡng giảm dần»; hàng kiểm tra ghi «dương giả $\approx p(k)$», còn ghi chú ghi «xác suất $p_{FP}$» | html:146, 147 ↔ note:1344–1364 | Chép cột «Giả thiết không được bỏ» và «Công thức» từ note:1346–1354, giữ trần 80 bằng cách rút chữ trong ô (bảng hiện 85 âm tiết, xem dòng mật độ). Hàng dương giả: «băm đều, độc lập; $y\notin S$ cố định» \| «$p(k)\le q^k\le p_{FP}$». Thêm hàng «Ngưỡng giảm dần \| như trên; ngân sách $G$ \| mẫu theo khóa, $a=\tau+1$, tối đa $G$ bộ \| thêm $O(\log G)$» vào C03 | 2026-11-13 |
| trung bình | P02 | Lệch ghi chú: mục tiêu 3 thiếu «chứng minh không có âm giả» (đợt A4 đã thêm vào ghi chú). Deck dùng «nhận nhầm» thay cho thuật ngữ «dương giả» của ghi chú | html:19 «Xây dựng và truy vấn Bloom filter; tính xác suất nhận nhầm khóa ngoài $S$ và số hàm băm tối ưu.» ↔ note:13 «…chứng minh không có âm giả, tính xác suất dương giả và số hàm băm tối ưu $k^*=(n/m)\ln2$»; review-log.md:716 «mục tiêu 3 có bảo đảm không âm giả» | «Xây và truy vấn Bloom filter; chứng minh không có âm giả; tính xác suất dương giả và $k^*=(n/m)\ln2$.» Trong ghi chú diễn giả P02, ghép B06 vào mục tiêu 3 | 2026-11-13 |
| trung bình | XT, R09, mạch 7 | Lệch ghi chú: bài tập. `exercises.md` mới gán bốn bài BHK (08.6–08.9) cho mục tiêu 2 (hồ chứa), nhưng phần recitation không có bài nào cho mục tiêu này. Ghi chú diễn giả XT và R09 còn ghi «sách không có bài tập hồ chứa», trái với tệp bài tập mới. Deck cũng không ghi số Bài tập 08.10–08.13 mà `exercises.md` gọi là recitation của deck | html:154 ghi chú XT «Sách không có bài tập về hồ chứa.»; html:97 ghi chú R09 «sách MMDS không có bài tập hồ chứa»; ex:3 «Bốn bài 08.10–08.13 … là bài tập trên lớp (recitation)»; ex:9–11 (bảng mục tiêu: mục tiêu 2 ↔ 08.6–08.9); ex:31 Bài tập 08.7 (BHK 6.2) | Thêm X05/X05B «Bài tập: chọn một từ theo số lần xuất hiện» (BHK Bài 6.2, §6.6, tr.204 = Bài tập 08.7, lời giải bằng Thuật toán 08.16 với $s=1$, kiểm «a b a» cho $2/3$), hoặc ghi lý do bỏ vào storyboard. Bỏ hai câu «sách không có…». Ghi trong ghi chú diễn giả từng trang đề: «Bài tập 08.13 (tệp bài tập)» … | 2026-11-13 |
| trung bình | toàn deck (ghi chú diễn giả): P01, A08, A07, A06, K15, K10, K01, K11, K01B, K02, K12, K06, K07, K08, R10, R03, R09, B00, B05, B05A, B05B, B07, X01, X01B, X03; đính chính: K04, B08, B11 | Quy tắc: không có câu xuất xứ số liệu và không có đính chính sách trong văn bản sinh viên đọc (văn phong tác giả 2026-11-04/09; đợt A4 đã xóa đúng loại câu này khỏi ghi chú, review-log.md:711, 720–722). Khoảng 25 câu «do học phần dựng/chọn/đặt/ghép», «giả định của học phần», «lập luận của học phần», «sách không nêu», «lời giải do học phần soạn» | ví dụ: html:22 «số 6 do học phần chọn»; html:51 «Dòng năm bộ và các tên An, Bình, Chi do học phần dựng.»; html:56 «Số $10^8$ người dùng và 16 byte mỗi hàng là giả định của học phần»; html:82 «các số $j$ là một lần rút do học phần dựng, không phải xác suất»; html:108 «Mẫu $1/20$ là lập luận của học phần»; html:163 «Mã 123 do học phần đặt. … Lời giải do học phần soạn; sách không in lời giải.»; html:166 «… là của học phần; sách không nêu». Đính chính: html:59 «slide Streams 1 tr.16 ghi “at most a” nhưng…»; html:130 «Ví dụ 4.4 của sách in $0{,}0493$…, tính lại được $0{,}04893$»; html:133 «Slide MMDS Streams 2 tr.14 in $(1-e^{-1/6})^2=0{,}0235$, tức viết sai…» | Xóa các câu xuất xứ. Khi cần nêu giả định, viết «Giả sử có $10^8$ người dùng, mỗi hàng 16 byte» như note:436. Chuyển ba câu đính chính sang `review-log.md` (đã có ở review-log.md:722). Giữ câu nguồn «Nguồn: MMDS §…» | 2026-11-13 |
| trung bình | R10, C00 | Quy tắc: mật độ. Hai trang vượt trần 80 của ngoại lệ đã ghi. Số trong storyboard đếm bằng `check08.py` (78; 74), không tính tiêu đề cột bảng. Đếm theo cách của học phần (tiêu đề cột không được loại trừ) thì R10 = 83 âm tiết, 7 dòng; C00 = 85 âm tiết, 7 dòng | `scan/08/check.json` over60 «R10 83», «C00 85»; đếm lại: R10 dòng [12, 2, 9, 14, 9, 20, 17], C00 [12, 16, 12, 11, 12, 11, 11]; storyboard.md:1042 «78 (6, 20)», storyboard.md:582 «74 (6, 14)» | R10: gộp hai câu kết thành một («Mục tiêu $s/r$ giảm ở mọi $r$; phần tử đã giữ phải có lúc bị bỏ.»), hoặc rút tiêu đề cột thành «$r=5$: $2/5$». C00: rút chữ trong ô (ví dụ «một lượt; bộ nhớ < lịch sử»). Cập nhật số đo trong storyboard | 2026-11-13 |
| trung bình | K10, K14 | Quy tắc: mật độ. Hai trang 61 âm tiết, vượt trần 60, không có ngoại lệ (storyboard ghi 53 và 49 theo bộ đếm cũ). K14 có 9 dòng (6 hàng bảng và 3 dòng chữ), vượt trần 8 của trang vết | html:51, 64; đếm lại: K10 [14, 19, 15, 13], K14 [3, 4, 5, 4, 5, 5, 4, 16, 15]; storyboard.md:851, 959 | K10: rút «Bộ $r=1$ phải được quyết định khi đến: giữ tạm mọi bộ là lưu cả dòng.» thành «Bộ $r=1$ phải giữ hoặc bỏ ngay khi đến.» K14: bỏ dòng dữ kiện (đã có ở tiêu đề cột) hoặc chuyển «Ý nghĩa:» vào ghi chú diễn giả | 2026-11-13 |
| nhẹ | A05, A07, A02 (mạch 2) | Lệch ghi chú: Thuật toán 08.2 (giá trị lớn nhất; bất biến chứng minh bằng quy nạp; bảng chi phí) và Ví dụ 08.2 (vết $M$, $T$) không có trang. Ghi chú gọi đây là «thuật toán mẫu» khi đếm chi phí. Thứ tự cũng khác: vết cửa sổ 4 số (A07) đứng trước bảng chi phí, trong khi ghi chú đặt vết sau bảng | note:154–202, 206–233; html:35, 37, 38 | Thêm vào A05 một dòng «Bất biến: sau $x_r$, $M=\max\{x_1,\ldots,x_r\}$; giữ nhờ $M\gets\max(M,x_r)$», hoặc thêm trang «Thuật toán: giá trị lớn nhất trên dòng» có giả mã ba dòng. Cân nhắc đổi thứ tự A07 ↔ A02 | 2026-11-13 |
| nhẹ | R00, R04, B07, B08, R08, B11, C06 | Lệch ghi chú: thiếu khối nhỏ. Không có Định nghĩa 08.15 (mẫu hồ chứa cỡ $s$); R00 chỉ nêu «Nhu cầu:». Thiếu Ví dụ 08.10 (số lần ghi), Ví dụ 08.15 (ba mức xấp xỉ trên mảng 11 bit), Ví dụ 08.17 (bốn yêu cầu, kể cả yêu cầu (d) chuyển sang Bài 09) và quy trình ba bước chọn cấu trúc của §5.1. R08 ghi «kỳ vọng $\approx s(1+\ln\frac rs)$», còn Mệnh đề 08.19 cho cận hai phía | note:771–778, 893–923, 1211–1219, 1366–1399; html:96 | R00: thêm «**Định nghĩa.** Mẫu hồ chứa cỡ $s$: sau $r\ge s$ phần tử, $W$ có đúng $s$ phần tử đã đọc và $\Pr[x_i\in W]=s/r$.» R08: «kỳ vọng $\le s(1+\ln\frac rs)$; $s=100$, $r=10^6$: khoảng $1\,020$». Đưa Ví dụ 08.17 vào ghi chú diễn giả C01 hoặc C06 | 2026-11-13 |
| nhẹ | B00, A06, X01B, K04 (ghi chú diễn giả) | Lệch ghi chú: nội dung không có trong ghi chú. Đợt A4 đã bỏ «khoảng 80% thư là thư rác» và «ý thêm máy (§4.4.1)» khỏi ghi chú, nhưng ghi chú diễn giả B00 vẫn giữ. Ngoài ra: lời bàn «lưu trực tiếp $\bar x_r$» (A06); «khóa chỉ gồm university bỏ hẳn khoảng 19/20 số trường» (X01B) | html:108 «Sách dẫn lại một số báo cáo: khoảng 80% thư là thư rác. … MMDS §4.4.1, tr.142 còn nêu dùng nhiều máy…»; review-log.md:720; html:39 «Lưu trực tiếp $\bar x_r$ thay cho tổng cũng được…»; html:163 | Xóa các câu này. Ở A06 có thể thay bằng ý của note:297–305 (mất chữ số có nghĩa khi cộng $10^9$; trạng thái Welford) nếu còn chỗ trong ghi chú diễn giả | 2026-11-13 |
| nhẹ | CT, C06, K13, B05, R03, B11, B13 | Quy tắc: không rào đón về vị thế đoạn văn (2026-11-04). Không liệt kê điều không phải mà nêu nghĩa khẳng định. Các câu hiện có: «Mạch (này) không đưa khái niệm mới», «Lời giải không nằm trên hình», «chỉ là bước tổng quát; tình huống của bài vẫn là…», «chỉ là ví dụ cụ thể, không thuộc định nghĩa Bloom filter», «không phải xác suất», «không phải tỷ lệ thư rác…, cũng không phải xác suất một địa chỉ đã qua bộ lọc thuộc $S$» (no-ai-slop: negative listing) | html:137 (ghi chú CT), html:145 (C06), html:58 (K13), html:111 (B05), html:82 (R03), html:133 (B11), html:109 (B13) | Xóa các câu vị thế. B11: thay bằng nghĩa vận hành theo Nhận xét 08.30 «trong $10^6$ thư từ địa chỉ ngoài $S$, kỳ vọng khoảng $21\,600$ thư đi tới bước tra đĩa». B13: «xác suất này tính cho một địa chỉ ngoài $S$ cố định» | 2026-11-13 |
| nhẹ | B10 (mặt trang), B13, B10, B05A, X01, X02, X03, X04, AT, CT (ghi chú diễn giả) | Quy tắc: chỉ đường hoặc dẫn tới trang khác khi người đọc không cần mở trang đó để lấy số | html:132 «chi tiết ở Bài tập 4.3.3»; html:109 «chứng minh ở trang Tính đúng: không có âm giả»; ghi chú B10 «Lời giải đầy đủ… nằm ở bài tập chọn số hàm băm và trong ghi chú bài giảng»; html:112, 162, 164, 166, 168 «Lời giải ở trang kế tiếp, cùng tiêu đề»; ghi chú CT liệt kê các trang của mạch; ghi chú AT «Bài toán đầu mạch là ba truy vấn trên dòng cảm biến» | Mặt trang B10: «**Chứng minh.** Dấu của $(\ln p)'$ là dấu của $\phi(\theta)$; $\phi>0$ khi $\theta>1/2$, $\phi<0$ khi $\theta<1/2$.» Xóa các câu chỉ trang. Ghi chú CT theo khuôn 40–100 âm tiết: kết quả kế thừa, nhiệm vụ, đầu ra | 2026-11-13 |
| nhẹ | A05, K01, K12, R10, R03, B05, B11 | Quy tắc: quy ước tác giả 2026-10-28/29, trang «Ví dụ: …» phải có dòng «Tính …». Bảy trang chưa có | html:35 «Trên dòng $1,5,2,7,4,0,3,5$, mỗi truy vấn giữ một trạng thái riêng.»; html:52, 57, 80, 82, 111, 133 (K11 html:53 có «Tính trên 100 người dùng» và đạt) | A05: «Tính trạng thái và câu trả lời của ba truy vấn sau 8 số.» R03: «Tính hồ chứa sau $r=5$.» B11: «Tính $p(5)$, $p(6)$ và chọn $k$.» Tương tự cho các trang còn lại | 2026-11-13 |
| nhẹ | P04, X03B, B08, K11 | Quy tắc: nhắc lại kết quả trước lần dùng đầu. P04 nhắc ba kết quả, nhưng deck còn dùng bất đẳng thức Bernoulli (trên mặt trang X03B), Jensen (B08), luật số lớn (K11), tuyến tính kỳ vọng (K11, K07), tất cả đều có trong phần tiên quyết của ghi chú | html:167 «Theo bất đẳng thức Bernoulli, $(1-1/n)^k\ge1-k/n$»; note:27, 31, 32, 36 | Thêm vào P04 hoặc ghi chú diễn giả P04: «Nhắc lại: tuyến tính kỳ vọng; Jensen cho hàm lồi; Bernoulli $(1-z)^c\ge1-cz$.» Hoặc thêm «Nhắc lại:» ngay trên X03B | 2026-11-13 |
| nhẹ | P02, BT, P01, A00, A02 | Lệch ghi chú: thuật ngữ. Deck không có «Bloom filter (còn gọi là bộ lọc Bloom)». Thiếu tên Anh lần đầu: truy vấn thường trực (standing query), truy vấn tức thời (ad-hoc query), bộ nhớ làm việc (working store), kho lưu trữ (archival store). Deck ghi «từ máy (word)», ghi chú ghi «(machine word)». «Nhận nhầm» được dùng trên mặt trang (P01, BT) trước khi «dương giả» được định nghĩa ở B01 | note:13, 94, 133, 135, 177; html:36 «truy vấn thường trực (chạy liên tục) và tức thời (hỏi một lần)»; html:38 «từ máy (word)»; html:100 «phải cho phép nhận nhầm» | A00: «thường trực (standing query) … tức thời (ad-hoc query)»; «từ máy (machine word)»; thêm «(còn gọi là bộ lọc Bloom)» ở lần đầu (P04 hoặc BT); trên mặt trang trước B01 dùng «cho qua nhầm» nhất quán, hoặc dùng «dương giả» kèm giải nghĩa | 2026-11-13 |
| nhẹ | R10 (ghi chú diễn giả) | Lệch ghi chú: ký hiệu. Xác suất giữ được viết $p=2/5$, còn ghi chú dùng $\eta$ (A4 đổi để $p$ chỉ mang nghĩa $p(k)$) | html:80 «mẫu từng bộ của mạch 3 với $p=2/5$»; note:731 «$\eta=2/5$», note:77 | «… với $\eta=2/5$» | 2026-11-13 |
| nhẹ | B03, B04 | Quy tắc: cụm thuật toán. «Đầu vào:»/«Đầu ra:» phải đứng ngay trước giả mã, nhưng chỉ có ở B01 cách hai trang | html:115–127 ↔ note:1046–1094 | Thêm một dòng «**Đầu vào:** $S$, $n$, $h_1,\ldots,h_k$. **Đầu ra:** mảng $B$.» ở B03, «**Đầu vào:** $y$, $B$. **Đầu ra:** “chắc chắn không thuộc” hoặc “có thể thuộc”.» ở B04 | 2026-11-13 |
| nhẹ | K05 | Quy tắc: nhãn chỉ thuộc danh sách cho phép. «Mệnh đề (tất định).» và «Mệnh đề (xác suất).» là biến thể ngoài danh sách | html:65 | «**Mệnh đề.** (a) … (b) …» như Mệnh đề 08.10(a)(b), có thể kèm «(Mệnh đề 08.10)» | 2026-11-13 |
| nhẹ | X02B, X03B | Lệch `exercises.md`: lời giải gọi $p(k)$, $q^k$ là «xấp xỉ», còn Bài tập 08.10, 08.11 nói rõ đó là cận dưới của $p_{FP}$ (Mệnh đề 08.27) | html:165 «hai số là giá trị của dạng mũ $p(k)$»; html:167 «$q^k$ của mảng chung chỉ là xấp xỉ»; ex:99, ex:124 | X02B: «… dạng mũ, một cận dưới của $p_{FP}$». X03B: «$q^k$ của mảng chung là cận dưới của giá trị chính xác $\mathbb E[(X/n)^k]$» | 2026-11-13 |
| nhẹ | C02 | Lệch ghi chú: câu nối Bài 09 bỏ sót hồ chứa, trong khi ghi chú nêu hai công cụ được dùng lại. Tài liệu đứng làm chủ ngữ | html:151 «Ghi chú bài giảng Bài 09 dùng mô hình một lượt và hàm băm để đếm, ước lượng mômen và xét cửa sổ.» ↔ note:1401 «dùng lại hai công cụ…: hàm băm tất định và lấy mẫu hồ chứa» | «Bài 09 đếm phần tử phân biệt, ước lượng mômen bằng $s$ biến AMS chọn theo hồ chứa, và xét cửa sổ.» | 2026-11-13 |
| nhẹ | P01, R10 | Quy tắc: ≤ 1 dòng kết; điều kiện tách bạch. Dòng Bloom của P01 trộn bảo đảm tất định với giả thiết xác suất. R10 có hai câu kết (storyboard ghi lý do) | html:22 «Bloom filter $8\cdot10^9$ bit, sáu hàm băm đều, độc lập, không loại khóa nào của $10^9$ khóa, nhận nhầm $\approx2\%$.»; html:80 | P01: «Bloom filter $8\cdot10^9$ bit không loại khóa nào của $S$; với sáu hàm băm đều, độc lập, khoảng 2% khóa ngoài $S$ qua bộ lọc.» R10: xem dòng mật độ | 2026-11-13 |
| nhẹ | B04, A08, B12 (ghi chú diễn giả) | Quy tắc 2026-11-09 và no-ai-slop Detect. B04 dùng từ làm mềm «thường» không có nội dung định lượng. A08 và B12 dồn nhiều ý độc lập vào một câu bằng dấu chấm phẩy | html:122 «Khóa bị loại thường dừng trước khi băm đủ $k$ lần»; html:34 «Dữ liệu một ngày … vừa bộ nhớ chính; bộ nhớ làm việc không chứa được…; kho lưu trữ không dùng để trả lời»; html:134 «Giới hạn: Bloom filter không liệt kê được khóa; không xóa trực tiếp…; thêm khóa…; đổi $k$…» | B04: «Khóa bị loại dừng ở bit 0 đầu tiên, như 118 dừng sau một lần băm.» A08, B12: tách thành các câu riêng, mỗi câu một ý | 2026-11-13 |

### Đã kiểm, không lỗi / bác bỏ cờ quét

- Cấu trúc deck mới: 7 section ngoài. Trang tiêu đề `mach-2…7` khớp `#/2…7` và danh sách «Nội dung» (P03). Lời dẫn mạch 18–20 âm tiết theo khuôn «Muốn …, phải …», từ khóa 4–5, ghi chú 84–99 âm tiết. Mỗi trang tiêu đề có ngay sau nó một trang bài toán có hình (A08, K15, R00, B00, C06, X01) với tiêu đề là cụm danh từ. P04 có «Nhắc lại:» và «Ký hiệu:». P01 có câu trả lời có điều kiện cho mạch 2–5. Mạch kết luận đủ hai bảng, câu trả lời có điều kiện (C01), «Câu hỏi tự kiểm tra» mở đúng câu chuẩn với 4 câu có lời giải, nguồn có ghi công MMDS, liên kết viewer `material-viewer.html?doc=materials/lec-08/lecture-note.md&deck=…` và liên kết Bài 09. Mỗi mạch nội dung có bài tập hoặc «Câu hỏi:» kèm lời giải. Các trang recitation có trang «Lời giải:» cùng tiêu đề và hướng dẫn chấm («Tiêu chí đối chiếu»). Ba cụm thuật toán (theo khóa, hồ chứa, Bloom) đủ các bước: giới hạn có số → «Tương tự … khác ở …» → chạy tay → giả mã → đọc giả mã nêu phép quyết định → tính đúng (quy nạp hai trang R06/R07) → «Mô hình:» và bảng chi phí. Không có «Bước k:» in đậm; không có mã nội bộ; không có «chúng ta», «ta thấy», «rõ ràng».
- Khớp ghi chú, đã tính lại: 27/8 = 3,375 và $\sigma_8^2=4{,}734375$ (A06 = Bài tập 08.1); 15−1+4 = 18, 18/4 = 4,5 (A07); 24+3 từ (A02); 1/100, 18/100, 1/19, 1/29, $d/(10u+19d)$, $\eta d/(u+(2-\eta)d)$ và $d/(20u+39d)$ với $\eta=0{,}05$ (K01, K11, K09, C04); bảng $h_\omega$ và $\omega\in\{3,4,5\}$ (K12, K13); vết $a=5$ (K14 ↔ Ví dụ 08.5); K06 = Bài tập 08.2; K08 = Bài tập 08.3; $\Pr[N\ne2]$ ≈ 0,6544 và 0,7387 (R10 ↔ Ví dụ 08.8); vết [z, c] (R03 ↔ Ví dụ 08.9); 2/4·4/5 = 2/5 (R07); $\binom{990}{100}/\binom{1000}{100}=0{,}3469$ (R09 = Bài tập 08.4); băm 11 bit của 25, 159, 585, 118, 29 và mảng 10100101010, 10100100000 (B05–B06 ↔ Ví dụ 08.11–08.12); $(7/8)^4\approx0{,}586$; $p(1)=0{,}1175$, $p(2)=0{,}04893$, $p(5)=0{,}02168$, $p(6)=0{,}02158$, $p(10)=0{,}0342$, $2^{-5{,}545}=0{,}0214$ (B07–B11 ↔ Ví dụ 08.13, 08.14, 08.16); $n/m=4$: $p(6)=0{,}2198$, $p(2)=0{,}1548$, $p(3)=0{,}1469$ (B12 = Bài tập 08.5); $k^*=11{,}09$, $4{,}6\cdot10^{-4}$, 9,59 bit, $p(7)=0{,}01004$ và $0{,}0082$ (C05 ↔ Nhận xét 08.31); $p(3)=0{,}03058$, $p(4)=0{,}02397$ (X02B ↔ 08.10); 0,02646, 0,02456, 0,0254 (X03B ↔ 08.11); đạo hàm, $\phi$, $\phi''$, đối xứng (X04B/C ↔ Định lý 08.28, Hệ quả 08.29, Bài tập 08.12); ba khóa (university, …) (X01B ↔ 08.13). Ký hiệu $x_i, r, t, K(t), h, a, b, \omega, s, W, j, N, S, m, n, k, B, v, y, X, q, p_{FP}, p(k), k^*, u, d, \eta$ khớp bảng ký hiệu của ghi chú (trừ $p$ ở R10). Thứ tự mạch ↔ Mục 1–5 khớp. Số trang sách trên trang đề recitation khớp `exercises.md` (tr.138, 141, 142).
- Dẫn chiếu số khối (`refcheck`: 5 đúng): Mệnh đề 08.18 (R05, C02), Định lý 08.25 (B06), Định lý 08.28 và Hệ quả 08.29 (X04C). Đã kiểm loại khối và nội dung: đều đúng.
- Mật độ có ngoại lệ hợp lệ trong storyboard (trần 80): P01 76 (storyboard.md:279), K06 72 (:961), B13 70 (:1121), C01 76 (:855), C03 71 (:558), X01 72 (:624); A02 70 là bảng chi phí (trần 80). K12 7 dòng có ngoại lệ (:957). P03 8 dòng có ngoại lệ (:277). Không trang nào > 3 công thức hiển thị. Không dòng nào > 20 âm tiết. Ghi chú diễn giả trong khoảng 40–150 âm tiết, trừ X01B 166, là lời giải (≤ 250).
- Bác bỏ cờ quét: `style_blocks=1` là thẻ do runtime chèn (cờ giả, như brief). `overflow_1600` của deck 08 rỗng. Ảnh R10, C00, K14, P01 ở 1600×900 (`shots-08/`) vừa khung. Ảnh C00 chụp sớm 500 ms bị lệch phải do hiệu ứng chuyển trang; chụp lại sau 1 500 ms thì vừa khung. Nhãn SVG: đo ở 1280×720, cỡ chữ nhỏ nhất của nhãn chính là 18,3–42,8 px. Các giá trị dưới 18 px (A08 16,4; A00 15,5) chỉ là chỉ số dưới hoặc trên (`x₁`, `10⁹`) cỡ 19–20 trong SVG, không phải nhãn, nên không tính là lỗi.
- Ngoài phạm vi deck, ghi để điều phối viên biết: trong `exercises.md` các bài đứng theo mức nên số hiệu không tăng dần (08.6, 08.7, 08.12, 08.8, 08.10, 08.11, 08.9, 08.13); review-log.md:334 và :340 còn ghi «Bài tập 08.1–08.14»/«08.6–08.14», trong khi 08.14 đã bỏ (review-log.md:759).

## Sửa deck theo bảng phát hiện 2026-11-13

**Bối cảnh.** Yêu cầu người dùng (2026-11-13): sửa deck 01–10 theo nguyên tắc deck mới và theo bảng phát hiện của từng bài, nội dung thống nhất theo ghi chú bài giảng. Căn cứ: bảng phát hiện ở mục «Rà soát deck theo nguyên tắc deck mới và đối chiếu ghi chú bài giảng (2026-11-13)» (24 dòng: 1 nghiêm trọng, 8 trung bình, 15 nhẹ); quyết định chung G1–G18 và D08 của điều phối viên. Bài 08 không có mục «Quyết định của người dùng (2026-11-13)». Không sửa `materials/`, CSS, deck khác; không thêm hay sửa SVG (không cần hình mới).

**Tác tử.** Vai trò: tác tử sửa deck (writer) cho Bài 08, `no-ai-slop` chế độ Edit, tự kiểm theo `eval.md`. Loại, mô hình và effort do điều phối viên ghi từ lời gọi công cụ. Không commit.

**Kết quả.** Deck 74 → 81 trang: thêm A09 (Thuật toán 08.2), K16–K18 (Mục 2.5: Ví dụ 08.7, Thuật toán 08.13, Mệnh đề 08.14), X05/X05B (Bài tập 08.7); tách C00 thành C00 và C00B theo bảng §5.1. Không bỏ trang, không đổi `data-slide-id` cũ. Thời lượng giữ 120 + 60 phút. Storyboard hiện hành: `storyboard.md`, mục «Storyboard hiện hành sau sửa deck 2026-11-13»; `outline.md` cập nhật mục tiêu, thứ tự trang, ký hiệu $\tau$, $G$, $p(k)$, $p_{FP}$, danh sách bài tập.

| phát hiện | xử lý | trang | ghi chú |
|---|---|---|---|
| nghiêm trọng · thiếu Mục 2.5 (ngưỡng giảm dần) | đã sửa | K16, K17, K18 (mới); C03; RT, R00, K07, KT (ghi chú) | K16 «Ví dụ: hạ ngưỡng trên năm bộ» (bảng Ví dụ 08.7, $G=3$, $\tau$: 9 → 6 → 3, dòng «Tương tự … khác ở …»); K17 Thuật toán 08.13 (Đầu vào/Đầu ra, giả mã, phép quyết định, trường hợp biên khóa hơn $G$ bộ, câu chi phí $O(\log G)$); K18 «Tính đúng: ngưỡng giảm dần» (Mệnh đề 08.14, quy nạp ba bước). C03 thêm hàng «Ngưỡng giảm dần»; C00 thêm hàng «Bất biến theo ngưỡng». R00 ghi chú nối khóa $10^6$ bộ bị bỏ trọn (note:711). Ngân sách mạch 3 giữ 27 phút (D08). |
| trung bình · Định lý 08.25 thiếu hai điều kiện | đã sửa | B06, C00B, C01, C05, P01 (ghi chú) | B06 «Giả thiết: không xóa bit; cùng hàm băm, cùng mảng; hàm tất định; ghi xong trước truy vấn.»; ghi chú bỏ câu «tự thỏa», thêm phản ví dụ điều kiện 2 (khóa 25 đọc bit 6), 3, 4 (mảng tạm 00100101000). C01 «Khi bốn điều kiện về trạng thái được giữ, …»; C00B hàng «Không âm giả» ghi đủ bốn điều kiện. |
| trung bình · nhãn loại khối lệch ghi chú | đã sửa | R05, B06, B10, B07, B08, C05 (ghi chú) | «Định lý.» kèm «(Định lý 08.17)», «(Định lý 08.25)», «(Định lý 08.28)» một lần mỗi trang; B07 «Bổ đề.»; B08 «Mệnh đề.» với $p_{FP}=\mathbb E[(X/n)^k]$ và $p(k)\le q^k\le p_{FP}$; ghi chú C05 dẫn Định lý 08.28. |
| trung bình · bảng tổng kết lệch §5.1 | đã sửa | C00, C00B (mới), C03 | Bảng §5.1 chín hàng không vừa 6 dòng ở trần 80, nên tách: C00 (Định nghĩa 08.1, Mệnh đề 08.6, 08.10, Hệ quả 08.12, Mệnh đề 08.14) và C00B (Định lý 08.17, 08.25, Mệnh đề 08.27, Định lý 08.28), tiêu đề lặp kèm tên phần sau dấu phẩy. Hàng mẫu theo khóa có «khóa đúng đơn vị»; hàng dương giả «$p(k)\le q^k\le p_{FP}=\mathbb E[(X/n)^k]$». C03 thêm hàng ngưỡng giảm dần; hàng kiểm tra «dương giả: $p_{FP}$». |
| trung bình · mục tiêu 3 thiếu «không có âm giả», dùng «nhận nhầm» | đã sửa | P02 | Ba mục tiêu theo ghi chú: (1) «Đặc tả thuật toán dòng một lượt và mẫu theo khóa cho một thống kê theo nhóm.» (2) «Chứng minh rằng hồ chứa sức chứa $s$ giữ mỗi phần tử đã đọc với xác suất $s/r$ khi $r\ge s$.» (3) «Xây và truy vấn Bloom filter; chứng minh không có âm giả; tính xác suất dương giả và $k^*=(n/m)\ln2$.» 52 âm tiết (đếm lại bằng tay theo token có chữ: 17 + 17 + 18). Ghi chú nối mục tiêu với Định lý 08.17, 08.25 và Bài tập 08.13, 08.7, 08.10–08.12. |
| trung bình · recitation không có bài cho mục tiêu 2; «sách không có bài tập hồ chứa» | đã sửa | X05, X05B (mới); XT, R09 (ghi chú); X01–X04 (ghi chú) | Thêm «Bài tập: chọn một từ theo số lần xuất hiện» (BHK Bài 6.2, §6.6, tr.204 = Bài tập 08.7) với trang «Lời giải:» cùng tiêu đề khớp `exercises.md` (hồ chứa $s=1$, $f_w/r$, kiểm «a b a» cho $2/3$). Bỏ hai câu «sách không có …». Ghi chú mỗi trang đề ghi «Bài tập 08.k», năng lực kiểm và hướng dẫn chấm theo bước. Chọn 08.7 trong 08.6–08.9 vì dùng trực tiếp Thuật toán 08.16 và Định lý 08.17. |
| trung bình · khoảng 25 câu xuất xứ số liệu và ba câu đính chính | đã sửa | P01, A08, A07, A06, K15, K10, K01, K11, K01B, K02, K12, K06, K07, K08, R10, R03, R09, B00, B05A, B05B, B07, X01, X01B, X03 (ghi chú); K04, B08, B11 (đính chính) | Xóa các câu «do học phần dựng/chọn/đặt/ghép», «giả định/lập luận của học phần», «sách không nêu», «lời giải do học phần soạn»; giả định viết «Giả sử …» (K02, K11, K07). Xóa đính chính «at most a» (K04), Ví dụ 4.4 (B08), slide Streams 2 tr.14 (B11). Xuất xứ ghi dưới bảng này. Quét lại: 0 cụm «học phần» ngoài tên học phần trong đề X01. |
| trung bình · R10 83, C00 85 quá trần 80 | đã sửa | R10, C00 | R10 83 (7, 20) → 68 (6, 20): hai dòng kết gộp «Mục tiêu $s/r$ giảm ở mọi $r$; phần tử đã giữ phải có lúc bị bỏ.», ý còn lại xuống ghi chú. C00 85 (7, 16) → 80 (6, 19) sau khi tách C00B. Số đo mới ghi ở storyboard. |
| trung bình · K10 61, K14 61 và 9 dòng | đã sửa | K10, K14 | K10 61 → 54: «Bộ $r=1$ phải giữ hoặc bỏ ngay khi đến.» K14 61 (9 dòng) → 58 (8 dòng, trần trang vết): bỏ dòng dữ kiện, $b=10$, $\omega=3$ chuyển xuống ghi chú. |
| nhẹ · Thuật toán 08.2, Ví dụ 08.2 không có trang; thứ tự A07/A02 | đã sửa (thứ tự giữ, có lý do) | A09 (mới), A02 | A09 «Thuật toán: giá trị lớn nhất trên dòng»: Đầu vào/Đầu ra (từ máy, machine word), giả mã ba dòng, vết $M$ của Ví dụ 08.2, «Bất biến:»; chứng minh quy nạp và chi phí trong ghi chú. Đặt sau A07 vì A07 định nghĩa phép cập nhật, trước A02 vì hàng đầu bảng chi phí là thuật toán này; vết cửa sổ (A07) vẫn trước bảng chi phí, khác thứ tự Mục 1.3–1.4 của ghi chú, vì A07 mang định nghĩa trạng thái và phép cập nhật cần cho A09. |
| nhẹ · thiếu Định nghĩa 08.15, Ví dụ 08.10, 08.15, 08.17, quy trình ba bước; R08 «≈» | đã sửa | R00, R08, B08, C01, C06 (ghi chú) | R00 «Định nghĩa. Mẫu hồ chứa cỡ $s$: …» thay dòng ứng dụng (ứng dụng AMS và hồ mỗi khóa xuống ghi chú R00, R09). R08 ô «kỳ vọng $\le s(1+\ln\frac rs)$»; ghi chú cận hai phía và Ví dụ 08.10 ($1\,020{,}5$). Ví dụ 08.15 vào ghi chú B08; Ví dụ 08.17(d) vào ghi chú C01; quy trình ba bước vào ghi chú C06. |
| nhẹ · nội dung ngoài ghi chú trong ghi chú diễn giả | đã sửa | B00, A06, X01B (ghi chú) | Bỏ «80% thư rác» và §4.4.1 (B00), «lưu trực tiếp $\bar x_r$» thay bằng ý Welford của note:297–305 (A06), «khóa chỉ gồm university …» (X01B). |
| nhẹ · câu rào đón về vị thế | đã sửa | CT, C06, K13, B05, R03, B11, B13 (ghi chú); X04B | Xóa «Mạch không đưa khái niệm mới», «Lời giải không nằm trên hình», «chỉ là bước tổng quát», «chỉ là ví dụ cụ thể», «không phải xác suất». B11: nghĩa vận hành «trong $10^6$ thư … khoảng $21\,600$ thư đi tới bước tra đĩa» (Nhận xét 08.30). B13: «xác suất một địa chỉ ngoài $S$ cố định». X04B: «Kết luận cực tiểu toàn cục cần xét dấu $\phi$ …» thay «chưa đủ để kết luận». |
| nhẹ · câu chỉ đường | đã sửa | B10 (mặt trang), B13, B10, B05A, X01–X04, AT, CT (ghi chú) | B10 «Chứng minh. Với $\theta=e^{-km/n}$, dấu của $(\ln p)'$ là dấu của $\phi(\theta)$; $\phi<0$ khi $\theta>1/2$, tức $k<k^*$, và $\phi>0$ khi $\theta<1/2$.» Đề xuất của bảng phát hiện ghi ngược dấu ($\phi>0$ khi $\theta>1/2$); dấu đúng theo note:1261–1265. Xóa các câu «Lời giải ở trang kế tiếp», «chi tiết ở Bài tập 4.3.3», danh sách trang ở CT, câu «Bài toán đầu mạch …» ở AT. |
| nhẹ · trang «Ví dụ: …» thiếu dòng «Tính …» | đã sửa | A05, K01, K12, R10, R03, B05, B11 | Mỗi trang có dòng «Tính …» (A05 «Tính trạng thái của ba truy vấn …», R03 «Tính hồ chứa sau $r=5$ …», B11 «Tính $p(5)$, $p(6)$ và chọn $k$ …»). |
| nhẹ · Bernoulli, Jensen, luật số lớn, tuyến tính kỳ vọng chưa nhắc lại | đã sửa | P04 | Mặt trang thêm $\mathbb E[\sum_iY_i]=\sum_i\mathbb E[Y_i]$, không cần độc lập (dạng công thức để giữ trần 60); ghi chú diễn giả phát biểu luật số lớn, Jensen và Bernoulli (cách thứ hai mà đề xuất cho phép). |
| nhẹ · thuật ngữ | đã sửa | P04, A00, A09, A02, BT, P01 | «Bloom filter (còn gọi là bộ lọc Bloom)» ở lần đầu (P04); standing query, ad-hoc query, working store, archival store (A00); machine word (A09, A02 bỏ «(word)»); BT cụm khóa «Xác suất dương giả»; P01 bỏ «nhận nhầm». Dòng dẫn BT giữ «cho phép nhận nhầm» làm lời thường trước định nghĩa dương giả ở B01, như ghi chú (note:984, 1020). |
| nhẹ · $p=2/5$ ở R10 | đã sửa | R10 (ghi chú) | «$\eta=2/5$». |
| nhẹ · B03, B04 thiếu Đầu vào/Đầu ra | đã sửa | B03, B04 | Một dòng «Đầu vào: … Đầu ra: …» ngay trước giả mã. |
| nhẹ · nhãn «Mệnh đề (tất định)/(xác suất)» | đã sửa | K05 | «Mệnh đề.» (Mệnh đề 08.10) với phần (a), (b); chứng minh tách (a), (b). |
| nhẹ · X02B, X03B gọi $p(k)$, $q^k$ là xấp xỉ | đã sửa | X02B, X03B | «dạng mũ, một cận dưới của $p_{FP}$»; «$q^k$ của mảng chung là cận dưới của $\mathbb E[(X/n)^k]$»; ghi chú dẫn Mệnh đề 08.27. |
| nhẹ · câu nối Bài 09 | đã sửa | C02 | «Bài 09: đếm phần tử phân biệt, mômen, cửa sổ; dùng lại hàm băm tất định và hồ chứa.» Thêm liên kết `exercises.md` qua viewer (G14) và nguồn BHK. |
| nhẹ · ≤ 1 dòng kết; P01 trộn bảo đảm | đã sửa | P01, R10 | P01: «Bloom filter $8\cdot10^9$ bit không loại khóa nào của $S$, $m=10^9$; với sáu hàm băm đều, độc lập, khoảng 2% khóa ngoài $S$ lọt qua.» R10: một dòng kết. |
| nhẹ · «thường» ở B04; câu dồn ý ở A08, B12 | đã sửa | B04, A08, B12 (ghi chú) | B04 «Khóa bị loại dừng ở bit 0 đầu tiên, như 118 dừng sau một lần băm». A08, B12 tách thành câu một ý. «thường dài từ 160 bit» ở B13, BT giữ vì là lời của nguồn (MMDS §4.3.1, «typical … 20 bytes or more»; note:968). |

**Xuất xứ dữ liệu tự dựng (chuyển khỏi ghi chú diễn giả).** Dòng năm bộ (An, Bình, Chi), số rút 0, 7, 4, mã 7, 4, 1 và họ $h_\omega$; 100 người như An; $10^8$ người dùng × 16 byte; $r=10^9$; số rút $j=2,4,1$ của vết hồ chứa; khóa 29; kết cục bốn phi tiêu 1, 4, 4, 6; tên trường U1, U2 và mã 123; cửa sổ 4 số; $\eta=2/5$ ở cách thứ ba; ba thống kê ghép với ba khóa ở K06; câu hỏi K08, R09, C04, C05; quy ước «$k$ chia hết $n$, băm đều, độc lập» của X03 theo `exercises.md`. $k=6$ là số nguyên tốt nhất theo Hệ quả 08.29. Đính chính: slide MMDS Streams 1 tr.16 ghi «at most a» trong khi ví dụ 30% chọn ba ngăn $0,1,2$ (tức $h<a$); hai đính chính Ví dụ 4.4 và slide Streams 2 tr.14 đã ghi ở mục A4 (2026-11-11).

**Kiểm tra (G17).** Máy chủ `http://127.0.0.1:8796`, `check_deck.py` (Playwright, 1600×900 và 390×844): 81 trang, 7 section ngoài, `hash_strand` `#/2…7` ↔ `mach-2…7` đúng; 0 lỗi console/trang, 0 request hỏng, 0 `.katex-error`, 0 `fragment`; `overflow_1600` rỗng; `hscroll_390` sai; `style_blocks=1` (thẻ runtime); 0 trang quá 3 công thức hiển thị; ghi chú diễn giả 62–158 âm tiết. Trang trên 60: P01 79, A02 69, K06 72, R10 68, B13 70, C00 80, C00B 61, C03 78, C01 77, X01 72, đều trong trần 80 có căn cứ ở storyboard. `refcheck.py 08`: 105 đúng, 0 sai; loại khối của 53 số hiệu khác nhau đều khớp khối ghi chú. `git diff --check`: sạch. Đã xem ảnh 1600×900 của A09, K16, K17, K18, K05, K14, R00, R10, B05, B06, B08, B10, C00, C00B, C03, C02, X05B, P04 và 390×844 của C00, K17: vừa khung, không chồng lấn. SVG: không tạo, không sửa; không SVG nào của bài mất trang dùng (`cau-truc-chuong.svg` chỉ ghi chú dùng, như trước).

### Lượt sửa sau kiểm lại (2026-11-13)

Căn cứ: danh sách đã duyệt của điều phối viên sau hai lượt kiểm lại (2 trung bình, 11 nhẹ; mục 14 do điều phối viên tự điền). X05/X05B được chấp nhận theo D08; đề nghị thêm 08.7 vào danh sách recitation ở `exercises.md`:3 do điều phối viên xử lý sau, không sửa ghi chú.

| mục | xử lý | trang |
|---|---|---|
| 1 [TB] B10: định nghĩa $\phi$ và kết luận đơn điệu trong câu chứng minh | đã sửa: «Chứng minh. Với $\theta=e^{-km/n}$, $(\ln p)'$ cùng dấu với $\phi(\theta)=(1-\theta)\ln(1-\theta)-\theta\ln\theta$: âm khi $k<k^*$ ($\theta>1/2$), dương khi $k>k^*$; nên $p$ giảm trên $(0,k^*]$, tăng trên $[k^*,\infty)$.» B10 38 → 41 âm tiết (đếm tay 11 + 10 + 5 + 15) | B10 |
| 2 K16: số 4 hai nghĩa | đã sửa: «nhận; 4 bộ $>G$: xóa $c=7$», «$4\le6$: nhận; 4 bộ $>G$: xóa $c=4$»; 58 → 60 | K16 |
| 3 K18: «theo giả thiết quy nạp», số hiệu | đã sửa: «Bước dọn: $c$ lớn nhất trong mẫu; theo giả thiết quy nạp, không bộ đã đọc nào có $h\in(c,\tau]$.»; «(Mệnh đề 08.14)» sau phát biểu; «Quy nạp theo số bước» rút thành «Quy nạp» để giữ trần 60 (56 → 59) | K18 |
| 4 C00 hàng mẫu từng bộ | đã sửa: «giữ từng bộ độc lập, xác suất $1/10$; $d>0$» | C00 |
| 5 C03 ô chi phí ngưỡng giảm dần | đã sửa: «thêm $O(\log G)$ mỗi lần chèn, dọn»; 78 → 79 | C03 |
| 6 C01 gạch 1, ghi chú đánh số lại | đã sửa: «Với $h$ cố định, đều, giữ trọn …»; ghi chú «Dòng 1 … Dòng 5» theo năm gạch đầu dòng, dòng 1 dẫn Mệnh đề 08.10, dòng 2 dẫn Mệnh đề 08.6; 77 → 79 | C01 |
| 7 X05B bộ nhớ | đã sửa: «Bộ nhớ: một từ trong hồ và bộ đếm $r$ ($\lceil\log_2(r+1)\rceil$ bit).» | X05B |
| 8 [TB] R00, RT: giới hạn còn lại sau K16–K18 | đã sửa: R00 «Nhắc lại: ngưỡng giảm dần giữ $\le G$ bộ; với $G<10^6$, mỗi bộ của khóa $10^6$ bộ có xác suất có mặt 0.»; dòng «Vài trăm triệu bộ mỗi ngày …» chuyển xuống ghi chú diễn giả R00 để giữ trần 60. R00 59 → 54 (đếm tay 18 + 20 + 16). RT dòng dẫn «Muốn mỗi phần tử đã đọc cùng xác suất có mặt trong mẫu cỡ cố định, phải thay ngẫu nhiên theo vị trí.» (22 âm tiết); ghi chú RT, R00 nêu giới hạn theo note:711 | R00, RT |
| 9 P02 ghi chú | đã sửa: «bài tập phương sai, câu hỏi K08 về ngưỡng và khóa nhiều bộ, và Bài tập 08.13» | P02 |
| 10 C00 tiêu đề | đã sửa: «Kết quả và giả thiết không được bỏ, mô hình dòng và lấy mẫu theo khóa»; storyboard cập nhật | C00 |
| 11 ngoặc kép | đã sửa: “ ” trong ghi chú C00, C00B | C00, C00B |
| 12 P04 ghi chú | đã sửa: ba câu, mỗi câu một kết quả và nơi dùng (luật số lớn: ví dụ tỷ lệ lặp trên mẫu từng bộ; Jensen: cận dưới của xác suất dương giả; Bernoulli: bài chia mảng bit) | P04 |
| 13 X05 câu hỏi | đã sửa theo ex:32: «Câu hỏi: xây dựng cách chọn một từ, với xác suất tỷ lệ với số lần từ đó xuất hiện.» (gọn «sao cho xác suất chọn mỗi từ» để dòng ≤ 20 âm tiết) | X05 |
| 14 dòng tác tử | không sửa (điều phối viên điền) | — |

C00 sau sửa: 79 (6, 17), vì mục 4 thêm hai âm tiết, nên rút «bộ nhớ nhỏ hơn lịch sử» thành «bộ nhớ $<$ lịch sử» và «mẫu: các bộ có» thành «các bộ có».

**Kiểm lại G17.** `check_deck.py 8796`: 81 trang, 7 section ngoài, `hash_strand` `#/2…7` đúng; console 0, request hỏng 0, `.katex-error` 0, `fragment` 0, `overflow_1600` rỗng, `hscroll_390` false; trang trên 60: P01 79, A02 69, K06 72, R10 68, B13 70, C00 79, C00B 61, C03 79, C01 79, X01 72 (đều ≤ 80, căn cứ ở storyboard). `refcheck.py 08`: 108 đúng, 0 sai. `git diff --check`: sạch. Đã xem ảnh 1600×900 của B10, C00, R00.

### Kiểm lại và duyệt của điều phối viên (2026-11-13)

**Tác tử (theo lời gọi công cụ).** Sửa deck: `general-purpose`, `opus` (Opus 5.5), effort `high`, `no-ai-slop` chế độ Edit; lượt sửa sau kiểm lại do cùng tác tử (tiếp tục bằng `SendMessage`). Kiểm lại vai A (độ chính xác và khớp ghi chú) và vai B (mạch, cấu trúc, văn phong, `no-ai-slop` Detect): mỗi vai một tác tử `general-purpose`, `opus` (Opus 5.5), effort `high`, chỉ đọc.

| vai | kết luận | phát hiện (chặn/nghiêm trọng/trung bình/nhẹ) | quyết định |
|---|---|---|---|
| A | cần sửa | 0/0/1/7 | chấp nhận; B10 thiếu định nghĩa $\phi$ trên mặt trang (dấu của $\phi$ đúng note:1261–1265, điều phối viên đã đối chiếu). Bảy mục vào `merge-08.md` (mục 1–7); mục về `exercises.md`:3 chuyển thành đề nghị sửa ghi chú |
| B | cần sửa | 0/0/1/7 | chấp nhận; câu nối mạch 3 → 4 (R00, RT) theo note:711. Sáu mục vào `merge-08.md` (mục 8–13) |

Lượt sửa sau kiểm lại: 13/13 mục làm; bốn chỗ điều chỉnh để giữ trần (R00 chuyển dòng quy mô xuống ghi chú diễn giả; X05 rút câu hỏi; K18 "Quy nạp"; C00 rút hai cụm) — chấp nhận. X05/X05B (Bài tập 08.7) chấp nhận theo D08. Đề nghị sửa ghi chú để lại cho người dùng: `exercises.md` dòng 3 thêm 08.7 vào danh sách recitation.

Kiểm của điều phối viên sau lượt sửa: `check_deck.py` (Playwright, 1600×900 và 390×844) 81 trang, ID không trùng, 0 lỗi console/trang, 0 request hỏng hoặc ra ngoài, 0 `.katex-error`, không tràn khung, không cuộn ngang ở 390 px, `#/2…7` mở đúng `mach-2…7`; mười trang trên 60 âm tiết đều thuộc loại trần 80 có căn cứ trong storyboard (P01 79, A02 69, K06 72, R10 68, B13 70, C00 79, C00B 61, C03 79, C01 79, X01 72); không trang nào quá 3 công thức hiển thị hay ghi chú diễn giả quá 250 âm tiết. `refcheck.py`: 108 dẫn chiếu `08.k`, 0 sai. `git diff --check` sạch. Không còn cụm "do học phần …" trong deck. Điều phối viên đối chiếu dấu của $\phi$ ở B10 với note:1258–1266 và tự xem ảnh K17 (1600×900).

Quyết định: **chấp nhận**; mọi phát hiện của bảng 2026-11-13 đã đóng.

## Sửa ghi chú theo đề nghị của đợt sửa deck (2026-11-13)

| mục | thay đổi | vị trí |
|---|---|---|
| Danh sách bài tập trên lớp | Thêm Bài tập 08.7 (BHK Bài 6.2; deck X05/X05B): "Năm bài 08.7, 08.10–08.13 (BHK Bài 6.2, MMDS Bài 4.3.1–4.3.3 và 4.2.1) là …"; khớp tập của mạch X trên deck (XT) | `materials/lec-08/exercises.md` dòng 3 |

Người dùng duyệt các đề nghị sửa ghi chú ngày 2026-11-13.

### Kiểm lại và duyệt của điều phối viên (2026-11-13)

| vai trò | loại tác tử | mô hình | effort | kết quả |
|---|---|---|---|---|
| sửa ghi chú | general-purpose | opus (Opus 5.5) | high | chấp nhận |
| kiểm lại độ chính xác, mạch, no-ai-slop Detect (chỉ đọc) | general-purpose | opus (Opus 5.5) | high | đạt |

Điều phối viên đối chiếu từng thay đổi với tệp nguồn (nhãn SVG, bảng ký hiệu, số bài recitation trong deck). Kiểm trình xem ở 1600×900 và 390×844: không lỗi console, không yêu cầu hỏng, 0 `.katex-error`, ảnh tải đủ; `git diff --check` sạch. Chấp nhận.

### Dựng lại theo NT-DSFA-16 (2026-12-23)

| ngày | vai trò | loại tác tử | mô hình | effort | tệp | kết quả |
|---|---|---|---|---|---|---|
| 2026-12-23 | Lập kế hoạch dựng lại (I.1 + I.2, NT-DSFA-16) | general-purpose | opus | high | `outline.md` | giao |
| 2026-12-23 | Lập kế hoạch — kết quả; điều phối viên duyệt | general-purpose | opus | high | `outline.md` (494 dòng) | hai bài toán (lấy mẫu theo người dùng; lọc thành viên); chính LẤY-MẪU-THEO-KHÓA → ngưỡng giảm dần, hồ chứa; Bloom → CHỌN-K, ĐỊNH-CỠ-BLOOM; 6 mạch, 70 + 12 trang; ≈ 15 700 chữ (cũ 26 476); Q1–Q7 nhận (Q5 có điều kiện) — scratchpad `lec08/quyet-dinh-ke-hoach.md`; MMDS Ex 4.4: 0,0489 (sách in 0,0493) |
| 2026-12-23 | Viết ghi chú (I.3, no-ai-slop Edit) | general-purpose | opus | high | `lecture-note.md` | giao |
| 2026-12-23 | Viết ghi chú (I.3–I.4) — kết quả | general-purpose | opus | high | `lecture-note.md` v1 | 1627 dòng; chữ 18 833 + mã ~900 (dưới trần 20 000, vượt khoảng nhắm 16 000 → rà phải đề xuất cắt); note_checks sạch; trình xem 1600/390 không lỗi; 5 hình mới; số hiệu cũ giữ nghĩa — chấp nhận để rà, đóng băng v1 (sha1 b8cc5986) |
| 2026-12-23 | Năm vai rà độc lập (sinh viên, chính xác, chuyên gia, sư phạm no-ai-slop Detect, mạch) | general-purpose ×5 | opus | high | scratchpad `lec08/ra-v1-*.md` | giao |
| 2026-12-23 | Rà sinh viên — kết quả | general-purpose | opus | high | `ra-v1-sinh-vien.md` | 0/2/5/14; nghiêm trọng: $p(k)$ (công thức cổ điển) là cận dưới/xấp xỉ nhưng so như giá trị thật, Thuật toán 08.32 không bảo đảm $p_{FP}\le p_0$; Ví dụ 08.16 thiếu bước $\mathbb E[X^2]$; 'khấu hao' chưa định nghĩa; ký hiệu nhiều nghĩa; đề xuất cắt ~820 chữ |
| 2026-12-23 | Rà sư phạm (no-ai-slop Detect) — kết quả | general-purpose | opus | high | `ra-v1-su-pham.md` | 0/0/14/22; dòng 98 sai trên ví dụ (24 số gần nhất còn giữ số thứ ba); câu hỏi trung tâm gộp hai ý; tiêu đề khuôn 'Từ … tới …'; tính chất bài toán lọc thiếu khối số; chứng minh 08.28 thiếu nhãn bước; câu khung lặp; ba khối Trong thực hành thừa; Vitter R/Z chưa giới thiệu; cắt an toàn ~1 480 chữ |
| 2026-12-23 | Rà chuyên gia — kết quả | general-purpose | opus | high | `ra-v1-chuyen-gia.md` | 0/0/3/9; tám câu ứng dụng kiểm WebFetch đúng tài liệu; ProbabilitySampler đang Development (dàn ý chọn TraceIdRatioBased); Nhận xét 08.20 không có nguồn nhầm lẫn (GC11) và trùng; Nhận xét 08.21 thiếu hệ quả khóa vượt $s$ bộ; trang CS246 tr.33; thiếu Vitter 1985, Bloom 1970, Bose 2008 ($q^k$ là cận dưới chặt); cắt ~1 600 chữ |
| 2026-12-23 | Rà mạch — kết quả | general-purpose | opus | high | `ra-v1-mach.md` | 0/0/7/11; số hiệu giữ nghĩa cũ khớp, chỗ dẫn từ Bài 09, 12, 13, deck 01 đúng; câu nối hai phía ở ranh giới 1→2, 4→5; Mục 5 mở bằng bảng; kết Mục 3 không nêu giới hạn của mục; hồ chứa ở mục cải tiến lặp bước 1–4 (hai phương án); Ví dụ 08.17 nay là CHỌN-K mà Bài 09 đang phát hành dẫn như yêu cầu để ngỏ (đã có trong tracker; Bài 09 đang viết lại); Ví dụ 08.3; tên bài toán ba cách; cắt ~1 350 chữ |
| 2026-12-23 | Rà chính xác — kết quả | general-purpose | opus | high | `ra-v1-chinh-xac.md` | 0/1/4/9; mọi số đúng (cả 0,0489); 7 khối mã chạy đúng; nghiêm trọng: chỉ chứng minh cận dưới $p(k)\le p_{FP}$ mà dùng như giá trị và bảo đảm (đề xuất cận trên sơ cấp có chứng minh); dòng 98 sai (trùng sư phạm); ngưỡng giảm dần lệch theo số bộ của khóa, Tình huống 08.1 nói sai; 08.32 thiếu tính đúng và thủ tục CHỌN-K; cắt ~850 chữ |
| 2026-12-23 | Điều phối viên: gộp năm báo cáo | — | opus | high | scratchpad `lec08/quyet-dinh-gop-v1.md` | chấp nhận mọi phát hiện; 14 quyết định riêng (cận trên dương giả có chứng minh + $p(k)$ là cận dưới, Bose 2008; Ví dụ 08.16 đủ bước; 08.32 tính đúng + CHỌN-K; dòng 98; ngưỡng giảm dần lệch theo số bộ; hồ chứa phương án A; TraceIdRatioBased; Nhận xét 08.20 thay nội dung giữ số; câu nối một phía; tên bài toán; ký hiệu; thuật ngữ; văn phong); cắt về ≤ 16 500, không chuyển bài tập ghi chú sang exercises.md (BT-DSFA-1) |
| 2026-12-23 | Biên tập (I.7, no-ai-slop Edit) | general-purpose (SendMessage) | opus | high | `lecture-note.md`, hình, `outline.md` | giao |
| 2026-12-23 | Biên tập — kết quả | general-purpose (SendMessage) | opus | high | `lecture-note.md`, `outline.md` | 14 quyết định; 08.27(c) cận trên có chứng minh, số viết theo cặp cận; Ví dụ 08.16 đủ bước; 08.32 tính đúng + CHỌN-K; không khối nào đổi số (Ví dụ 08.3, Nhận xét 08.20 đổi nội dung, Bài tập 08.3 bỏ câu (b); §7.3); `wc -w` 18 971, chữ 18 029 |
| 2026-12-23 | Điều phối viên: độ dài | — | opus | high | — | dưới trần 20 000 (GC30); cắt thêm ~500 chữ ít rủi ro (ứng dụng, câu MapReduce, đoạn đọc hình, Bài tập 08.1(b)); giữ Ví dụ 08.16, Mệnh đề 08.18 (câu ôn, Bài tập 08.4 dùng); tính chất Mục 4.1 viết thành đoạn không số để giữ 08.22–08.30 mà Bài 09–13 dẫn (lệch GC19 có lý do) |
| 2026-12-23 | Biên tập lượt 2 (cắt) | general-purpose (SendMessage) | opus | high | `lecture-note.md` | giao |
| 2026-12-23 | Biên tập lượt 2 (cắt) — kết quả | general-purpose (SendMessage) | opus | high | `lecture-note.md` | chữ 17 481 (dưới trần 20 000; vượt khoảng nhắm 16 000 — giữ: phần thêm do rà đòi (cận trên có chứng minh, tính đúng 08.32, các bước Ví dụ 08.16)); note_checks GC27 5/5; 390 px scrollWidth 375 — chấp nhận để kiểm lại |
| 2026-12-23 | Kiểm lại chính xác (+ điểm chuyên gia); kiểm lại sư phạm + sinh viên + mạch | general-purpose (SendMessage) ×2 | opus | high | `kiem-lai-*.md` | giao |
| 2026-12-23 | Gói mã thực hành | general-purpose | opus | high | `materials/lec-08/code/` | giao |
| 2026-12-23 | Kiểm lại chính xác v2 — kết quả | general-purpose (SendMessage) | opus | high | `kiem-lai-chinh-xac.md` | mọi phát hiện v1 (chính xác, chuyên gia) sửa đúng; 08.27(c) đúng từng bước; 08.32, CHỌN-K, Ví dụ 08.16 đúng; 7 khối mã chạy; còn 1 trung bình (hồ chứa xác suất $s/r$ không thỏa Định nghĩa 08.4 với $a/b$ cố định, dòng 259/957 — chấp nhận), 4 nhẹ — chờ sư phạm rồi gộp vào lượt sửa |
| 2026-12-23 | Kiểm lại sư phạm + sinh viên + mạch v2 — kết quả | general-purpose (SendMessage) | opus | high | `kiem-lai-su-pham.md` | v1 sửa hoặc bác có lý do (3 nhẹ dở); mới 0/0/3/9: hồ chứa gọi là trường hợp riêng của Định nghĩa 08.4 (trùng chính xác), $A$ hai nghĩa, ba hình thiếu câu đọc — chấp nhận |
| 2026-12-23 | Biên tập lượt 3 | general-purpose (SendMessage) | opus | high | `lecture-note.md` | giao: hồ chứa là yêu cầu khác (Định nghĩa 08.15), không là trường hợp riêng của 08.4; ký hiệu; câu đọc hình; mục nhẹ |
| 2026-12-23 | Biên tập lượt 3 — kết quả | general-purpose (SendMessage) | opus | high | `lecture-note.md` | mọi phát hiện kiểm lại đã sửa; một tên "mẫu hồ chứa cỡ $s$" (08.15), không còn là trường hợp riêng của 08.4; số khối giữ; mã Python không đổi tên; chữ 17 591; GC27 5/5; 390 px 375 — kiểm nhanh lượt 3 (chính xác) giao |
| 2026-12-23 | Kiểm nhanh lượt 3 (chính xác) — kết quả | general-purpose (SendMessage) | opus | high | `kiem-lai-chinh-xac.md` | không còn gì chặn commit; hồ chứa không mâu thuẫn 08.4; một nhẹ: dòng 1301, 1639 thiếu $n\ge2$ — giao sửa |
| 2026-12-23 | Gói mã — kết quả | general-purpose | opus | high | `materials/lec-08/code/` (10 tệp), `ra-v1-goi-ma.md` | 23 hàm + lớp trùng 7 khối fold; 08.27(a)–(c) kiểm bằng quy hoạch động, liệt kê, mô phỏng có hạt giống; CHỌN-K, ĐỊNH-CỠ-BLOOM khớp vét cạn; một lệch nhẹ: cận trên 0,02161 làm tròn xuống (đúng 0,0216107) → sửa 0,02162 — chấp nhận |
| 2026-12-23 | Điều phối viên: MMDS không số trang (áp từ rà Bài 09) | general-purpose (SendMessage) | opus | high | `lecture-note.md` | bỏ 6 số trang MMDS trong thân bài và tài liệu tham khảo; giữ trang nguồn khác |
| 2026-12-23 | Kiểm cuối của điều phối viên | — | opus | high | `lecture-note.md`, `code/`, `index.html` | chữ 17 585 (`wc -w` 18 524, dưới trần); note_checks sạch, GC27 5/5; 11 hình, 0 lỗi KaTeX/console/yêu cầu hỏng; 1600 px và 390 px (scrollWidth 375); in đạt; ảnh đã xem; check_practice đạt không lệch; code.zip trùng code/; thẻ Bài 8 mới + mục Thực hành; số hiệu cũ giữ nghĩa (Bài 09–13 dẫn đúng) — chấp nhận, commit |
| 2026-12-23 | Viết bài tập (II.1, BT-DSFA; MMDS ch. 4, BHK ch. 6) | general-purpose | opus | high | `exercises.md` | giao |
| 2026-12-23 | Viết bài tập — kết quả | general-purpose | opus | high | `exercises.md` | 11 bài 08.8–08.18 (xếp theo mức như Bài 13: 08.8–08.15 MMDS 4.2.1, 4.3.1–4.3.3, BHK 6.1–6.4; 08.16–08.18 Thực hành chạy gói trên dữ liệu ví dụ ghi chú — BT-DSFA-9, tiền lệ Bài 07/13); dải khác dàn ý (08.8–08.15) — chấp nhận: không bài nào khác dẫn số bài tập Bài 08 (grep); câu dẫn dòng 1630 ghi chú và dàn ý §6.1, §11 đồng bộ sau; mục tiêu 3 (ngưỡng giảm dần) không có bài sách → dựa vào Bài tập 08.5 của ghi chú (BT-DSFA-1, BT-DSFA-7); recitation 08.15, 08.10, 08.9, 08.12, 08.14 |
| 2026-12-23 | Rà bài tập: chính xác; sư phạm + mạch (no-ai-slop Detect) | general-purpose (SendMessage) ×2 | opus | high | `ra-bt-*.md` | giao |
| 2026-12-23 | Rà bài tập sư phạm + mạch — kết quả | general-purpose (SendMessage) | opus | high | `ra-bt-su-pham-mach.md` | 0/0/6/13; lời giải 08.9 giải trọn 08.10(a) (cả hai trên lớp); 08.14 lấy số từ 08.18 (bài sau); 08.13 chép Định lý 08.28/Hệ quả 08.29; bảng mục tiêu 08.14, 08.18 → mục tiêu 6; gợi ý 08.10, 08.11 lộ thuật toán; dòng 1630 ghi chú — chấp nhận, chờ chính xác rồi gộp |
| 2026-12-23 | Rà bài tập chính xác — kết quả | general-purpose (SendMessage) | opus | high | `ra-bt-chinh-xac.md` | 0/0/2/7; số và mã 08.16–08.18 khớp; 08.10(b) thiếu bộ đếm $r$ (bốn từ máy); đòi số trang MMDS theo BT-DSFA-1 — **bác**: bản cục bộ 2014 lệch trang ấn bản 3, dẫn số Exercise + § là xác định duy nhất (lệch BT-DSFA-1 có lý do, áp cho Bài 08–09); 2,24·10⁻⁵; 08.14(b) thiếu bước; câu nguồn gốc — chấp nhận phần còn lại |
| 2026-12-23 | Sửa bài tập theo hai báo cáo; đồng bộ dòng 1630 ghi chú và dàn ý §6.1, §11 | general-purpose (SendMessage) ×2 | opus | high | `exercises.md`; `lecture-note.md`, `outline.md` | giao |
| 2026-12-23 | Sửa bài tập — kết quả | general-purpose (SendMessage) | opus | high | `exercises.md` | 08.10 bỏ câu 1 (trùng 08.9; cắt câu được BT-DSFA-6 cho phép, ghi bảng chỉnh nguồn) nên 08.9, 08.10 độc lập; 08.14 tự đếm $p_{FP}=5825/32768$; 08.13 chỉ dẫn số; gợi ý, bảng mục tiêu (mục tiêu 5 → Bài tập 08.6 ghi chú), bốn từ máy, 2,24·10⁻⁵, bỏ câu nguồn gốc; số và mã chạy lại khớp; trình xem 0 lỗi — chấp nhận |

### Bảng chỉnh nguồn bài tập 08.8–08.18 (BT-DSFA-6, bản commit d7c7cd0)


Một dòng mỗi chỗ chỉnh, để chép vào `review-log.md`. MMDS dẫn bằng số bài và §, không số trang (điều phối viên ghi lý do lệch BT-DSFA-1: bản cục bộ 2014 lệch trang ấn bản 3); BHK giữ tr. 204 (trang in = trang PDF).

| Bài | Nguồn | Chỉnh |
|---|---|---|
| 08.8 | BHK §6.6, bài 6.3, tr. 204 | đề sách dạng "Can you … ?" viết thành "Tính xác suất … rồi so với $\sum_\ell\pi_{i\ell}$" (BT-DSFA-5); thêm ký hiệu $\pi_{i\ell}$ (cột $\ell$, tránh $j$ của ghi chú); nhiệm vụ không đổi |
| 08.9 | BHK §6.6, bài 6.2, tr. 204 | dịch; thêm "nêu bộ nhớ" (sách không hỏi; câu phụ là phép đếm trên chính thuật toán của bài) |
| 08.10 | BHK §6.6, bài 6.1, tr. 204 | **rút gọn: bỏ câu 1** (chọn ký hiệu đều, bộ nhớ) vì trùng trường hợp biên $s=1$ của Thuật toán 08.16 và lời giải 08.9; giữ câu 2; đổi $a_i\to x_i$, $m\to d$ ($m$ của ghi chú là $\lvert S\rvert$), bỏ $n$ vì độ dài chưa biết; thêm "chứng minh tính đúng và nêu bộ nhớ" (sách chỉ "give an algorithm"); số rút đặt tên $J$ (tránh $j\le r$ của ghi chú) |
| 08.11 | BHK §6.6, bài 6.4, tr. 204 | đổi $a_i\to x_i$; giữ $t$; thêm "sau $r$ phần tử" để đề tự chứa; "images may be drawn multiple times" dịch thành "một chỉ số có thể được rút nhiều lần"; "số nguyên dương" theo giả thiết dòng của §6.6 |
| 08.12 | MMDS §4.3.4, bài 4.3.1 | dịch; "8 billion bits, 1 billion members" viết $n=8\cdot10^9$, $m=10^9$; tách (a), (b); lời giải cho khoảng $p_{FP}$ (cận dưới $p(k)$, cận trên Mệnh đề 08.27(c)) thay một số |
| 08.13 | MMDS §4.3.4, bài 4.3.3 | tách (a) $k$ thực, (b) $k$ nguyên; đề nêu rõ dùng xấp xỉ chuẩn $p(k)$ (công thức sách dùng ở §4.3.3); lời giải đi bằng đạo hàm của $L(k)=\ln p(k)$, dẫn Định lý 08.28 và Hệ quả 08.29 bằng số, không chép |
| 08.14 | MMDS §4.3.4, bài 4.3.2 | thêm giả thiết "$k$ chia hết $n$" và "mô hình phi tiêu" (sách ngầm định); tách (a), (b); hình `chia-mang-bit.svg` ($n=64$, $k=4$) chỉ minh họa đề; lời giải tự đếm $p_{FP}=5825/32768$ cho $n=8,m=2,k=2$ |
| 08.15 | MMDS §4.2.5, bài 4.2.1 | dịch tên thuộc tính trong câu, giữ lược đồ tiếng Anh; "GPA of 3.5 or more" → "điểm trung bình từ 3,5 trở lên"; hình `grades-hai-truong.svg` |
| 08.16 | BHK bài 6.2 | nhiệm vụ chạy mã trên dòng `a x c y z k c` của Ví dụ 08.9; tham số mô phỏng (70 000 lần, hạt giống 8) không là dữ kiện bài toán |
| 08.17 | MMDS bài 4.3.1, 4.3.3 | nhiệm vụ chạy mã trên ví dụ lọc thư ($n=8\cdot10^9$, $m=10^9$) |
| 08.18 | MMDS bài 4.3.2 | nhiệm vụ chạy mã trên $n=8,m=2,k=2$ (Ví dụ 08.14) và $n=16,m=2,k=2$ (câu hỏi tự kiểm tra 2 Mục 4) |


### Phủ mục tiêu (BT-DSFA-7)


- (Lượt 2) Mục tiêu 1: 08.1 (ghi chú); 08.10, 08.11. Mục tiêu 2: 08.2, 08.3; 08.15. Mục tiêu 4: 08.4; 08.8, 08.9, 08.10, 08.11, 08.16. Mục tiêu 5: 08.6; — . Mục tiêu 6: 08.7; 08.12, 08.13, 08.14, 08.17, 08.18.
- **Mục tiêu 5 (xây, kiểm tra, không âm giả): không có bài giáo trình** (MMDS §4.3.4 chỉ có ba bài về xác suất dương giả và số hàm băm) → dựa vào Bài tập 08.6 của ghi chú; ghi lý do vào review-log.
- **Mục tiêu 3 (ngưỡng giảm dần): không có bài giáo trình** (MMDS §4.2.5 chỉ có bài 4.2.1, tỷ lệ cố định $1/20$; BHK §6.6 không có bài lấy mẫu theo khóa) → dựa vào Bài tập 08.5 của ghi chú (BT-DSFA-1, BT9). Ghi lý do này vào review-log.
- Mỗi mục nội dung có bài tính toán/chứng minh: Mục 1 (08.1; 08.10, 08.11 phần bộ nhớ), Mục 2 (08.2, 08.3), Mục 3 (08.4, 08.5; 08.10, 08.11), Mục 4 (08.6; 08.14), Mục 5 (08.7; 08.12, 08.13).
- Bài dùng kết quả bài trước: 08.9 ← 08.8; 08.11 ← 08.10(b); 08.13 (kiểm lại) ← 08.12; 08.17 ← 08.12, 08.13; 08.18 ↔ 08.14.
- Bài trộn (BT9): giáo trình không có bài trộn nhiều mục của chương; câu hỏi ôn cuối chương 1 và 4 của ghi chú đóng vai trò này (BT-DSFA-1).
- Bảng mục tiêu (lượt 2): 08.8 chuyển sang mục tiêu 4 (bổ đề cho 08.9); đoạn nối Mục 2 trong lời giải 08.8 đã bỏ.


### Nhật ký (tiếp)

| ngày | vai trò | loại tác tử | mô hình | effort | tệp | kết quả |
|---|---|---|---|---|---|---|
| 2026-12-23 | Điều phối viên: commit d7c7cd0 (bài tập, README, check_practice, code.zip, đồng bộ dòng câu dẫn ghi chú và dàn ý); trình xem 1600/390 0 lỗi, check_practice đạt | — | opus | high | — | đã push |
| 2026-12-23 | Viết storyboard (II) | general-purpose | opus | high | `storyboard.md` | giao |
| 2026-12-23 | Viết storyboard — kết quả | general-purpose | opus | high | `storyboard.md` | 71 + 11 (mạch 14/13/15/13/9/7; recitation 08.15, 08.10, 08.9, 08.12, 08.14); máy đếm: 0 vượt trần, trung vị 29; 19 hình mới (28 tệp kể cả lớp chạy tay); một Câu hỏi mỗi mạch; số khớp check_practice. Quyết: recitation 11 trang (sửa dàn ý §4.2); tên mạch theo mục ghi chú, bỏ ClickHouse/PostgreSQL — chấp nhận; hình cũ giữ; OpenTelemetry giữ mô tả vai của khóa, không câu trạng thái (VP18) |
| 2026-12-23 | Gác cổng storyboard (NT) | general-purpose | opus | high | scratchpad `lec08/` | giao |
| 2026-12-23 | Gác cổng storyboard — kết quả | general-purpose | opus | high | scratchpad `lec08/cong-storyboard.md` | không đạt 0/6/13/9: khẳng định của hình thiếu trên mặt trang (s01-11, s01-13, s02-06, s03-04); giả thiết Mệnh đề 08.6 (s02-02); gán "ngặt khi k≥2" cho Mệnh đề 08.27 (là kết quả Bose và cộng sự) (s04-10); $k$ thực (s06-01); s04-02 38 chữ không hình; NOTECOPY s01-07 — chấp nhận tất cả; số liệu khớp |
| 2026-12-23 | Sửa storyboard theo cổng | general-purpose (SendMessage) | opus | high | `storyboard.md` | giao |
| 2026-12-23 | Sửa storyboard theo cổng — kết quả | general-purpose (SendMessage) | opus | high | `storyboard.md` | mọi phát hiện xử lý; 72 + 11 (tách s01-14); máy đếm 0 vượt trần, trung vị giảng 29, cả deck 30; quyết: đổi hình H14→H20, H21 — chấp nhận; s04-12 đúng trần 40 — chấp nhận; luận đề một câu "Chọn đúng đơn vị lấy mẫu và chấp nhận sai một phía để trạng thái vừa bộ nhớ." (18 âm tiết; hai vế cùng một ý) — chấp nhận; $p_{\text{chia}}$ → $p_{\parallel}$ trong exercises.md và README (chữ Việt trong \text{}) — điều phối viên giao sửa. Đóng băng v1 |
| 2026-12-23 | Rà độc lập storyboard vòng 1 (toàn bài + mạch 1–7) | claude -p (--engine claude) | opus | high | `nhan-xet-claude-storyboard-*-vong1.md` | giao |
| 2026-12-23 | Rà độc lập storyboard vòng 1 (claude -p) — kết quả | claude CLI | opus | high | 8 báo cáo `nhan-xet-claude-storyboard-*-vong1.md` | toàn bài 7,5–8,5; mạch 1: 7–8; mạch 2: 6,5–8; mạch 3: 7–8; mạch 4: 6,5–7,5; mạch 5: 6,5–7,5; mạch 6 (Tổng kết): 4–6; mạch 7 (recitation): 6–6,5; 0 STOP |
| 2026-12-23 | Phân loại vòng 1 (điều phối viên) | — | opus | high | scratchpad `lec08/phan-loai-sb-v1.md` | chấp nhận sửa mặt trang/hình/NT31/thứ tự trong mạch/Tổng kết A1–A8; cấu trúc và vượt trần → "Đề xuất vòng 1 chưa làm" |
| 2026-12-23 | Sửa storyboard vòng 1 | general-purpose (SendMessage; người viết) | opus | high | `storyboard.md` | giao |
| 2026-12-23 | Sửa storyboard vòng 1 — kết quả | general-purpose (SendMessage) | opus | high | `storyboard.md` | 72 + 11; 0 vượt trần, trung vị 30; bốn trang "Tính đúng:" sát trần 50; mạch 6 A1–A8; mạch 7 08.9 trước 08.10, lời giải có bảng; H8, H10, H14, H17, H19, H20 vẽ lại; §17, §18. Điều phối viên: không gộp s04-03 vào s01-14, không vẽ H22 (trang thành trang có hình, vượt trần 30) — giữ như người viết; §13 đề xuất sửa ghi chú: $p_{\text{chia}}$ đã sửa ở 9ecd293 (đóng); hai câu thêm vào ghi chú (chi phí kiểm tra khóa ngoài S, cận số vòng của ĐỊNH-CỠ-BLOOM) — không làm ở đợt này, deck theo ghi chú (NT3), ghi cho tác giả — chấp nhận |
| 2026-12-23 | Rà độc lập storyboard vòng 2 (claude -p; toàn bài + 7 mạch; --prev vòng 1) | claude CLI | opus | high | `nhan-xet-claude-storyboard-*-vong2.md` | chạy sau khi lượt rà Bài 09 xong (≤ 2 phiên claude -p) |
| 2026-12-23 | Rà độc lập storyboard vòng 2 — kết quả | claude CLI | opus | high | 8 báo cáo `nhan-xet-claude-storyboard-*-vong2.md` | toàn bài 8,5–9; mạch 1: 8–8,5; mạch 2: 7,5–8,5; mạch 3: 8–8,5; mạch 4: 8–8,5; mạch 5: 7–8; mạch 6 (Tổng kết): 6,5–8; mạch 7: 7,5–8; 0 STOP |
| 2026-12-23 | Phân loại vòng 2 (điều phối viên) | — | opus | high | scratchpad `lec08/phan-loai-sb-v2.md` | cùng quy tắc vòng 1; đề xuất đã bác không xét lại |
| 2026-12-23 | Sửa storyboard vòng 2 | general-purpose (SendMessage; người viết) | opus | high | `storyboard.md` | giao |
| 2026-12-23 | Sửa storyboard vòng 2 — kết quả | general-purpose (SendMessage) | opus | high | `storyboard.md` | 72 + 11, 0 vượt trần, trung vị 30; mạch 6 B1–B4, B6; mọi chỗ "không rút ra được"; toàn bài đề xuất 3–10; §19, §20. Điều phối viên: đổi chỗ s04-07/s04-08 (trong mạch) và hiện dần s01-06, s01-14 (mạch mở đầu, NT-DSFA-16 c) được phép → làm luôn; gộp s04-02 vào s01-14 (khác mạch) để tác giả — chấp nhận |
| 2026-12-23 | Rà độc lập storyboard vòng 3 (claude -p; --prev vòng 2) | claude CLI | opus | high | `nhan-xet-claude-storyboard-*-vong3.md` | xếp hàng sau storyboard Bài 09 vòng 2 |
| 2026-12-23 | Sửa thêm (đổi chỗ, hiện dần) — kết quả, rồi hoàn lại đổi chỗ | general-purpose (SendMessage) | opus | high | `storyboard.md` | hiện dần s01-06 (4 lượt), s01-14 (3 lượt) — chấp nhận; đổi chỗ s04-07/s04-08 — điều phối viên rút lại quyết định: NT-DSFA-14 đặt cài đặt trước đánh giá, đưa "Tính đúng" lên trước cài đặt là lệch bước → hoàn lại thứ tự cũ, ghi vào §20 là đề xuất không làm |
| 2026-12-23 | Rà độc lập storyboard vòng 3 — kết quả | claude CLI | opus | high | 8 báo cáo `nhan-xet-claude-storyboard-*-vong3.md` | toàn bài 8,5–9; mạch 1: 8,5–9; mạch 2: 8–8,5; mạch 3: 8,5–9; mạch 4: 8–8,5; mạch 5: 7,5–8,5; mạch 6 (Tổng kết): 7–8,5; mạch 7: 8–8,5; 0 STOP sau 3 vòng — điểm thiếu: mọi phần còn tiêu chí < 9 (thấp nhất trực quan hóa mạch 6: 7) |
| 2026-12-23 | Lượt sửa gọn cuối rồi chốt (quy tắc 3 vòng) | general-purpose (SendMessage; người viết) | opus | high | `storyboard.md` | giao |
| 2026-12-23 | Lượt sửa gọn cuối — kết quả, storyboard chốt | general-purpose (SendMessage) | opus | high | `storyboard.md` §21, §22 | 72 + 11, 0 vượt trần, trung vị 30; chỗ "không rút ra được", nhãn, trực quan hóa mạch 5–6; §22 gom đề xuất ba vòng cho tác giả — chấp nhận, chốt |
| 2026-12-23 | Dựng deck (III.3) | general-purpose | opus | high | deck Bài 08, `img/lec-08/` | giao |
| 2026-12-23 | Dựng deck — kết quả | general-purpose | opus | high | deck v1, 30 SVG `img/lec-08/`, scratchpad `lec08/deck-bao-cao.md` | 83 trang (72 + 11), trung vị 30, 0 vượt trần chưa duyệt; lint 18 mục đều trong §11 (NOTECOPY s01-04, STRUCT fragment mở đầu/Tổng kết; tiêu đề câu hỏi s06-01 theo quyết định vòng 2 — chấp nhận); footer 0 khi có CSS; formula 0; Playwright sạch — chấp nhận. CSS `lec08/css-de-xuat-lec08.css` (40 dòng, phạm vi `.lecture-08`) điều phối viên đã chép vào `lecture-course.css`. Người dựng đã tắt máy chủ 8853 → điều phối viên chạy lại |
| 2026-12-23 | Rà chính xác deck v1 | general-purpose | opus | high | scratchpad `lec08/ra-deck-chinh-xac-v1.md` | giao |
| 2026-12-23 | Rà chính xác deck v1 — kết quả | general-purpose | opus | high | scratchpad `lec08/ra-deck-chinh-xac-v1.md` | 0/0/4/9; mọi số tính lại đúng, check_practice đạt, MMDS tr.138/141 khớp; trung bình: s03-07 thiếu điều kiện ba giá trị băm khác nhau; s06-02 số ví dụ ghi như bảo đảm chung; s06-03, s05-04 không ghi p(k) là cận dưới — chấp nhận |
| 2026-12-23 | Điều phối viên xem ảnh (tờ ảnh trang 50–73) | — | opus | high | scratchpad `lec08/xem-mat-v1.md` | s05-05 listing bị cắt chữ bên phải — yêu cầu sửa |
| 2026-12-23 | Sửa deck theo rà chính xác + xem ảnh (trước vòng rà độc lập 1) | general-purpose (SendMessage; người dựng) | opus | high | deck | giao |
| 2026-12-23 | Sửa theo rà chính xác + xem ảnh — kết quả | general-purpose (SendMessage) | opus | high | deck v2; scratchpad `lec08/deck-bao-cao-v2.md` | 13/13 mục; s05-05 listing ≤ 34 ký tự/dòng; lint 18 mục đã duyệt, trung vị 30; footer, formula, Playwright 0 lỗi. Điều phối viên chép thêm quy tắc padding `pre.ex-code code` (phạm vi `.lecture-08`), chụp lại s05-05 ở 1600×900: đủ chữ; footer 0 — chấp nhận. Ghi chú dòng 1635 (ấn bản 3 với số trang bản 2014) đưa vào danh sách sửa cuối đợt |
| 2026-12-23 | Rà độc lập deck vòng 1 — kết quả | claude CLI | opus | high | 7 báo cáo `nhan-xet-claude-mach*-vong1.md` | mạch 1: 6,5–8; mạch 2: 6,5–8; mạch 3: 7–8; mạch 4: 7–8; mạch 5: 6,5–8; mạch 6 (Tổng kết): 4,5–7; mạch 7: 6–7,5; 0 STOP |
| 2026-12-23 | Phân loại vòng 1 (điều phối viên) | — | opus | high | scratchpad `lec08/phan-loai-v1.md` | như deck Bài 02–04 |
| 2026-12-23 | Sửa deck vòng 1 | general-purpose (SendMessage; biên tập) | opus | high | deck, hình | giao |
| 2026-12-23 | Sửa deck vòng 1 — kết quả | general-purpose (SendMessage) | opus | high | deck v3; scratchpad `lec08/deck-bao-cao-v3.md` | 72 + 14 (recitation dùng 3 trang dư); mạch 6: vấn đề trung tâm đầu mạch (hình ba cột), s06-02 hình chuỗi bốn phương pháp có "vì:", s06-03 cột Vì sao/Giả thiết, s06-04 Tính đúng và chi phí mới, câu tự kiểm tra hiện dần (mạch Tổng kết, được phép); mạch 7 đánh số câu, tên thủ tục VIẾT-HOA, ba hình và ba trang mới (đổi mã trang mạch 7); mạch 1–5 phần lớn sửa, hình s03-02, s03-04, s04-09 hoãn vòng 2; lint 18 mục đã duyệt, trung vị 30; footer 0, formula [], Playwright 0 lỗi — chấp nhận, chờ rà lại chính xác. Storyboard không đồng bộ lại mã trang (deck là sản phẩm; ghi đổi mã ở báo cáo) |
| 2026-12-23 | Rà lại chính xác trang đổi (v3) | general-purpose (SendMessage) | opus | high | scratchpad `lec08/ra-deck-chinh-xac-v2.md` | giao |
| 2026-12-23 | Rà lại chính xác v3 — kết quả | general-purpose (SendMessage) | opus | high | scratchpad `lec08/ra-deck-chinh-xac-v2.md` | 0 số sai; 0/0/1/13: s02-02 bỏ giả thiết "không truy vấn nào quá hai lần"; s04-03 thiếu h(y) đều; hình s06-01 cận viết như giá trị; s06-02 "lệch 1/29" của ví dụ; s06-03 thiếu hai giả thiết Định lý 08.25 — chấp nhận tất cả |
| 2026-12-23 | Sửa trước vòng 2 | general-purpose (SendMessage; biên tập) | opus | high | deck | giao |
| 2026-12-23 | Sửa trước vòng 2 — kết quả | general-purpose (SendMessage) | opus | high | deck v3.1 | 14/14 mục; lint 18 mục đã duyệt, trung vị 30; footer 0, formula [], Playwright 0 lỗi trên 11 trang đổi — chấp nhận. Hai đề xuất cho ghi chú/bài tập ("≤ 3 vòng" ở Thuật toán 08.32; tên thủ tục trong lời giải 08.10, 08.14) vào danh sách sửa cuối đợt |
| 2026-12-23 | Rà độc lập deck vòng 2 (claude -p; --prev 1) | claude CLI | opus | high | `nhan-xet-claude-mach*-vong2.md` | xếp hàng |
| 2026-12-23 | Rà độc lập deck vòng 2 — kết quả | claude CLI | opus | high | 7 báo cáo `nhan-xet-claude-mach*-vong2.md` | mạch 1: 7–8; mạch 2: 7–8; mạch 3: 7,5–8; mạch 4: 7–8,5; mạch 5: 6,5–8; mạch 6 (Tổng kết): 5,5–8; mạch 7: 7,5–8; 0 STOP |
| 2026-12-23 | Phân loại vòng 2 (điều phối viên) | — | opus | high | scratchpad `lec08/phan-loai-v2.md` | cùng quy tắc; làm hình hoãn vòng 1 |
| 2026-12-23 | Sửa deck vòng 2 | general-purpose (SendMessage; biên tập) | opus | high | deck, hình | giao |
| 2026-12-23 | Sửa deck vòng 2 — kết quả | general-purpose (SendMessage) | opus | high | deck v4; scratchpad `lec08/deck-bao-cao-v4.md` | mạch 6: s06-02 lưới 2×2 có lý do và số, s06-03 β=n/m, k*, cận trên p_FP, s06-04 cột "Ví dụ đã chạy", s06-05 phép tính cận; mạch 5: hộp phóng s05-01, trục số s05-06, s05-07 k thực/nguyên; ba hình hoãn s03-02, s03-04 (5 lớp hiện dần), s04-09; mạch 1 s01-02, -05, -06, -15; lint 18 mục đã duyệt, trung vị 30, 72 + 14; footer 0, formula 0, Playwright 0 — chấp nhận, chờ rà lại chính xác |
| 2026-12-23 | Rà lại chính xác trang đổi (v4) | general-purpose (SendMessage) | opus | high | scratchpad `lec08/ra-deck-chinh-xac-v3.md` | giao |
| 2026-12-23 | Rà lại chính xác v4 — kết quả | general-purpose (SendMessage) | opus | high | scratchpad `lec08/ra-deck-chinh-xac-v3.md` | 0 số sai; 0/0/2/6: "6 thứ tự đều" cần hàm băm ngẫu nhiên (cả ghi chú dòng 746 → danh sách sửa cuối đợt); s06-02 thiếu tham số, tên An trùng; s03-07 quy tắc cộng dồn dễ đọc thành tham lam — chấp nhận tất cả |
| 2026-12-23 | Sửa trước commit | general-purpose (SendMessage; biên tập) | opus | high | deck | giao |
| 2026-12-23 | Sửa trước commit — kết quả; commit | general-purpose (SendMessage) | opus | high | deck v4.1 | 8/8 mục; s03-02 giữ hình minh họa G = 6 (hình của trang ý tưởng, số nhất quán, không phải ví dụ thứ hai của mạch — NT23 chấp nhận); điều phối viên: footer 0, formula [], 86 trang 0 katex-error, xem tờ ảnh trang 62–73 — chấp nhận; commit (chu kỳ 1: 2 vòng rà, điểm cuối 5,5–8,5) |
| 2026-12-23 | NT-DSFA-17 (tác giả: bỏ dòng dẫn trang tiêu đề mạch; dòng từ khóa là kiến thức nắm được sau mạch) | general-purpose | opus | high | deck; scratchpad `strand-lead/bao-cao.md` | bỏ mọi `p.strand-lead`; rà dòng từ khóa theo thuật ngữ ghi chú; ghi chú diễn giả trang tiêu đề mạch thành câu thường (không nhãn), 40–100 âm tiết; lint không mục mới, 66 ảnh hai cỡ; điều phối viên xem tờ ảnh 33 trang tiêu đề mạch — chấp nhận |

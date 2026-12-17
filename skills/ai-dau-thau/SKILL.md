---
name: ai-dau-thau
description: Phân tích hồ sơ mời thầu (E-HSMT) theo Luật Đấu thầu 2023 (22/2023/QH15) và Nghị định 24/2024/NĐ-CP trên Hệ thống mạng đấu thầu quốc gia (muasamcong.mpi.gov.vn), trích xuất tiêu chuẩn đánh giá, checklist E-HSDT, bảo lãnh dự thầu và cảnh báo lỗi loại trực tiếp.
metadata:
  code: AI-32
  title: "AI Đấu Thầu"
  group: "Việt Nam"
  priority: null
  target_users: "Nhà thầu"
  menu_categories: ["New Skills", "Business", "Documents", "Made for Vietnam"]
  version: "1.0.0"
---

# AI Đấu Thầu

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.

Kỹ năng này giúp nhà thầu đọc hiểu nhanh **Hồ sơ mời thầu qua mạng (E-HSMT)**, bóc tách chính xác các yêu cầu pháp lý, năng lực - kinh nghiệm, kỹ thuật, tài chính theo **Luật Đấu thầu số 22/2023/QH15** và **Nghị định 24/2024/NĐ-CP**, đồng thời lập checklist chuẩn bị **E-HSDT** trên `muasamcong.mpi.gov.vn` và cảnh báo sớm các lỗi dẫn đến bị loại trực tiếp.

## Khi nào kích hoạt (When to Use)

- Khi doanh nghiệp tải về tệp E-HSMT (PDF/Word/bảng dữ liệu) và cần tóm tắt nhanh các điều kiện tiên quyết, thời điểm đóng thầu, giá trị bảo đảm dự thầu.
- Khi cần bóc tách **Bảng tiêu chuẩn đánh giá** ở Chương III (Tính hợp lệ, Năng lực & Kinh nghiệm, Kỹ thuật, Tài chính/Giá) thành danh mục việc cần làm cho từng bộ phận.
- Khi cần lập **Checklist hồ sơ dự thầu (E-HSDT)** phân biệt rõ phần nhập trực tiếp trên webform của Hệ thống mạng đấu thầu quốc gia và phần tệp đính kèm.
- Khi cần rà soát rủi ro, kiểm tra điều khoản dễ gây hiểu nhầm (hiệu lực E-HSDT, bảo lãnh dự thầu, hợp đồng tương tự, nhân sự chủ chốt, thiết bị thi công) để tránh lỗi loại trực tiếp.
- Khi cần soạn văn bản đề nghị **làm rõ E-HSMT** gửi Bên mời thầu trước thời điểm đóng thầu khi phát hiện thông số kỹ thuật hoặc tiêu chí năng lực có dấu hiệu mâu thuẫn, hạn chế cạnh tranh.

## Thông tin đầu vào & Khai thác ngữ cảnh (Inputs & Smart Defaults)

Thu thập 5 thông tin đầu vào; nếu thiếu dữ liệu, áp dụng **Smart Defaults** và đánh dấu rõ những mục cần nhà thầu đối chiếu lại với E-HSMT gốc:

1. **Nội dung E-HSMT hoặc thông tin gói thầu** *(Bắt buộc)*: Văn bản trích từ Chương I (Chỉ dẫn nhà thầu), Chương II (Bảng dữ liệu đấu thầu - BDL), Chương III (Tiêu chuẩn đánh giá) và Chương V (Yêu cầu kỹ thuật).
2. **Lĩnh vực gói thầu** *(Default: Tự suy luận từ E-HSMT - Hàng hóa / Xây lắp / Phi tư vấn / Tư vấn)*: Quyết định phương pháp đánh giá (giá thấp nhất, giá đánh giá, hay kỹ thuật kết hợp giá).
3. **Hình thức tham dự của nhà thầu** *(Default: Nhà thầu độc lập)*: Nếu là **Liên danh**, phải bổ sung thỏa thuận liên danh và phân chia tỷ lệ/trách nhiệm từng thành viên.
4. **Quy mô doanh nghiệp** *(Default: Doanh nghiệp vừa và nhỏ - SMEs nếu gói thầu áp dụng ưu đãi theo Nghị định 24/2024/NĐ-CP)*: Kiểm tra điều kiện tham dự gói thầu chỉ dành cho doanh nghiệp cấp nhỏ/siêu nhỏ.
5. **Mức độ chi tiết mong muốn** *(Default: Đầy đủ cả Bảng tóm tắt + Checklist E-HSDT + Cảnh báo lỗi loại trực tiếp)*.

## Quy trình thực hiện chuẩn (Step-by-Step Workflow)

### Bước 1: Trích xuất Thông tin Cốt lõi từ Bảng dữ liệu đấu thầu (Chương II)
- Ghi nhận chính xác: Tên gói thầu, Mã TBMT, Bên mời thầu/Chủ đầu tư, Nguồn vốn, Hình thức/Phương thức lựa chọn nhà thầu (1 giai đoạn 1 túi hồ sơ hay 1 giai đoạn 2 túi hồ sơ).
- Khóa các mốc thời gian và thông số sống còn:
  - **Thời điểm đóng thầu** (giờ, ngày/tháng/năm trên Hệ thống).
  - **Thời gian có hiệu lực của E-HSDT** (số ngày kể từ ngày có thời điểm đóng thầu).
  - **Giá trị và thời gian hiệu lực của Bảo đảm dự thầu**: Đối chiếu chặt chẽ quy tắc hiệu lực bảo lãnh ≥ hiệu lực E-HSDT + 30 ngày, đúng tên Bên mời thầu thụ hưởng và hình thức bảo lãnh (bảo lãnh điện tử hoặc scan đính kèm).

### Bước 2: Bóc tách 4 Nhóm Tiêu chuẩn Đánh giá (Chương III)
1. **Tính hợp lệ của E-HSDT**: Tư cách hợp lệ (đã đăng ký trên Hệ thống mạng đấu thầu quốc gia, hạch toán tài chính độc lập, không đang trong thời gian bị cấm/đình chỉ tham dự thầu), bảo đảm dự thầu hợp lệ, đơn dự thầu, thỏa thuận liên danh (nếu có).
2. **Năng lực và Kinh nghiệm**:
   - **Tài chính**: Doanh thu bình quân hằng năm (thường 3 năm tài chính gần nhất), giá trị tài sản ròng năm gần nhất dương, hoàn thành nghĩa vụ thuế.
   - **Hợp đồng tương tự**: Số lượng, giá trị tối thiểu (thường ≥ 50% hoặc 70% giá gói thầu tùy loại), tính chất tương tự và thời gian hoàn thành.
   - **Nhân sự chủ chốt & Thiết bị chủ yếu**: Bằng cấp, chứng chỉ hành nghề, số năm kinh nghiệm vị trí tương đương; giấy tờ chứng minh quyền sở hữu hoặc hợp đồng nguyên tắc đi thuê thiết bị.
3. **Đánh giá về Kỹ thuật**: Chấm theo tiêu chí **Đạt / Không đạt** hoặc **Chấm điểm** (nêu rõ điểm tối thiểu để đạt kỹ thuật, đặc biệt các thông số kỹ thuật bắt buộc không được sai khác và yêu cầu về mẫu mã, xuất xứ, CO/CQ).
4. **Đánh giá về Tài chính / Giá**: Giá dự thầu sau sửa lỗi, hiệu chỉnh sai lệch (nếu có), công thức quy đổi chi phí vòng đời (nếu dùng phương pháp giá đánh giá), ưu đãi hàng hóa sản xuất trong nước / nhà thầu sử dụng lao động nữ, thương binh hoặc SMEs theo Luật Đấu thầu 2023.

### Bước 3: Lập Checklist E-HSDT (Webform vs. Đính kèm)
- Phân tách rõ 2 cột thao tác trên `muasamcong.mpi.gov.vn`:
  - **Nhập trực tiếp trên Webform**: Đơn dự thầu, Bảng giá dự thầu, Kê khai doanh thu, Hợp đồng tương tự, Nhân sự chủ chốt, Thiết bị chủ yếu.
  - **Scan & Đính kèm (PDF/Zip có chữ ký số)**: Bảo lãnh dự thầu điện tử hoặc bản scan, Hợp đồng tương tự + Biên bản nghiệm thu/Thanh lý + Hóa đơn GTGT, Bằng cấp/HĐLĐ nhân sự, Catalogue/CO-CQ (với hàng hóa) hoặc Biện pháp thi công (với xây lắp).

### Bước 4: Rà soát Cảnh báo Lỗi Loại trực tiếp & Lộ trình Chuẩn bị
- Liệt kê các lỗi phổ biến gây loại ngay ở bước đánh giá tính hợp lệ và kỹ thuật:
  - Thiếu bảo lãnh dự thầu hoặc sai tên bên thụ hưởng, thiếu số tiền, thiếu ngày hiệu lực.
  - Thiếu thỏa thuận liên danh hoặc người ký đơn dự thầu không đúng thẩm quyền (thiếu giấy ủy quyền).
  - Không đáp ứng tiêu chí kỹ thuật "Đạt/Không đạt" ở các thông số bắt buộc.
  - Dữ liệu kê khai trên Webform mâu thuẫn với tài liệu PDF đính kèm.
- Đề xuất lịch trình lùi từ ngày đóng thầu (ví dụ: T-7 ngày chốt liên danh & đề nghị ngân hàng phát hành bảo lãnh, T-3 ngày hoàn thiện kỹ thuật & giá, T-1 ngày kiểm tra chữ ký số và nộp thử trên Hệ thống).

### Lưu ý Trọng tâm theo Luật Đấu thầu 2023 (22/2023/QH15) & NĐ 24/2024/NĐ-CP

| Điểm cần kiểm tra | Quy định & Nguyên tắc áp dụng thực tế |
|---|---|
| **Hiệu lực Bảo đảm dự thầu** | Luôn phải lớn hơn hoặc bằng `Thời gian có hiệu lực E-HSDT + 30 ngày`. |
| **Tài khoản trên muasamcong.mpi.gov.vn** | Nhà thầu (và từng thành viên liên danh) phải có trạng thái hoạt động hợp lệ, không bị khóa/đình chỉ tại thời điểm đóng thầu. |
| **Ưu đãi trong đấu thầu** | Kiểm tra tỷ lệ chi phí sản xuất trong nước (≥ 25% hoặc ≥ 50% với hàng hóa) và ưu đãi doanh nghiệp nhỏ/siêu nhỏ, lao động nữ/thương binh (≥ 25%). |
| **Làm rõ E-HSDT** | Chỉ được làm rõ tài liệu chứng minh năng lực/kinh nghiệm hoặc nội dung chưa rõ; **không** được thay đổi bản chất giá dự thầu hoặc thay thế hàng hóa không đạt kỹ thuật sau khi mở thầu. |
| **Chữ ký số & Thời hạn nộp** | Nộp trước thời điểm đóng thầu tối thiểu 4-6 giờ để tránh nghẽn mạng hoặc lỗi chứng thư số USB Token hết hạn. |

## Cấu trúc đầu ra (Output Deliverable Blueprint)

Trình bày rõ ràng theo 5 khối chuẩn để đội đấu thầu phân công ngay:

1. **Bảng Tóm tắt Gói thầu & Các mốc Sống còn** (Mã TBMT, Đóng thầu, Hiệu lực E-HSDT, Bảo lãnh dự thầu).
2. **Ma trận Tiêu chuẩn Đánh giá** (4 phần: Hợp lệ - Năng lực/Kinh nghiệm - Kỹ thuật - Tài chính).
3. **Checklist Hồ sơ Dự thầu (E-HSDT)** phân loại theo Webform vs. Tài liệu đính kèm và Bộ phận phụ trách.
4. **Cảnh báo Rủi ro & Lỗi Loại trực tiếp** cần kiểm tra chéo trước khi bấm nộp.
5. **Câu hỏi cần làm rõ E-HSMT** (nếu phát hiện điều khoản mâu thuẫn hoặc hạn chế cạnh tranh cần gửi yêu cầu làm rõ trên Hệ thống).

> **Lưu ý xuất bản:** Mọi yêu cầu thiếu dữ liệu từ E-HSMT phải được đánh dấu `[Cần đối chiếu BDL/Chương III]` để tránh suy đoán sai điều kiện tiên quyết.
> Khi gói thầu có nhiều phần (lô), cần tách riêng Bảng tiêu chuẩn đánh giá và Bảo đảm dự thầu cho từng phần tương ứng.

## Tiêu chuẩn chất lượng & Kiểm chứng (Validation Checklist)

Trước khi hoàn tất, đối chiếu mẫu chuẩn tại [references/templates.md](./references/templates.md) và kiểm tra:

- [ ] **Đúng hành lang pháp lý**: Tham chiếu đúng Luật Đấu thầu 22/2023/QH15 và Nghị định 24/2024/NĐ-CP (không dùng mốc cũ của Luật 43/2013 hoặc NĐ 63/2014).
- [ ] **Khớp số liệu bảo lãnh**: Kiểm tra công thức thời gian hiệu lực bảo đảm dự thầu ≥ hiệu lực E-HSDT + 30 ngày.
- [ ] **Phân tách Webform & Đính kèm**: Chỉ rõ tài liệu nào khai trên hệ thống và tài liệu nào phải scan đính kèm để tránh nộp thiếu.
- [ ] **Không bịa số liệu**: Mọi con số về doanh thu, giá trị hợp đồng tương tự, điểm kỹ thuật phải bám sát đoạn trích E-HSMT; mục nào thiếu thông tin phải ghi rõ `[Cần kiểm tra lại BDL/Chương III]`.
- [ ] **Có cảnh báo loại trực tiếp**: Nêu ít nhất 3-5 điểm dễ rớt nhất phù hợp với đúng loại gói thầu (Hàng hóa / Xây lắp / Dịch vụ).
- [ ] **Kiểm tra điều kiện Liên danh (nếu có)**: Nhắc rõ tỷ lệ đảm nhận công việc của từng thành viên, trách nhiệm liên đới và yêu cầu từng thành viên đều phải đáp ứng tư cách hợp lệ.
- [ ] **Khớp mốc thời gian**: Đảm bảo lịch trình chuẩn bị (bảo lãnh ngân hàng, công chứng/ký số, nộp thử) kết thúc trước thời điểm đóng thầu ít nhất 4-6 giờ.
- [ ] **Rà soát câu hỏi làm rõ**: Nếu phát hiện tiêu chí kỹ thuật chỉ định nhãn hiệu/xuất xứ bất hợp lý (trừ trường hợp đặc thù theo quy định), gợi ý sẵn câu hỏi đề nghị làm rõ E-HSMT.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng). |

Mẫu HTML/CSS in A4 chuẩn được đính kèm tại `templates/mau-van-ban-a4-nd30.html`.

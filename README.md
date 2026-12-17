# AI Đấu Thầu (`AI-32`)

> **Đọc hồ sơ mời thầu và liệt kê giấy tờ cần có.** — Dành cho **Nhà thầu** | Phân nhóm: **Việt Nam** | Danh mục: `New Skills, Business, Documents, Made for Vietnam`

Đọc hồ sơ mời thầu và liệt kê giấy tờ cần có.

---

## Khi nào sử dụng (When to Use)

- Khi doanh nghiệp tải về tệp E-HSMT (PDF/Word/bảng dữ liệu) và cần tóm tắt nhanh các điều kiện tiên quyết, thời điểm đóng thầu, giá trị bảo đảm dự thầu.
- Khi cần bóc tách **Bảng tiêu chuẩn đánh giá** ở Chương III (Tính hợp lệ, Năng lực & Kinh nghiệm, Kỹ thuật, Tài chính/Giá) thành danh mục việc cần làm cho từng bộ phận.
- Khi cần lập **Checklist hồ sơ dự thầu (E-HSDT)** phân biệt rõ phần nhập trực tiếp trên webform của Hệ thống mạng đấu thầu quốc gia và phần tệp đính kèm.
- Khi cần rà soát rủi ro, kiểm tra điều khoản dễ gây hiểu nhầm (hiệu lực E-HSDT, bảo lãnh dự thầu, hợp đồng tương tự, nhân sự chủ chốt, thiết bị thi công) để tránh lỗi loại trực tiếp.
- Khi cần soạn văn bản đề nghị **làm rõ E-HSMT** gửi Bên mời thầu trước thời điểm đóng thầu khi phát hiện thông số kỹ thuật hoặc tiêu chí năng lực có dấu hiệu mâu thuẫn, hạn chế cạnh tranh.

## Quy trình thực hiện (Workflow)

1. **Tính hợp lệ của E-HSDT**: Tư cách hợp lệ (đã đăng ký trên Hệ thống mạng đấu thầu quốc gia, hạch toán tài chính độc lập, không đang trong thời gian bị cấm/đình chỉ tham dự thầu), bảo đảm dự thầu hợp lệ, đơn dự thầu, thỏa thuận liên danh (nếu có).
2. **Năng lực và Kinh nghiệm**:
3. **Đánh giá về Kỹ thuật**: Chấm theo tiêu chí **Đạt / Không đạt** hoặc **Chấm điểm** (nêu rõ điểm tối thiểu để đạt kỹ thuật, đặc biệt các thông số kỹ thuật bắt buộc không được sai khác và yêu cầu về mẫu mã, xuất xứ, CO/CQ).
4. **Đánh giá về Tài chính / Giá**: Giá dự thầu sau sửa lỗi, hiệu chỉnh sai lệch (nếu có), công thức quy đổi chi phí vòng đời (nếu dùng phương pháp giá đánh giá), ưu đãi hàng hóa sản xuất trong nước / nhà thầu sử dụng lao động nữ, thương binh hoặc SMEs theo Luật Đấu thầu 2023.

## Tài liệu bên trong

- [skills/ai-dau-thau/SKILL.md](./skills/ai-dau-thau/SKILL.md) — Hướng dẫn vận hành, Smart Defaults, cấu trúc đầu ra và Checklist kiểm chứng.
- [skills/ai-dau-thau/references/templates.md](./skills/ai-dau-thau/references/templates.md) — Biểu mẫu copy-ready & ví dụ thực tế tiếng Việt.

---

## Cài đặt (Installation)

```bash
git clone https://github.com/vbc-official/ai-dau-thau.git
```

### Antigravity (dạng Plugin)
Chép thư mục `ai-dau-thau/` vào:
- **Windows:** `%USERPROFILE%\.gemini\config\plugins\ai-dau-thau\`
- **macOS / Linux:** `~/.gemini/config/plugins/ai-dau-thau/`

### Antigravity / Gemini CLI / Claude Code / Codex / Cursor (dạng Skill độc lập)
Chép thư mục `skills/ai-dau-thau/` vào thư mục skills tương ứng (`~/.gemini/config/skills/`, `~/.claude/skills/`, hoặc `.agents/skills/` trong dự án).

---

## Giấy phép

Phát hành theo giấy phép **[MIT License](./LICENSE)** — Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (Cộng đồng Doanh nghiệp Việt Nam).
Thuộc bộ sưu tập [vbc-official/ai-skills](https://github.com/vbc-official/ai-skills).

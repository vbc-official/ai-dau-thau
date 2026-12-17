# AI Đấu Thầu

> **Đọc hồ sơ mời thầu và liệt kê giấy tờ cần có.** - Dành cho **Nhà thầu** | Phân nhóm: **Việt Nam** | Danh mục: `New Skills, Business, Documents, Made for Vietnam`

Đọc hồ sơ mời thầu và liệt kê giấy tờ cần có.

---

## Khi nào sử dụng (When to Use)

- Khi doanh nghiệp tải về tệp E-HSMT (PDF/Word/bảng dữ liệu) và cần tóm tắt nhanh các điều kiện tiên quyết, thời điểm đóng thầu, giá trị bảo đảm dự thầu.
- Khi cần bóc tách **Bảng tiêu chuẩn đánh giá** ở Chương III (Tính hợp lệ, Năng lực & Kinh nghiệm, Kỹ thuật, Tài chính/Giá) thành danh mục việc cần làm cho từng bộ phận.
- Khi cần lập **Checklist hồ sơ dự thầu (E-HSDT)** phân biệt rõ phần nhập trực tiếp trên webform của Hệ thống mạng đấu thầu quốc gia và phần tệp đính kèm.
- Khi cần rà soát rủi ro, kiểm tra điều khoản dễ gây hiểu nhầm (hiệu lực E-HSDT, bảo lãnh dự thầu, hợp đồng tương tự, nhân sự chủ chốt, thiết bị thi công) để tránh lỗi loại trực tiếp.
- Khi cần soạn văn bản đề nghị **làm rõ E-HSMT** gửi Bên mời thầu trước thời điểm đóng thầu khi phát hiện thông số kỹ thuật hoặc tiêu chí năng lực có dấu hiệu mâu thuẫn, hạn chế cạnh tranh.

## Quy trình thực hiện (Workflow)

1. Trích xuất Thông tin Cốt lõi từ Bảng dữ liệu đấu thầu (Chương II)
2. Bóc tách 4 Nhóm Tiêu chuẩn Đánh giá (Chương III)
3. Lập Checklist E-HSDT (Webform vs. Đính kèm)
4. Rà soát Cảnh báo Lỗi Loại trực tiếp & Lộ trình Chuẩn bị
5. Lưu ý Trọng tâm theo Luật Đấu thầu 2023 (22/2023/QH15) & NĐ 24/2024/NĐ-CP

## Tài liệu bên trong

- [skills/ai-dau-thau/SKILL.md](./skills/ai-dau-thau/SKILL.md) - Hướng dẫn vận hành, Smart Defaults, cấu trúc đầu ra và Checklist kiểm chứng.
- [skills/ai-dau-thau/references/templates.md](./skills/ai-dau-thau/references/templates.md) - Biểu mẫu copy-ready & ví dụ thực tế tiếng Việt.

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

Phát hành theo giấy phép **[MIT License](./LICENSE)** - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (Cộng đồng Doanh nghiệp Việt Nam).
Thuộc bộ sưu tập [vbc-official/ai-skills](https://github.com/vbc-official/ai-skills).

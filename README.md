# AI Đấu Thầu

> **EN:** Analyze tender dossiers (E-HSMT) and document checklists | **VI:** Đọc hồ sơ mời thầu và liệt kê giấy tờ cần có
> **Target Users / Đối tượng:** Contractors / Nhà thầu | **Group:** Việt Nam | **Categories:** `New Skills, Business, Documents, Made for Vietnam`

Analyze tender dossiers (E-HSMT) and document checklists. Đọc hồ sơ mời thầu và liệt kê giấy tờ cần có.

---

## When to Use / Khi nào sử dụng

- Khi doanh nghiệp tải về tệp E-HSMT (PDF/Word/bảng dữ liệu) và cần tóm tắt nhanh các điều kiện tiên quyết, thời điểm đóng thầu, giá trị bảo đảm dự thầu.
- Khi cần bóc tách **Bảng tiêu chuẩn đánh giá** ở Chương III (Tính hợp lệ, Năng lực & Kinh nghiệm, Kỹ thuật, Tài chính/Giá) thành danh mục việc cần làm cho từng bộ phận.
- Khi cần lập **Checklist hồ sơ dự thầu (E-HSDT)** phân biệt rõ phần nhập trực tiếp trên webform của Hệ thống mạng đấu thầu quốc gia và phần tệp đính kèm.
- Khi cần rà soát rủi ro, kiểm tra điều khoản dễ gây hiểu nhầm (hiệu lực E-HSDT, bảo lãnh dự thầu, hợp đồng tương tự, nhân sự chủ chốt, thiết bị thi công) để tránh lỗi loại trực tiếp.
- Khi cần soạn văn bản đề nghị **làm rõ E-HSMT** gửi Bên mời thầu trước thời điểm đóng thầu khi phát hiện thông số kỹ thuật hoặc tiêu chí năng lực có dấu hiệu mâu thuẫn, hạn chế cạnh tranh.

## Workflow / Quy trình thực hiện

1. Trích xuất Thông tin Cốt lõi từ Bảng dữ liệu đấu thầu (Chương II)
2. Bóc tách 4 Nhóm Tiêu chuẩn Đánh giá (Chương III)
3. Lập Checklist E-HSDT (Webform vs. Đính kèm)
4. Rà soát Cảnh báo Lỗi Loại trực tiếp & Lộ trình Chuẩn bị
5. Lưu ý Trọng tâm theo Luật Đấu thầu 2023 (22/2023/QH15) & NĐ 24/2024/NĐ-CP

## Inside This Skill / Tài liệu bên trong

- [skills/ai-dau-thau/SKILL.md](./skills/ai-dau-thau/SKILL.md) - Operating manual, Smart Defaults, output blueprint, and validation checklist.
- [skills/ai-dau-thau/references/templates.md](./skills/ai-dau-thau/references/templates.md) - Copy-ready English & Vietnamese templates and worked examples.

---

## Installation / Cài đặt

```bash
git clone https://github.com/vbc-official/ai-dau-thau.git
```

### Antigravity (Plugin)
Copy `ai-dau-thau/` into your plugins directory / Chép thư mục `ai-dau-thau/` vào:
- **Windows:** `%USERPROFILE%\.gemini\config\plugins\ai-dau-thau\`
- **macOS / Linux:** `~/.gemini/config/plugins/ai-dau-thau/`

### Antigravity / Gemini CLI / Claude Code / Codex / Cursor (Standalone Skill)
Copy `skills/ai-dau-thau/` into `~/.gemini/config/skills/`, `~/.claude/skills/`, or `.agents/skills/` in your project.

---

## Core Capabilities & Functional Overview / Chức năng Cốt lõi

1. **Structured AI Execution:** Loads the full operating manual in `skills/ai-dau-thau/SKILL.md` and bilingual templates in `skills/ai-dau-thau/references/templates.md`.
2. **Input Schema Validation:** Validates required context fields (`goal`, `context`, `audience`, `outputFormat`) before execution.
3. **5-Language CLI Tooling (`scripts/`):** Ships ready-to-run utilities in **Python, TypeScript, JavaScript, Shell, and PowerShell**.

### Sample Prompts / Câu lệnh mẫu
- *"Khi doanh nghiệp tải về tệp E-HSMT (PDF/Word/bảng dữ liệu) và cần tóm tắt nhanh các điều kiện tiên quyết, thời điểm đóng thầu, giá trị bảo đảm dự thầu"*
- *"Khi cần bóc tách Bảng tiêu chuẩn đánh giá ở Chương III (Tính hợp lệ, Năng lực & Kinh nghiệm, Kỹ thuật, Tài chính/Giá) thành danh mục việc cần làm cho từng bộ phận"*
- *"Khi cần lập Checklist hồ sơ dự thầu (E-HSDT) phân biệt rõ phần nhập trực tiếp trên webform của Hệ thống mạng đấu thầu quốc gia và phần tệp đính kèm"*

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

## Multi-Language CLI Runners (`scripts/`)

| Language | File | Sample Commands |
| :--- | :--- | :--- |
| **Python** | `scripts/run_skill.py` | `python scripts/run_skill.py --template input.json` / `--validate input.json` |
| **TypeScript** | `scripts/skill_runner.ts` | `node scripts/skill_runner.ts --validate input.json` |
| **JavaScript** | `scripts/validate_skill.js` | `node scripts/validate_skill.js --template input.json` |
| **Shell (Bash)** | `scripts/quickstart.sh` | `bash scripts/quickstart.sh --info` |
| **PowerShell** | `scripts/Invoke-Skill.ps1` | `pwsh -File scripts/Invoke-Skill.ps1 -Mode Info` |

---

## License / Giấy phép

Released under the **[MIT License](./LICENSE)** - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
Published by [Vietnam Enterprise Community Development Co., Ltd. (VBC)](https://github.com/vbc-official).

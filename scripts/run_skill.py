#!/usr/bin/env python3
"""Python CLI runner for ai-dau-thau."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "slug": "ai-dau-thau",
  "title": "AI Đấu Thầu - Analyze tender dossiers (E-HSMT) and document checklists | Đọc hồ sơ mời thầu và liệt kê giấy tờ cần có",
  "description": "Analyze tender dossiers (E-HSMT) and document checklists. Đọc hồ sơ mời thầu và liệt kê giấy tờ cần có. Target: Contractors / Nhà thầu.",
  "prompts": [
    "Khi doanh nghiệp tải về tệp E-HSMT (PDF/Word/bảng dữ liệu) và cần tóm tắt nhanh các điều kiện tiên quyết, thời điểm đóng thầu, giá trị bảo đảm dự thầu",
    "Khi cần bóc tách Bảng tiêu chuẩn đánh giá ở Chương III (Tính hợp lệ, Năng lực & Kinh nghiệm, Kỹ thuật, Tài chính/Giá) thành danh mục việc cần làm cho từng bộ phận",
    "Khi cần lập Checklist hồ sơ dự thầu (E-HSDT) phân biệt rõ phần nhập trực tiếp trên webform của Hệ thống mạng đấu thầu quốc gia và phần tệp đính kèm"
  ],
  "requiredFields": [
    "goal",
    "context",
    "audience",
    "outputFormat"
  ]
}""")


def build_template() -> Dict[str, str]:
    return {field: "" for field in SKILL_SPEC["requiredFields"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    missing: List[str] = []
    present: List[str] = []
    for field in SKILL_SPEC["requiredFields"]:
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    return {"slug": SKILL_SPEC["slug"], "ready": len(missing) == 0, "present": present, "missing": missing}


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    args = parser.parse_args()
    if args.template:
        Path(args.template).write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return 0
    if args.validate:
        report = validate_payload(json.loads(Path(args.validate).read_text(encoding="utf-8")))
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    print(json.dumps({"slug": SKILL_SPEC["slug"], "title": SKILL_SPEC["title"], "fields": SKILL_SPEC["requiredFields"]}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

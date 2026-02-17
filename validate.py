#!/usr/bin/env python3
"""
Validate all AppProfileSafe application definition templates against the XSD schema.

Usage:
    python validate.py              # validate all .xml files in all subdirectories
    python validate.py browsers/    # validate only templates in browsers/

Exit codes:
    0 = all templates valid
    1 = one or more validation errors
"""

import glob
import os
import sys
from pathlib import Path

try:
    from lxml import etree
except ImportError:
    print("Error: lxml is required. Install with: pip install lxml")
    sys.exit(1)

REPO_ROOT = Path(__file__).parent
SCHEMA_PATH = REPO_ROOT / "schema" / "AppProfileSafe_App-v1_0_0.xsd"
TEMPLATE_DIRS = ["browsers", "office", "enterprise", "developer", "community"]

REQUIRED_COMMENT_FIELDS = ["Scope:", "Context:", "Versions:"]


def load_schema():
    if not SCHEMA_PATH.exists():
        print(f"Error: Schema not found at {SCHEMA_PATH}")
        sys.exit(1)
    with open(SCHEMA_PATH, "rb") as f:
        return etree.XMLSchema(etree.parse(f))


def find_templates(search_path=None):
    if search_path:
        pattern = os.path.join(search_path, "**", "*.xml")
    else:
        templates = []
        for d in TEMPLATE_DIRS:
            dir_path = REPO_ROOT / d
            if dir_path.exists():
                templates.extend(sorted(dir_path.glob("*.xml")))
        return templates
    return sorted(Path(p) for p in glob.glob(pattern, recursive=True))


def check_comment_header(filepath):
    """Check that the XML file contains the required comment fields."""
    issues = []
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    for field in REQUIRED_COMMENT_FIELDS:
        if field not in content:
            issues.append(f"Missing comment field: {field}")

    return issues


def validate_templates(search_path=None):
    schema = load_schema()
    templates = find_templates(search_path)

    if not templates:
        print("No templates found.")
        return 0

    errors = 0
    total = len(templates)

    for filepath in templates:
        rel_path = filepath.relative_to(REPO_ROOT) if filepath.is_relative_to(REPO_ROOT) else filepath
        try:
            doc = etree.parse(str(filepath))

            # XSD validation
            if not schema.validate(doc):
                print(f"  \u2717 {rel_path}")
                for err in schema.error_log:
                    print(f"      XSD: {err.message}")
                errors += 1
                continue

            # Comment header check
            header_issues = check_comment_header(filepath)
            if header_issues:
                print(f"  \u26a0 {rel_path} (valid XML, missing metadata)")
                for issue in header_issues:
                    print(f"      {issue}")
                # Warning only — don't count as error for XSD validation
                print(f"  \u2713 {rel_path}")
            else:
                print(f"  \u2713 {rel_path}")

        except etree.XMLSyntaxError as e:
            print(f"  \u2717 {rel_path}")
            print(f"      Parse error: {e}")
            errors += 1

    print(f"\n{total} templates checked, {errors} error(s).")
    return errors


if __name__ == "__main__":
    search = sys.argv[1] if len(sys.argv) > 1 else None
    error_count = validate_templates(search)
    sys.exit(1 if error_count > 0 else 0)

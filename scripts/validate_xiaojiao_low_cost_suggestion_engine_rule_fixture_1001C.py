from __future__ import annotations

import argparse
import json
import sys
import zipfile
from pathlib import Path


STAGE_CODE = "1001C_LOW_COST_SUGGESTION_ENGINE_RULE_FIXTURE"
FINAL_STATUS = "XIAOJIAO_LOW_COST_SUGGESTION_ENGINE_RULE_FIXTURE_PASS"
SLUG = "xiaojiao_low_cost_suggestion_engine_rule_fixture_1001C"
MARKER = "ALL_1001C_LOW_COST_SUGGESTION_ENGINE_RULE_FIXTURE_CHECKS_OK"
NEXT_STAGE = "1001D_GENERATION_PIPELINE_CONTEXT_TRIMMING_FIXTURE_PENDING_REVIEW"
DEFERRED_STAGE = "1000F_MODEL_CANDIDATE_AND_RESOURCE_CONTEXT_INTEGRATION"
FIXTURE_REL = f"samples/{SLUG}/low_cost_suggestion_rule_fixture_1001C.json"

REQUIRED_FAMILIES = [
    "status_notice",
    "reminder",
    "gap_notice",
    "onboarding_guide",
    "confirmation",
]

REQUIRED_OUTPUT_FIELDS = [
    "suggestion_id",
    "family",
    "template_id",
    "source",
    "attach_to",
    "teacher_text",
    "actions",
    "model_call_required",
    "provider_called",
    "llm_escalation",
    "token_cost",
]

REQUIRED_FILES = [
    "docs/foundation/xiaojiao_work_state_manager_and_composer_rule_fixture_1001B.md",
    "docs/foundation/xiaojiao_work_state_manager_and_composer_rule_fixture_1001B.json",
    "docs/audit/xiaojiao_work_state_manager_and_composer_rule_fixture_1001B_review_decision.md",
    "docs/audit/xiaojiao_work_state_manager_and_composer_rule_fixture_1001B_review_decision.json",
    "samples/xiaojiao_work_state_manager_and_composer_rule_fixture_1001B/work_state_composer_rule_fixture_1001B.json",
    f"docs/foundation/{SLUG}.md",
    f"docs/foundation/{SLUG}.json",
    FIXTURE_REL,
    f"docs/audit/{SLUG}_report.md",
    f"docs/audit/{SLUG}_result.json",
    f"docs/audit/{SLUG}_checklist.json",
    f"docs/audit_packages/{SLUG}_manifest.json",
    f"scripts/validate_{SLUG}.py",
]

HARD_FALSE_KEYS = [
    "runtime_change_allowed",
    "ui_implementation_allowed",
    "real_frontend_modification_allowed",
    "provider_model_call_allowed",
    "database_write_allowed",
    "memory_write_allowed",
    "feishu_write_allowed",
    "formal_export_allowed",
    "classroom_student_runtime_allowed",
    "enter_1000F_allowed",
    "enter_1001D_allowed",
    "old_sealed_stage_modification_allowed",
    "full_repo_blind_rename_allowed",
]

BOUNDARY_FALSE_KEYS = [
    "real_suggestion_engine_implemented",
    "real_ui_implemented",
    "real_frontend_modified",
    "runtime_connected",
    "provider_model_called",
    "database_written",
    "memory_written",
    "feishu_written",
    "formal_export_created",
    "classroom_student_runtime_connected",
    "old_sealed_stage_modified",
    "full_repo_blind_rename_performed",
    "entered_1000F",
    "entered_1001D",
]

FORBIDDEN_ZIP_PARTS = [
    ".env",
    "token",
    "secret",
    "node_modules",
    "__pycache__",
    ".db",
    ".sqlite",
    "student_data",
    "provider_raw",
]


def fail(message: str) -> None:
    raise SystemExit(f"VALIDATION_FAILED: {message}")


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"cannot read JSON {path}: {exc}")


def assert_false(mapping: dict, key: str) -> None:
    if mapping.get(key) is not False:
        fail(f"expected false for {key}")


def validate_zero_cost(block: dict, label: str) -> None:
    if block.get("model_call_required") is not False:
        fail(f"{label} model_call_required must be false")
    if block.get("provider_called") is not False:
        fail(f"{label} provider_called must be false")
    if block.get("llm_escalation") is not False:
        fail(f"{label} llm_escalation must be false")
    if block.get("token_cost") != 0:
        fail(f"{label} token_cost must be 0")


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=None)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[1]

    for rel in REQUIRED_FILES:
        if not (root / rel).exists():
            fail(f"missing required file: {rel}")

    contract = load_json(root / f"docs/foundation/{SLUG}.json")
    fixture = load_json(root / FIXTURE_REL)
    checklist = load_json(root / f"docs/audit/{SLUG}_checklist.json")
    result = load_json(root / f"docs/audit/{SLUG}_result.json")
    manifest = load_json(root / f"docs/audit_packages/{SLUG}_manifest.json")
    decision = load_json(root / "docs/audit/xiaojiao_work_state_manager_and_composer_rule_fixture_1001B_review_decision.json")
    contract_text = (root / f"docs/foundation/{SLUG}.md").read_text(encoding="utf-8")
    report_text = (root / f"docs/audit/{SLUG}_report.md").read_text(encoding="utf-8")

    if decision.get("review_decision") != "ACCEPT":
        fail("1001B review decision not accepted")
    if decision.get("caveat", {}).get("code") != "FIXTURE_ONLY_NOT_REAL_ENGINE_IMPLEMENTATION":
        fail("1001B fixture-only caveat missing")
    if decision.get("next_stage") != "1001C_LOW_COST_SUGGESTION_ENGINE_RULE_FIXTURE_PENDING_REVIEW":
        fail("1001B next stage does not authorize 1001C")

    if contract.get("stage_code") != STAGE_CODE or contract.get("stage_type") != "suggestion_rule_fixture_only":
        fail("contract identity mismatch")
    if contract.get("final_status_target") != FINAL_STATUS:
        fail("contract final_status_target mismatch")
    if result.get("stage_code") != STAGE_CODE or result.get("final_status") != FINAL_STATUS:
        fail("result identity mismatch")
    if result.get("pass") is not True or result.get("marker") != MARKER:
        fail("result pass/marker mismatch")
    if checklist.get("stage_code") != STAGE_CODE:
        fail("checklist stage_code mismatch")
    if manifest.get("stage_code") != STAGE_CODE:
        fail("manifest stage_code mismatch")
    if contract.get("next_stage") != NEXT_STAGE or result.get("next_stage") != NEXT_STAGE:
        fail("next_stage mismatch")
    if contract.get("deferred_stage") != DEFERRED_STAGE or result.get("deferred_stage") != DEFERRED_STAGE:
        fail("deferred_stage mismatch")

    for key in HARD_FALSE_KEYS:
        assert_false(contract.get("hard_boundaries", {}), key)
    for key in BOUNDARY_FALSE_KEYS:
        assert_false(result.get("boundary_flags", {}), key)
        assert_false(fixture.get("boundary_flags", {}), key)

    if fixture.get("stage_code") != STAGE_CODE or fixture.get("fixture_type") != "static_suggestion_rule_fixture_only":
        fail("fixture identity mismatch")

    templates = {template.get("template_id"): template for template in fixture.get("suggestion_templates", [])}
    cases = fixture.get("suggestion_cases", [])
    outputs = [case.get("expected_output", {}) for case in cases]
    families = {output.get("family") for output in outputs}
    for family in REQUIRED_FAMILIES:
        if family not in families:
            fail(f"missing suggestion family: {family}")

    forbidden_terms = contract.get("teacher_facing_forbidden_terms", [])
    for output in outputs:
        label = output.get("suggestion_id", "suggestion")
        for field in REQUIRED_OUTPUT_FIELDS:
            if field not in output:
                fail(f"{label} missing field: {field}")
        if output.get("source") != "structured_template":
            fail(f"{label} source must be structured_template")
        if not output.get("attach_to"):
            fail(f"{label} attach_to missing")
        if not output.get("teacher_text"):
            fail(f"{label} teacher_text missing")
        if not output.get("actions") or len(output.get("actions", [])) < 2:
            fail(f"{label} actions too thin")
        if output.get("template_id") not in templates:
            fail(f"{label} template not found")
        validate_zero_cost(output, label)
        teacher_text = output.get("teacher_text", "")
        for term in forbidden_terms:
            if term in teacher_text:
                fail(f"forbidden teacher-facing term appears in {label}: {term}")

    for template in templates.values():
        if template.get("source") != "structured_template":
            fail(f"template source mismatch: {template.get('template_id')}")
        if not template.get("template_text"):
            fail(f"template text missing: {template.get('template_id')}")

    combined = contract_text + "\n" + report_text + "\n" + json.dumps(contract, ensure_ascii=False)
    required_terms = [
        "suggestion template + Work State data + attach_to object",
        "without LLM text generation",
        "not a real Suggestion Engine implementation",
        "status notice",
        "reminder",
        "gap notice",
        "onboarding guide",
        "confirmation",
    ]
    for term in required_terms:
        if term not in combined:
            fail(f"missing required term: {term}")

    zip_path = root / f"docs/audit_packages/{SLUG}.zip"
    if not zip_path.exists():
        fail(f"missing ZIP: {zip_path}")
    with zipfile.ZipFile(zip_path, "r") as zf:
        zip_entries = zf.namelist()

    for entry in zip_entries:
        normalized = entry.replace("\\", "/")
        if normalized.startswith("/") or ":" in normalized:
            fail(f"absolute or unsafe ZIP path: {entry}")
        lowered = normalized.lower()
        if any(part in lowered for part in FORBIDDEN_ZIP_PARTS):
            fail(f"forbidden ZIP entry: {entry}")

    manifest_entries = manifest.get("zip_entries", [])
    if manifest.get("manifest_minus_zip") != [] or manifest.get("zip_minus_manifest") != []:
        fail("manifest alignment fields are not empty")
    if sorted(manifest_entries) != sorted(zip_entries):
        fail("manifest entries do not match ZIP")
    if manifest.get("zip_entry_count") != len(zip_entries):
        fail("zip_entry_count mismatch")

    print(MARKER)
    return 0


if __name__ == "__main__":
    sys.exit(main())

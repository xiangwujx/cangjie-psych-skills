import unittest

import validate


class ValidatorHelperTests(unittest.TestCase):
    def test_description_block_stops_at_next_frontmatter_key(self):
        fm = """name: sample
description: |
  When a user asks 「why」.
  语言信号：示例。英文触发：sample.
source_book: 《测试》 作者
source_chapter: Chapter One
"""
        block = validate.description_block(fm)
        self.assertIn("语言信号", block)
        self.assertNotIn("source_book", block)

    def test_a2_section_is_extracted_without_next_section(self):
        text = """## A2 — 触发场景 (Future Trigger) ★

具体触发条件。

## E — 可执行步骤 (Execution)

执行步骤。
"""
        body = validate.section_body(
            text,
            "## A2 — 触发场景 (Future Trigger) ★",
            "## E — 可执行步骤 (Execution)",
        )
        self.assertEqual(body, "具体触发条件。")

    def test_relation_line_parses_label_and_target(self):
        line = "- audits: `cangjie-m200-example`（检查某一具体推理跳跃）"
        parsed = validate.relation_lines(line)
        self.assertEqual(parsed[0][0], "audits")
        self.assertEqual(parsed[0][1], "cangjie-m200-example")
        self.assertTrue(validate.relation_has_reason(line))

    def test_standard_relation_does_not_need_custom_reason(self):
        line = "- contrasts-with: `cangjie-m200-example`"
        label, target, _ = validate.relation_lines(line)[0]
        self.assertIn(label, validate.STANDARD_RELATIONS)
        self.assertFalse(validate.relation_has_reason(line))

    def test_combined_distillation_audit_date_is_recognized(self):
        self.assertTrue(validate.has_distillation_date("- **蒸馏/审计时间**：2026-12-28"))

    def test_revision_date_is_not_misreported_as_distillation_date(self):
        self.assertFalse(validate.has_distillation_date("- **修订时间**：2026-12-29"))
        self.assertTrue(validate.has_revision_date("- **修订时间**：2026-12-29"))

    def test_dependency_cycles_are_detected(self):
        nodes = {"a", "b", "c"}
        graph = {"a": {"b"}, "b": {"a"}, "c": set()}
        cycles = validate.cyclic_components(nodes, graph)
        self.assertEqual(len(cycles), 1)
        self.assertEqual(set(cycles[0]), {"a", "b"})


if __name__ == "__main__":
    unittest.main()

"""Gate 3 integration tests for IMRS repository, Lab 7, and Lab 3-6 fixes."""

from pathlib import Path
import re
import unittest
import urllib.parse
import xml.etree.ElementTree as ET


REPO_ROOT = Path(__file__).resolve().parent.parent

EXCLUDED_MD_DIRS = {
    ".agents",
    ".worktrees",
    "_archive",
    "ArchitectureStudio1",
    "SUBMISSION",
    "tests",
    ".git",
    "node_modules",
}


def _strip_fenced_code_blocks(text: str) -> str:
    """Remove fenced code blocks (```...```) to avoid matching syntax examples."""
    return re.sub(r"```[\s\S]*?```", "", text)


def _extract_markdown_section(text: str, heading_pattern: str) -> str | None:
    """Extract body of the first markdown heading matching heading_pattern."""
    lines = text.splitlines()
    start_idx = None
    start_level = None
    heading_re = re.compile(r"^(#{1,6})\s+(.*)$")
    target_re = re.compile(heading_pattern, re.IGNORECASE)

    for idx, line in enumerate(lines):
        m = heading_re.match(line)
        if not m:
            continue
        level = len(m.group(1))
        title = m.group(2).strip()
        if start_idx is None:
            if target_re.search(title):
                start_idx = idx + 1
                start_level = level
        elif level <= start_level:
            return "\n".join(lines[start_idx:idx])

    if start_idx is not None:
        return "\n".join(lines[start_idx:])
    return None


def _count_prose_words(markdown_text: str) -> int:
    """Count words in markdown prose, excluding fenced code blocks and URLs."""
    cleaned = _strip_fenced_code_blocks(markdown_text)
    cleaned = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", cleaned)
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", cleaned)
    cleaned = re.sub(r"<!--[\s\S]*?-->", " ", cleaned)
    words = re.findall(r"[^\W_]+(?:[-'’][^\W_]+)*", cleaned, flags=re.UNICODE)
    return len(words)


class TestDocsSad(unittest.TestCase):
    """(1) docs/SAD.md completeness and structure."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.sad_path = REPO_ROOT / "docs" / "SAD.md"
        cls.sad_text = (
            cls.sad_path.read_text(encoding="utf-8") if cls.sad_path.exists() else ""
        )

    def test_sad_exists(self) -> None:
        self.assertTrue(self.sad_path.is_file(), "docs/SAD.md must exist")

    def test_executive_summary_word_limit_and_style_comparison(self) -> None:
        self.assertTrue(self.sad_path.is_file(), "docs/SAD.md must exist")
        exec_section = _extract_markdown_section(self.sad_text, r"executive\s+summary")
        self.assertIsNotNone(
            exec_section, "docs/SAD.md must have an Executive Summary section"
        )
        word_count = _count_prose_words(exec_section or "")
        self.assertGreater(word_count, 0, "Executive Summary must not be empty")
        self.assertLessEqual(
            word_count,
            650,
            f"Executive Summary prose must be <= 650 words, got {word_count}",
        )
        self.assertRegex(
            self.sad_text,
            re.compile(
                r"(style\s+comparison|dual[- ]audience|so\s+sánh\s+phong\s+cách)",
                re.IGNORECASE,
            ),
            "docs/SAD.md must include a dual-audience style comparison section",
        )

    def test_all_12_arc42_sections_present(self) -> None:
        self.assertTrue(self.sad_path.is_file(), "docs/SAD.md must exist")
        for num in range(1, 13):
            pattern = re.compile(rf"^#{{1,3}}\s+{num}\.\s+", re.MULTILINE)
            self.assertRegex(
                self.sad_text,
                pattern,
                f"docs/SAD.md missing arc42 section '{num}.'",
            )

    def test_llmops_section_and_required_elements(self) -> None:
        self.assertTrue(self.sad_path.is_file(), "docs/SAD.md must exist")
        llmops_section = _extract_markdown_section(self.sad_text, r"llmops")
        self.assertIsNotNone(llmops_section, "docs/SAD.md must have an LLMOps section")
        body = llmops_section or ""

        mermaid_blocks = re.findall(
            r"```mermaid\s*([\s\S]*?)```", body, flags=re.IGNORECASE
        )
        flowcharts = [
            b for b in mermaid_blocks if re.search(r"\b(flowchart|graph)\b", b)
        ]
        self.assertTrue(
            flowcharts,
            "LLMOps section must contain a Mermaid flowchart",
        )
        fc = flowcharts[0]
        self.assertRegex(fc, re.compile(r"(audit|ailog)", re.IGNORECASE))
        self.assertRegex(fc, re.compile(r"rollback", re.IGNORECASE))
        self.assertRegex(fc, re.compile(r"human.*approv", re.IGNORECASE))

        self.assertRegex(
            body,
            re.compile(r"model\s*(&|and|và)\s*prompt\s+registry", re.IGNORECASE),
            "LLMOps section must describe Model & Prompt Registry",
        )
        self.assertRegex(
            body,
            re.compile(r"golden\s+set", re.IGNORECASE),
            "LLMOps section must include Golden Set thresholds",
        )
        self.assertRegex(
            body,
            re.compile(r"telemetry", re.IGNORECASE),
            "LLMOps section must include Telemetry alert thresholds",
        )
        self.assertRegex(
            body,
            re.compile(r"(data\s+drift|k-s|kolmogorov[- ]smirnov)", re.IGNORECASE),
            "LLMOps section must include Data Drift K-S test",
        )
        self.assertRegex(
            self.sad_text,
            re.compile(r"(d_stat|p_value|appendix)", re.IGNORECASE),
            "docs/SAD.md must include Data Drift K-S output / appendix",
        )

    def test_traceability_table_sv_markers_and_no_placeholders(self) -> None:
        self.assertTrue(self.sad_path.is_file(), "docs/SAD.md must exist")
        self.assertRegex(
            self.sad_text,
            re.compile(r"\|\s*ASR\b.*\|\s*ADR\b.*\|\s*Component\b.*\|\s*Diagram\b"),
            "docs/SAD.md must contain a Traceability table (ASR | ADR | Component | Diagram)",
        )
        self.assertIn(
            "<!-- SV",
            self.sad_text,
            "docs/SAD.md must contain <!-- SV edit markers",
        )
        self.assertNotIn(
            "[CẦN BỔ SUNG",
            self.sad_text,
            "docs/SAD.md must have 0 [CẦN BỔ SUNG placeholders",
        )

    def test_sad_and_adr0004_sandbox_and_ks_drift_synchronized(self) -> None:
        self.assertTrue(self.sad_path.is_file(), "docs/SAD.md must exist")
        adr4_path = REPO_ROOT / "adr" / "0004-guardrails-cho-he-da-tac-nhan.md"
        self.assertTrue(adr4_path.is_file(), "adr/0004 must exist")
        adr4_text = adr4_path.read_text(encoding="utf-8")

        for doc_name, content in (("docs/SAD.md", self.sad_text), ("adr/0004", adr4_text)):
            self.assertRegex(
                content,
                re.compile(r"(USER\s+sandbox|--user\s+sandbox)", re.IGNORECASE),
                f"{doc_name} must reference non-root sandbox user",
            )
            self.assertIn("--cpus=0.5", content, f"{doc_name} must specify --cpus=0.5")
            self.assertIn("--memory=256m", content, f"{doc_name} must specify --memory=256m")
            self.assertNotIn("--user nobody", content, f"{doc_name} must not contain stale --user nobody")
            self.assertNotIn("USER nobody", content, f"{doc_name} must not contain stale USER nobody")
            self.assertNotIn("--cpus=1.0", content, f"{doc_name} must not contain stale --cpus=1.0")
            self.assertNotIn("--memory=512m", content, f"{doc_name} must not contain stale --memory=512m")

        self.assertIn("0.0833", self.sad_text, "docs/SAD.md Appendix A must match simulate_ks_drift.py d_stat=0.0833")
        self.assertIn("1.0000", self.sad_text, "docs/SAD.md Appendix A must match simulate_ks_drift.py d_stat=1.0000")
        self.assertNotIn("0.0520", self.sad_text, "docs/SAD.md must not retain fabricated d_stat 0.0520")
        self.assertNotIn("0.3480", self.sad_text, "docs/SAD.md must not retain fabricated d_stat 0.3480")


class TestLab7AndAiLog(unittest.TestCase):
    """(2) LAB7 deliverables and AI_LOG.md reflection."""

    def test_lab7_required_files_exist(self) -> None:
        required = [
            REPO_ROOT / "LAB7" / "REQUIREMENTS.md",
            REPO_ROOT / "LAB7" / "LAB7_REPORT.md",
            REPO_ROOT / "LAB7" / "REVIEW.md",
            REPO_ROOT / "LAB7" / "diagrams" / "puml" / "llmops_lifecycle.puml",
            REPO_ROOT / "LAB7" / "diagrams" / "png" / "llmops_lifecycle.png",
            REPO_ROOT / "LAB7" / "diagrams" / "svg" / "llmops_lifecycle.svg",
            REPO_ROOT / "LAB7" / "diagrams" / "figma_c4_llmops.png",
            REPO_ROOT / "LAB7" / "diagrams" / "figma_c4_llmops.svg",
            REPO_ROOT / "LAB7" / "scripts" / "simulate_ks_drift.py",
        ]
        for path in required:
            self.assertTrue(
                path.is_file() and path.stat().st_size > 0,
                f"Missing or empty LAB7 deliverable: {path.relative_to(REPO_ROOT)}",
            )
        ET.parse(REPO_ROOT / "LAB7" / "diagrams" / "figma_c4_llmops.svg")

    def test_ai_log_has_l7_entries_and_reflection(self) -> None:
        ai_log = REPO_ROOT / "AI_LOG.md"
        self.assertTrue(ai_log.is_file(), "AI_LOG.md must exist")
        text = ai_log.read_text(encoding="utf-8")
        self.assertRegex(
            text,
            re.compile(r"\bL7-\d+"),
            "AI_LOG.md must contain L7- entries",
        )
        reflection = _extract_markdown_section(
            text, r"(reflection|phản\s*tư).*lab\s*4[-–]7|lab\s*4[-–]7.*(reflection|phản\s*tư)"
        )
        self.assertIsNotNone(
            reflection,
            "AI_LOG.md must have a Lab 4-7 reflection section",
        )
        words = _count_prose_words(reflection or "")
        self.assertGreaterEqual(
            words,
            300,
            f"AI_LOG.md Lab 4-7 reflection must be >= 300 words, got {words}",
        )


class TestDocsAsCode(unittest.TestCase):
    """(3) Docs-as-code configuration and CI workflow."""

    def test_markdownlint_config(self) -> None:
        cfg_path = REPO_ROOT / ".markdownlint.jsonc"
        self.assertTrue(cfg_path.is_file(), ".markdownlint.jsonc must exist")
        text = cfg_path.read_text(encoding="utf-8")
        self.assertRegex(
            text,
            re.compile(r'"MD013"\s*:\s*false'),
            '.markdownlint.jsonc must contain "MD013": false',
        )

    def test_docs_check_workflow(self) -> None:
        wf_path = REPO_ROOT / ".github" / "workflows" / "docs-check.yml"
        self.assertTrue(
            wf_path.is_file(), ".github/workflows/docs-check.yml must exist"
        )
        text = wf_path.read_text(encoding="utf-8")
        self.assertIn("markdownlint-cli2", text)
        self.assertRegex(
            text,
            re.compile(r"(adr|Context.*Decision.*Alternatives.*Consequences)", re.IGNORECASE | re.DOTALL),
            "docs-check.yml must include ADR 4-section check",
        )
        self.assertRegex(
            text,
            re.compile(r"secret", re.IGNORECASE),
            "docs-check.yml must include a secret scan step",
        )


class TestPortabilityAndSvgs(unittest.TestCase):
    """(4) Portable markdown links and valid SVG files."""

    def _iter_repo_markdown_files(self) -> list[Path]:
        md_files = []
        for path in REPO_ROOT.rglob("*.md"):
            rel_parts = path.relative_to(REPO_ROOT).parts
            if any(part in EXCLUDED_MD_DIRS for part in rel_parts):
                continue
            md_files.append(path)
        return sorted(md_files)

    def test_no_non_portable_links_and_relative_links_resolve(self) -> None:
        md_files = self._iter_repo_markdown_files()
        self.assertGreater(len(md_files), 0)
        link_re = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
        forbidden_re = re.compile(r"^(file:///|[A-Za-z]:[/\\])")

        bad_absolute = []
        broken_relative = []

        for md_path in md_files:
            text = _strip_fenced_code_blocks(md_path.read_text(encoding="utf-8"))
            for match in link_re.finditer(text):
                target = match.group(1).strip()
                if forbidden_re.match(target):
                    bad_absolute.append(
                        f"{md_path.relative_to(REPO_ROOT)}: {target}"
                    )
                    continue
                if target.startswith(("http://", "https://", "mailto:", "tel:", "data:", "#")):
                    continue
                file_part = urllib.parse.unquote(target.split("#", 1)[0])
                if not file_part:
                    continue
                resolved = (md_path.parent / file_part).resolve()
                if not resolved.exists():
                    broken_relative.append(
                        f"{md_path.relative_to(REPO_ROOT)} -> {target}"
                    )

        self.assertEqual(
            bad_absolute,
            [],
            f"Found non-portable absolute links: {bad_absolute[:10]}",
        )
        self.assertEqual(
            broken_relative,
            [],
            f"Found broken relative links: {broken_relative[:10]}",
        )

    def test_all_lab_svgs_are_valid_xml_or_svg(self) -> None:
        svg_files = []
        for idx in range(1, 8):
            lab_dir = REPO_ROOT / f"LAB{idx}"
            if lab_dir.is_dir():
                svg_files.extend(sorted(lab_dir.rglob("*.svg")))

        self.assertGreater(len(svg_files), 0, "Expected SVG files in LAB1..LAB7")
        invalid_svgs = []
        for svg in svg_files:
            raw = svg.read_bytes()
            if raw.startswith(b"\x89PNG"):
                invalid_svgs.append(f"{svg.relative_to(REPO_ROOT)} (PNG bytes)")
                continue
            head = raw.decode("utf-8", errors="replace").lstrip()
            if not (head.startswith("<?xml") or head.startswith("<svg")):
                invalid_svgs.append(f"{svg.relative_to(REPO_ROOT)} (not XML/SVG)")

        self.assertEqual(invalid_svgs, [], f"Invalid SVG files: {invalid_svgs}")


class TestUnifiedAsproj(unittest.TestCase):
    """(5) Unified LAB.asproj / LAB.asproject and views/ validation."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.asproj_path = REPO_ROOT / "LAB.asproj"
        cls.asproject_path = REPO_ROOT / "LAB.asproject"
        cls.views_dir = REPO_ROOT / "views"

    def test_asproj_and_asproject_identical_and_valid_xml(self) -> None:
        self.assertTrue(self.asproj_path.is_file(), "LAB.asproj must exist")
        self.assertTrue(self.asproject_path.is_file(), "LAB.asproject must exist")
        self.assertEqual(
            self.asproj_path.read_bytes(),
            self.asproject_path.read_bytes(),
            "LAB.asproj and LAB.asproject must have identical content",
        )
        tree = ET.parse(self.asproj_path)
        self.assertIsNotNone(tree.getroot())

    def test_drivers_and_views_complete(self) -> None:
        tree = ET.parse(self.asproj_path)
        root = tree.getroot()
        proj = root[0]
        spec = proj.find("architecturalDriversSpec")
        self.assertIsNotNone(spec)

        ucs = spec.find("useCaseContainer").findall("useCases")
        uces = spec.find("useCaseEntityContainer").findall("useCaseEntities")
        qas = spec.find("qualityAttributeContainer").findall("qualityAttributes")

        uc_ids = {el.attrib.get("id", "") for el in ucs}
        for i in range(1, 11):
            self.assertIn(f"UC{i:02d}", uc_ids, f"Missing UC{i:02d} in LAB.asproj")

        uce_ids = {el.attrib.get("id", "") for el in uces}
        for i in range(1, 17):
            self.assertIn(f"UCE{i:02d}", uce_ids, f"Missing UCE{i:02d} in LAB.asproj")

        self.assertGreaterEqual(
            len(qas), 7, f"Expected Lab 1-7 QAs (>= 7), got {len(qas)}"
        )

        asviews = sorted(self.views_dir.glob("*.asview"))
        self.assertEqual(
            len(asviews),
            11,
            f"Expected 11 .asview files in views/, found {len(asviews)}",
        )
        for view in asviews:
            ET.parse(view)

    def test_no_broken_xpath_fragments_unassigned_drivers_or_raw_attrs(self) -> None:
        tree = ET.parse(self.asproj_path)
        root = tree.getroot()
        proj = root[0]
        spec = proj.find("architecturalDriversSpec")

        # Count viewItems in each .asview
        view_items_count: dict[str, int] = {}
        for view_path in self.views_dir.glob("*.asview"):
            v_root = ET.parse(view_path).getroot()
            items = [el for el in v_root[0] if el.tag.endswith("viewItems")]
            view_items_count[view_path.name] = len(items)

        # Verify all href references
        broken_refs = []
        for elem in root.iter():
            href = elem.attrib.get("href")
            if not href:
                continue
            if "views/" in href:
                parts = href.split("#", 1)
                fpath = REPO_ROOT / urllib.parse.unquote(parts[0])
                if not fpath.is_file():
                    broken_refs.append(href)
                elif len(parts) > 1:
                    m = re.search(r"@viewItems\.(\d+)", parts[1])
                    if m:
                        idx = int(m.group(1))
                        if idx >= view_items_count.get(fpath.name, 0):
                            broken_refs.append(href)

        self.assertEqual(broken_refs, [], f"Broken XPath fragments: {broken_refs}")

        # Verify raw attributes are not used on mappings / assignments
        mappings = proj.find("mappingContainer").findall("mappings")
        for m in mappings:
            self.assertNotIn("source", m.attrib, "<mappings> must not use raw source=")
            self.assertNotIn("target", m.attrib, "<mappings> must not use raw target=")

        assignments = proj.find("assignmentContainer").findall("assignments")
        assigned_driver_refs = set()
        for a in assignments:
            self.assertNotIn(
                "assignTo", a.attrib, "<assignments> must not use raw assignTo="
            )
            self.assertNotIn(
                "architecturalDriver",
                a.attrib,
                "<assignments> must not use raw architecturalDriver=",
            )
            drv = a.find("architecturalDriver")
            if drv is not None and "href" in drv.attrib:
                assigned_driver_refs.add(drv.attrib["href"])

        # Verify 0 unassigned drivers across UC, QA, BC, TC
        driver_containers = [
            ("useCaseContainer", "useCases"),
            ("qualityAttributeContainer", "qualityAttributes"),
            ("businessConstraintContainer", "businessConstraints"),
            ("technicalConstraintContainer", "technicalConstraints"),
        ]
        unassigned = []
        for container_tag, item_tag in driver_containers:
            container = spec.find(container_tag)
            if container is None:
                continue
            for idx, item in enumerate(container.findall(item_tag)):
                expected_ref = f"#/0/@architecturalDriversSpec/@{container_tag}/@{item_tag}.{idx}"
                if expected_ref not in assigned_driver_refs:
                    unassigned.append(f"{item.attrib.get('id', item_tag)} ({expected_ref})")

        self.assertEqual(unassigned, [], f"Unassigned drivers: {unassigned}")


class TestLab3To6Fixes(unittest.TestCase):
    """(6) Lab 3-6 synchronization and rubric fixes."""

    def test_lab3_puml_duplicates_synchronized(self) -> None:
        pairs = [
            (
                REPO_ROOT / "LAB3" / "cc_view.puml",
                REPO_ROOT / "LAB3" / "diagrams" / "puml" / "cc_view.puml",
            ),
            (
                REPO_ROOT / "LAB3" / "sequence_async.puml",
                REPO_ROOT / "LAB3" / "diagrams" / "puml" / "sequence_async.puml",
            ),
        ]
        for a, b in pairs:
            self.assertTrue(a.is_file(), f"Missing {a.relative_to(REPO_ROOT)}")
            self.assertTrue(b.is_file(), f"Missing {b.relative_to(REPO_ROOT)}")
            self.assertEqual(
                a.read_bytes(),
                b.read_bytes(),
                f"{a.relative_to(REPO_ROOT)} != {b.relative_to(REPO_ROOT)}",
            )

    def test_lab4_rag_design_has_mermaid_sequence_diagram(self) -> None:
        rag_doc = REPO_ROOT / "LAB4" / "LAB4_RAG_DESIGN.md"
        self.assertTrue(rag_doc.is_file())
        text = rag_doc.read_text(encoding="utf-8")
        self.assertRegex(
            text,
            re.compile(r"```mermaid[\s\S]*?\bsequenceDiagram\b", re.IGNORECASE),
            "LAB4/LAB4_RAG_DESIGN.md must contain a Mermaid sequenceDiagram",
        )

    def test_lab5_c4_context_contains_benh_nhan(self) -> None:
        puml = REPO_ROOT / "LAB5" / "diagrams" / "puml" / "c4_level1_context.puml"
        self.assertTrue(puml.is_file())
        self.assertIn("Bệnh nhân", puml.read_text(encoding="utf-8"))

    def test_lab6_evaluation_report_and_sandbox(self) -> None:
        report = REPO_ROOT / "LAB6" / "LAB6_EVALUATION_REPORT.md"
        self.assertTrue(report.is_file())
        rtext = report.read_text(encoding="utf-8")
        self.assertIn("Approaches liên quan", rtext)
        self.assertIn("Nguồn phát hiện", rtext)
        self.assertIn("3 câu hỏi", rtext)
        self.assertRegex(
            rtext,
            re.compile(r"Risk\s+Theme.*Driver", re.IGNORECASE),
            "LAB6/LAB6_EVALUATION_REPORT.md must include Risk Theme -> Driver mapping",
        )

        run_sh = REPO_ROOT / "LAB6" / "sandbox" / "run_sandbox.sh"
        self.assertTrue(run_sh.is_file())
        sh_text = run_sh.read_text(encoding="utf-8")
        self.assertIn("--memory=256m", sh_text)
        self.assertIn("--cpus=0.5", sh_text)
        self.assertRegex(sh_text, re.compile(r"timeout", re.IGNORECASE))

        dockerfile = REPO_ROOT / "LAB6" / "sandbox" / "Dockerfile"
        self.assertTrue(dockerfile.is_file())
        self.assertIn("USER sandbox", dockerfile.read_text(encoding="utf-8"))


class TestMasterReportAndSubmissions(unittest.TestCase):
    """(7) MASTER_REPORT_LAB1_TO_LAB7.md and SUBMISSION/ exports."""

    def test_master_report_exists(self) -> None:
        master = REPO_ROOT / "MASTER_REPORT_LAB1_TO_LAB7.md"
        self.assertTrue(
            master.is_file() and master.stat().st_size > 0,
            "MASTER_REPORT_LAB1_TO_LAB7.md must exist and be non-empty",
        )

    def test_submission_pdf_and_docx_files_valid(self) -> None:
        sub_dir = REPO_ROOT / "SUBMISSION"
        self.assertTrue(sub_dir.is_dir(), "SUBMISSION/ directory must exist")

        all_files = [p for p in sub_dir.iterdir() if p.is_file()]
        required_patterns = [
            *(rf"(?:^|[^a-z0-9])(lab{i}|l{i})(?:[^a-z0-9]|$)" for i in range(2, 8)),
            r"docs_sad",
            r"imrs_master_report_lab1_to_lab7",
        ]

        for pat in required_patterns:
            regex = re.compile(pat, re.IGNORECASE)
            pdfs = [
                p for p in all_files if p.suffix.lower() == ".pdf" and regex.search(p.stem)
            ]
            docxs = [
                p for p in all_files if p.suffix.lower() == ".docx" and regex.search(p.stem)
            ]
            self.assertTrue(
                pdfs, f"Missing .pdf in SUBMISSION/ matching '{pat}'"
            )
            self.assertTrue(
                docxs, f"Missing .docx in SUBMISSION/ matching '{pat}'"
            )
            for pdf in pdfs:
                data = pdf.read_bytes()
                self.assertGreater(len(data), 0, f"Empty PDF: {pdf.name}")
                self.assertTrue(
                    data.startswith(b"%PDF"), f"Invalid PDF header in {pdf.name}"
                )
            for docx in docxs:
                data = docx.read_bytes()
                self.assertGreater(len(data), 0, f"Empty DOCX: {docx.name}")
                self.assertTrue(
                    data.startswith(b"PK"), f"Invalid DOCX header in {docx.name}"
                )


if __name__ == "__main__":
    unittest.main()

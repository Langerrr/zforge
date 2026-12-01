import json
import re
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SHARED_SKILLS = {
    "feature-execution",
    "retro",
    "template-conventions",
}
CODEX_ONLY_SKILLS = {
    "debug",
    "feature-orchestrate",
    "feature-resume",
    "phase-agent",
    "plan",
    "plan-status",
    "review",
    "track",
}
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def skill_names(root: Path) -> set[str]:
    if not root.is_dir():
        return set()
    return {
        path.parent.name
        for path in root.glob("*/SKILL.md")
        if path.is_file()
    }


def frontmatter(path: Path) -> str:
    match = FRONTMATTER.match(path.read_text())
    return match.group(1) if match else ""


class PluginSurfaceTests(unittest.TestCase):
    def test_runtime_skill_roots_match_host_contract(self) -> None:
        manifest = json.loads(
            (REPO_ROOT / ".codex-plugin" / "plugin.json").read_text()
        )

        self.assertEqual(skill_names(REPO_ROOT / "skills"), SHARED_SKILLS)
        self.assertEqual(
            skill_names(REPO_ROOT / "codex" / "skills"), CODEX_ONLY_SKILLS
        )
        self.assertEqual(
            manifest["skills"], ["./skills/", "./codex/skills/"]
        )

    def test_both_manifests_carry_the_same_release(self) -> None:
        claude = json.loads(
            (REPO_ROOT / ".claude-plugin" / "plugin.json").read_text()
        )
        codex = json.loads(
            (REPO_ROOT / ".codex-plugin" / "plugin.json").read_text()
        )
        self.assertEqual(codex["version"].split("+")[0], claude["version"])

    def test_every_command_and_agent_has_a_codex_surface(self) -> None:
        """Codex reaches a workflow through a skill of the same name."""
        codex = skill_names(REPO_ROOT / "codex" / "skills") | SHARED_SKILLS
        claude = {p.stem for p in (REPO_ROOT / "commands").glob("*.md")}
        claude |= {p.stem for p in (REPO_ROOT / "agents").glob("*.md")}
        self.assertEqual(claude - codex, set())

    def test_every_surface_has_a_description(self) -> None:
        surfaces = list((REPO_ROOT / "skills").glob("*/SKILL.md"))
        surfaces.extend((REPO_ROOT / "codex" / "skills").glob("*/SKILL.md"))
        surfaces.extend((REPO_ROOT / "commands").glob("*.md"))
        surfaces.extend((REPO_ROOT / "agents").glob("*.md"))
        missing = [
            str(path.relative_to(REPO_ROOT))
            for path in surfaces
            if "description:" not in frontmatter(path)
        ]
        self.assertEqual(missing, [])

    def test_relative_skill_references_resolve(self) -> None:
        skill_files = list((REPO_ROOT / "skills").glob("*/SKILL.md"))
        skill_files.extend((REPO_ROOT / "codex" / "skills").glob("*/SKILL.md"))

        unresolved: list[str] = []
        for skill_file in skill_files:
            for relative_path in re.findall(
                r"`((?:\.\./)+[^`]+)`", skill_file.read_text()
            ):
                target = skill_file.parent / relative_path
                if not target.exists():
                    unresolved.append(
                        f"{skill_file.relative_to(REPO_ROOT)} -> {relative_path}"
                    )

        self.assertEqual(unresolved, [])

    def test_template_paths_named_by_workflows_resolve(self) -> None:
        """A workflow loading a template by path fails at run time if it is absent.

        Scoped to explicit ``templates/`` paths. Bare ``NN_name.md`` mentions are
        not checked: documents outside the fixed set are named for what they are
        and have no template.
        """
        pattern = re.compile(r"(?:\$\{CLAUDE_PLUGIN_ROOT\}/)?(templates/[\w/.-]+\.md)")
        missing: list[str] = []
        for directory in ("agents", "commands", "skills", "codex"):
            for doc in sorted((REPO_ROOT / directory).rglob("*.md")):
                for relative in pattern.findall(doc.read_text()):
                    if not (REPO_ROOT / relative).exists():
                        missing.append(f"{doc.relative_to(REPO_ROOT)} -> {relative}")
        self.assertEqual(missing, [])

    def test_plugin_root_paths_named_by_claude_surfaces_exist(self) -> None:
        """A ``${CLAUDE_PLUGIN_ROOT}/...`` path that is absent fails at run time."""
        pattern = re.compile(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w/.-]+)")
        missing: list[str] = []
        files = sorted((REPO_ROOT / "agents").glob("*.md"))
        files.extend(sorted((REPO_ROOT / "commands").glob("*.md")))
        for doc in files:
            for relative in pattern.findall(doc.read_text()):
                relative = relative.rstrip(".")
                if not (REPO_ROOT / relative).exists():
                    missing.append(f"{doc.relative_to(REPO_ROOT)} -> {relative}")
        self.assertEqual(missing, [])

    def test_templates_use_the_section_names_the_surfaces_name(self) -> None:
        """A surface that names a phase-file section points at one the template has."""
        template = (
            REPO_ROOT / "templates" / "05_progress" / "05_XX_phase_template.md"
        ).read_text()
        sections = set(re.findall(r"^## (.+?)\s*$", template, flags=re.M))
        named = re.compile(
            r"`## (Goal|Scope|Read first|Tasks|Done when|Result|Decisions|"
            r"Open items|Where this stands)`"
        )
        missing: list[str] = []
        for directory in ("agents", "commands", "skills", "codex"):
            for doc in sorted((REPO_ROOT / directory).rglob("*.md")):
                for section in named.findall(doc.read_text()):
                    if section not in sections:
                        missing.append(f"{doc.relative_to(REPO_ROOT)} -> {section}")
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()

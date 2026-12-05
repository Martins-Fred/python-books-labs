"""Build a browsable study project from the attributed curriculum snapshot."""
import collections
import json
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[1]
CACHE = ROOT / "curriculum"
SOURCE = CACHE / "curriculum/challenges/english/blocks"
STRUCTURE = CACHE / "curriculum/structure"


def section(text, name):
    match = re.search(r"^#{1,4} --" + re.escape(name) + r"--\s*\n(.*?)(?=^#{1,4} --|\Z)", text, re.M | re.S)
    return match.group(1).strip() if match else ""


def code_section(text, name):
    # The seed section contains seed-contents subheadings.
    marker = "# --" + name + "--"
    if marker not in text:
        return None
    tail = text.split(marker, 1)[1]
    tail = re.split(r"^# --", tail, maxsplit=1, flags=re.M)[0]
    codes = re.findall(r"^```(?:py|python)\s*\n(.*?)^```", tail, re.M | re.S)
    if not codes:
        return None
    return re.sub(r"^[ \t]*--fcc-editable-region--[ \t]*\n?", "", codes[0], flags=re.M).rstrip() + "\n"


def field(text, name):
    m = re.search(r"^" + name + r": (.+)$", text, re.M)
    return m.group(1).strip().strip('"') if m else ""


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def learning_text(text):
    text = re.split(r"^# --(?:hints|seed|solutions|before-each|after-each)--", text, maxsplit=1, flags=re.M)[0]
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    # Keep the published questions and their answer keys readable in Markdown.
    labels = {"description": "Lesson", "instructions": "Instructions", "questions": "Knowledge checks", "quizzes": "Quiz practice", "quiz": "Question set", "question": "Question", "text": "Prompt", "answers": "Choices", "distractors": "Other choices", "answer": "Answer", "solution": "Correct choice (1-based)", "feedback": "Explanation", "transcript": "Transcript"}
    return re.sub(r"^(#{1,4}) --([\w-]+)--", lambda m: m[1] + " " + labels.get(m[2], m[2].replace('-', ' ').title()), text, flags=re.M).strip()


def main():
    course = json.loads((STRUCTURE / "superblocks/python-v9.json").read_text())
    revision = json.loads((CACHE / "revision.json").read_text())
    sha = revision["commit"]
    records = []
    index = ["# Course index", "", "Every public activity in the pinned Python v9 curriculum, in website order. Coding links open completed references; study links include published knowledge-check answers. Your website progress is separate.", ""]
    counts = collections.Counter()
    for module_num, module in enumerate(course["chapters"][0]["modules"], 1):
        module_slug = f"{module_num:02d}-{module['dashedName']}"
        module_dir = ROOT / "modules" / module_slug
        module_title = module['dashedName'].removeprefix('python-').replace('-', ' ').title()
        index.extend([f"## {module_num}. {module_title}", "", "| Activity | Reference |", "| --- | --- |"])
        for block_num, block in enumerate(module["blocks"], 1):
            block_dir = module_dir / f"{block_num:02d}-{block}"
            meta = json.loads((STRUCTURE / "blocks" / f"{block}.json").read_text())
            ordered = meta["challengeOrder"]
            sources = [(SOURCE / block / f"{ch['id']}.md").read_text(encoding="utf-8") for ch in ordered]
            kind = block.split('-')[0]
            is_coding = kind in ("workshop", "lab")
            title = block.replace('-', ' ').title()
            block_readme = [f"# {title}", "", f"[Course index]({'../' * 3}INDEX.md) · [Website](https://www.freecodecamp.org/learn/python-v9/#{block})", ""]
            if is_coding:
                block_readme += ["Open `solution.py` for the finished project. For workshops, `steps/step-NNN.py` contains the completed code at each individual step; match the step number to the website. Intermediate steps may deliberately demonstrate errors or unfinished behavior.", "", "Reference code is derived from freeCodeCamp's published solutions and following-step seeds, with local corrections recorded in `tools/overrides/`. See the root attribution and validation report.", ""]
                final_code = code_section(sources[-1], "solutions")
                if final_code is None:
                    raise ValueError(f"No final solution: {block}")
                override_final = ROOT / "tools/overrides" / block / "solution.py"
                if override_final.exists():
                    final_code = override_final.read_text(encoding="utf-8")
                write(block_dir / "solution.py", final_code)
                block_readme += ["| Step | Completed code | Instructions |", "| --- | --- | --- |"]
            for step, (ch, source) in enumerate(zip(ordered, sources), 1):
                counts[kind] += 1
                slug = field(source, 'dashedName')
                url = f"https://www.freecodecamp.org/learn/python-v9/{block}/{slug}"
                source_rel = f"curriculum/challenges/english/blocks/{block}/{ch['id']}.md"
                provenance = ""
                code_path = None
                if is_coding:
                    code = code_section(source, "solutions")
                    provenance = "published solution"
                    if code is None:
                        code = code_section(sources[step], "seed")
                        provenance = "following step's published seed"
                    override = ROOT / "tools/overrides" / block / f"step-{step:03d}.py"
                    if override.exists():
                        code = override.read_text(encoding="utf-8")
                        provenance += "; locally corrected"
                    if code is None:
                        raise ValueError(f"No completed code: {block}/{step}")
                    code_path = block_dir / "steps" / f"step-{step:03d}.py" if kind == "workshop" else block_dir / "solution.py"
                    if kind == 'workshop':
                        write(code_path, code)
                    instruction_path = block_dir / "instructions" / f"step-{step:03d}.md"
                    write(instruction_path, f"# {ch['title']}\n\n[Website]({url}) · [Completed code](../{code_path.relative_to(block_dir).as_posix()})\n\n" + learning_text(source) + f"\n\n## Code source\n\n{provenance.capitalize()}. [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/{sha}/{source_rel}).\n")
                    block_readme.append(f"| {step}: {ch['title']} | [{code_path.name}]({code_path.relative_to(block_dir).as_posix()}) | [Read](instructions/step-{step:03d}.md) |")
                    reference = code_path
                else:
                    reference = block_dir / f"{step:02d}-{slug}.md"
                    write(reference, f"# {ch['title']}\n\n[Website]({url}) · [Original curriculum](https://github.com/freeCodeCamp/freeCodeCamp/blob/{sha}/{source_rel})\n\n" + learning_text(source) + "\n")
                    block_readme.append(f"- [{ch['title']}]({reference.name})")
                records.append({"id": ch['id'], "title": ch['title'], "kind": kind, "block": block, "step": step, "module": module_slug, "source": (CACHE / source_rel).relative_to(ROOT).as_posix(), "reference": reference.relative_to(ROOT).as_posix(), "url": url, "provenance": provenance})
            write(block_dir / "README.md", '\n'.join(block_readme) + '\n')
            suffix = f"{len(ordered)} steps + final project" if kind == 'workshop' else f"{len(ordered)} activities"
            index.append(f"| {title} | [Open {suffix}]({(block_dir / 'README.md').relative_to(ROOT).as_posix()}) |")
        index.append("")
    write(ROOT / "INDEX.md", '\n'.join(index))
    write(ROOT / "manifest.json", json.dumps({"revision": sha, "counts": dict(counts), "activities": records}, indent=2) + '\n')
    shutil.copyfile(CACHE / "LICENSE.md", ROOT / "LICENSE-freeCodeCamp.md")
    print(json.dumps(dict(counts)))


if __name__ == '__main__':
    main()

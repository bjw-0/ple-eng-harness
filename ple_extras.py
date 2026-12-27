# Copyright 2026 bjw-0
# Licensed under the Apache License, Version 2.0 (see LICENSE).
"""Engineering-task extras layered on the reference agent loop in serve.py.

Each feature is switched by an environment variable (set in submission.yaml `env:`), so ablations change one
flag at a time:

  PLE_PROBE=1      inspect the container once (file tree, tools, Python libraries) and add it to the task prompt
  PLE_GUIDE=1      add an engineering workflow section to the system prompt
  PLE_CHECKLIST=1  one model call turns the task into a deliverable checklist kept at the top of the context
  PLE_GATE=N       when the model says it is done, check the checklist's files exist and were written; send it back
                   up to N times if not
  PLE_VERIFY=N     then a reviewer call (fresh context) reads the deliverables against the task; send the model
                   back with the defects up to N times

  PLE_LENSES=1     with PLE_VERIFY=N: rotate the check through several lenses (requirements, independent recalculation
                   with tools, inputs and codes, files) and accept only when every lens in a row finds nothing, or
                   after N rounds. Without it the first PASS ends the run.

Every extra fails open: if a probe, a checklist call or a review errors, the run continues as the plain loop.
"""

from __future__ import annotations

import json
import os
import re
import shlex
from typing import Any


def flag(name: str, default: str = "0") -> int:
  try:
    return int(os.environ.get(name, default) or 0)
  except ValueError:
    return 0


PROBE = flag("PLE_PROBE")
GUIDE = flag("PLE_GUIDE")
CHECKLIST = flag("PLE_CHECKLIST")
GATE = flag("PLE_GATE")
VERIFY = flag("PLE_VERIFY")
LENSES_ON = flag("PLE_LENSES")
# no gate or review round starts with less than this many seconds left
MIN_ROUND_SEC = flag("PLE_MIN_ROUND_SEC", "900")
MARKER = "/tmp/.ple_start_marker"

GUIDE_TEXT = """

Work like a licensed engineer preparing a package for issue:
1. Requirements first. List every deliverable (exact path, file name, format) and every requirement, code clause, \
limit and acceptance criterion the task states. Treat safety and feasibility limits as hard constraints: one broken \
hard constraint fails the whole item, so check each one explicitly.
2. Read the inputs. Open every provided drawing, document, spreadsheet, model and email that bears on the task \
(use the task's own tools for its applications). Take values from the project files, not from memory; when you \
must assume something, state the assumption and its basis in the deliverable.
3. Calculate with code. Write each calculation as a Python script in the container, with units carried through, \
and keep the scripts. Prefer solvers and search (scipy, pulp/ortools, brute force) to hand-picked designs when the \
task asks to minimise cost or optimise; a cheaper compliant design scores higher.
4. Deliver early, then improve. Write a complete first version of every deliverable as soon as you can, then refine \
it. A missing or unreadable deliverable scores zero; an imperfect one gets partial credit.
5. Check before finishing. Re-open each deliverable, confirm format, path and contents, re-check every hard \
constraint against your numbers, and fix what fails. Do not stop while time remains and something can still be \
improved.
Never end your turn with a plan or a question: there is no one to answer. Act with the tools."""

PROBE_SCRIPT = r"""
echo "### files under @WORKDIR@ (depth 3, first 200)"
find @WORKDIR@ -maxdepth 3 -not -path '*/.git*' 2>/dev/null | head -200
for d in /filesystem /data /input /output /workspace /mnt/data /home/user; do
  [ -d "$d" ] && [ "$d" != "@WORKDIR@" ] && { echo "### files under $d (depth 3, first 80)"; find "$d" -maxdepth 3 -not -path '*/.git*' 2>/dev/null | head -80; }
done
echo "### programs"
for t in python3 pip3 node libreoffice soffice pdftotext pdftoppm pandoc unzip zip convert gcc java; do
  p=$(command -v $t 2>/dev/null) && echo "$t: $p"; done
echo "### python modules"
python3 - <<'PY' 2>/dev/null
import importlib.util as u
mods = ("numpy scipy pandas sympy pint matplotlib openpyxl xlsxwriter docx pptx reportlab fpdf pypdf PyPDF2 fitz "
        "pdfplumber ezdxf ifcopenshell shapely networkx pulp ortools cvxpy trimesh lxml yaml").split()
print("available:", " ".join(m for m in mods if u.find_spec(m)))
print("missing:", " ".join(m for m in mods if not u.find_spec(m)))
PY
echo "### user $(id -un) cpus $(nproc) $(free -m 2>/dev/null | awk '/Mem/{print "mem_mb "$2}')"
touch @MARKER@
"""

def probe_script(workdir: str) -> str:
  return PROBE_SCRIPT.replace("@WORKDIR@", shlex.quote(workdir)).replace("@MARKER@", MARKER)


CHECKLIST_PROMPT = """Before any work, turn the task above into a checklist. Answer with exactly two parts:

1. A JSON object in a ```json fence: {"deliverables": [{"path": "<exact path or file name the task asks for>", \
"format": "<docx|xlsx|pdf|md|csv|json|ifc|py|zip|...>", "must_contain": ["<required section, value or item>", ...]}], \
"hard_constraints": ["<each safety/feasibility/code limit that must hold>", ...], "objective": "<what to minimise or \
maximise, if any>"}
2. A short numbered plan (at most 10 steps).

Use paths exactly as written in the task; if the task names a folder but no file name, give the folder. Do not call \
tools."""

REVIEW_SYSTEM = """You are a senior licensed engineer doing the final check of a deliverable package before it is \
issued. You are strict and concrete. You cannot run tools; you see the task, the checklist and the files below."""

REVIEW_PROMPT = """Review the package against the task. List at most 8 concrete defects that would lose credit, most \
important first: missing or misplaced deliverables, wrong file format or name, required sections, tables or values \
that are absent, numbers that are wrong or inconsistent (units, arithmetic, code limits), requirements or hard \
constraints that are not addressed or are violated, and claims with no basis in the project files. For each defect \
say exactly what to change. Do not list style issues.

If nothing material is wrong, answer with the single word PASS."""

# the last message may itself be graded, so it must answer the task, not describe the check
FINAL = ("with the complete final answer to the original task, as if this were your first answer: what was delivered and "
         "where, the results and the assumptions. Do not describe this check or write about a re-verification.")

# (name, needs a reviewer call, text). A lens without a reviewer call is work the agent does itself, with its tools.
LENSES: list[tuple[str, bool, str]] = [
    ("requirements", True, "For this review look only at requirements. Go through the task sentence by sentence; for "
     "each deliverable, section, table, value, unit, format and naming rule it asks for, find where the package gives "
     "it. Report the ones that are missing, partial or in the wrong place."),
    ("recalculation", False, "Before this package is issued, check your own numbers independently. For each key result "
     "in the deliverables: read the governing inputs again from the project files, recompute it in a new script by a "
     "different route from the first one (closed form against numeric, hand formula against library, a bounding check), "
     "and compare. Check every hard constraint and code limit against the recomputed numbers. Fix the deliverables "
     "wherever the two disagree, keep the check scripts out of the deliverables folder unless the task wants them, "
     "then answer again " + FINAL),
    ("inputs and basis", True, "For this review look only at the basis of the work: values that do not match the "
     "project files, inputs that were provided and never used, wrong or missing code clauses, unit slips, unstated "
     "assumptions, hard constraints not shown to be met, and numbers that disagree between two places in the package."),
    ("improvement", False, "Compare the package with what an experienced engineer would issue for this task. Pick the "
     "three weakest parts (thin sections, missing load cases or checks, an unoptimised design, results without the "
     "calculation behind them), improve them with real work in the container, then re-open every deliverable to confirm "
     "it is complete and readable. Then answer again " + FINAL),
]

EXTRACT_SCRIPT = r"""
import os, sys, zipfile, re, json
paths = json.loads(sys.argv[1]); budget = int(sys.argv[2])
def text_of(p):
    ext = p.lower().rsplit(".", 1)[-1] if "." in p else ""
    try:
        if ext == "docx":
            try:
                import docx
                d = docx.Document(p)
                out = [x.text for x in d.paragraphs]
                for t in d.tables:
                    for r in t.rows:
                        out.append(" | ".join(c.text for c in r.cells))
                return "\n".join(out)
            except Exception:
                x = zipfile.ZipFile(p).read("word/document.xml").decode("utf8", "replace")
                return re.sub(r"<[^>]+>", " ", x)
        if ext in ("xlsx", "xlsm"):
            import openpyxl
            wb = openpyxl.load_workbook(p, data_only=False)
            out = []
            for ws in wb.worksheets:
                out.append(f"[sheet {ws.title} {ws.max_row}x{ws.max_column}]")
                for row in ws.iter_rows(max_row=60, values_only=True):
                    if any(v is not None for v in row):
                        out.append(" | ".join("" if v is None else str(v) for v in row[:20]))
            return "\n".join(out)
        if ext == "pdf":
            try:
                import pypdf
                return "\n".join((pg.extract_text() or "") for pg in pypdf.PdfReader(p).pages[:30])
            except Exception:
                return os.popen(f"pdftotext -l 30 '{p}' - 2>/dev/null").read()
        if ext == "zip":
            return "zip contents:\n" + "\n".join(f"{i.filename} {i.file_size}" for i in zipfile.ZipFile(p).infolist()[:200])
        with open(p, "rb") as f:
            data = f.read(200000)
        if b"\0" in data[:4096]:
            return f"(binary, {os.path.getsize(p)} bytes)"
        return data.decode("utf8", "replace")
    except Exception as e:
        return f"(could not read: {type(e).__name__}: {e})"
each = max(1500, budget // max(1, len(paths)))
for p in paths:
    t = text_of(p)
    if len(t) > each:
        t = t[: each * 2 // 3] + "\n[...]\n" + t[-each // 3 :]
    print(f"===== {p} ({os.path.getsize(p)} bytes) =====\n{t}\n")
"""


def checklist_json(text: str) -> dict[str, Any]:
  m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S) or re.search(
      r"(\{.*\})", text, re.S
  )
  if not m:
    return {}
  try:
    data = json.loads(m.group(1))
    return data if isinstance(data, dict) else {}
  except json.JSONDecodeError:
    return {}


PATH_RE = re.compile(r"(?<![\w.])(/(?:[\w.@+-]+/)*[\w.@+-]+\.[A-Za-z0-9]{1,5})\b")


def paths_in(text: str) -> list[str]:
  """Absolute file paths with an extension that a task text names."""
  seen: list[str] = []
  for p in PATH_RE.findall(text):
    if p not in seen and not p.startswith(("/usr/", "/bin/", "/etc/", "/proc/")):
      seen.append(p)
  return seen


def gate_script(paths: list[str], workdir: str) -> str:
  roots = " ".join(
      shlex.quote(r) for r in {workdir, "/filesystem", "/output", "/app"}
  )
  def one(p: str) -> str:
    if "/" not in p:  # a bare file name: look for it anywhere under the roots
      return (
          f"p=$(find {roots} -xdev -type f -name {shlex.quote(p)} 2>/dev/null | head -1); "
          f"[ -z \"$p\" ] && echo \"MISSING {p} (no file of that name)\" || "
          f"echo \"OK $p $(stat -c %s \"$p\") bytes $([ \"$p\" -nt {MARKER} ] && echo written || echo UNCHANGED)\""
      )
    return (
        f"p={shlex.quote(p)}; if [ -d \"$p\" ]; then echo \"DIR $p $(find \"$p\" -type f -newer {MARKER} | wc -l)"
      f" new files\"; elif [ -s \"$p\" ]; then echo \"OK $p $(stat -c %s \"$p\") bytes"
      f" $([ \"$p\" -nt {MARKER} ] && echo written || echo UNCHANGED)\"; elif [ -e \"$p\" ]; then echo \"EMPTY $p\";"
      " else echo \"MISSING $p\"; fi"
    )

  checks = "\n".join(one(p) for p in paths)
  return (
      f"cd {shlex.quote(workdir)} 2>/dev/null\n{checks}\n"
      f"echo '### files written during the task'\n"
      f"[ -e {MARKER} ] && find {roots} -xdev -type f -newer {MARKER} -not -path '*/.git/*'"
      " -not -path '*/__pycache__/*' 2>/dev/null | head -100"
  )

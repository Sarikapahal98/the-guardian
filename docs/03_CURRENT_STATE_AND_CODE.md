# 03 CURRENT STATE AND CODE: The Guardian

*Snapshot as of the end of the master chat. Items marked (unverified) were not confirmed by output the user pasted. Update this file after every task.*

## 1. Environment
- Windows, Command Prompt, VS Code. Project root: `C:\Users\sarik\the-guardian`.
- Python 3.13.7. Venv at `venv\` (activate: `venv\Scripts\activate`; prompt shows `(venv)`).
- `tree` is not recognized on this machine; use `git ls-files`.
- Installed (pinned in `requirements.txt`): blinker 1.9.0, click 8.5.0, colorama 0.4.6, Flask 3.1.3, Flask-SQLAlchemy 3.1.1, greenlet 3.5.6, iniconfig 2.3.0, itsdangerous 2.2.0, Jinja2 3.1.6, MarkupSafe 3.0.3, packaging 26.3, pluggy 1.6.0, Pygments 2.21.0, pytest 9.1.1, SQLAlchemy 2.0.54, typing_extensions 4.16.0, Werkzeug 3.1.8.
- NOT yet installed: `requests` (needed in Task 4).

## 2. Git and GitHub state
- Remote `origin` = GitHub repo `the-guardian`. Default branch `main`.
- Commit history on `main`:
  - `9277be7` chore: initial project skeleton with Flask app factory structure
  - `a68f48d` chore: fix .gitignore filename and add ignore rules
  - `d8feac5` chore: fix app/routing names
  - `732aba5` chore: move static/ into app/ and add app/templates/
  - `fbb279c` Merge pull request #1 from fix/project-skeleton (merge commit; local `main` pulled and in sync)
- Branches: `main`; `feature/distance-heuristic` (still at `9277be7`, no own commits, reserved for Tasks 4-5, must be updated from `main` before use); `feature/app-factory` (expected to exist for Task 1, unverified). Local `fix/project-skeleton` deleted. GitHub copy `origin/fix/project-skeleton` still listed (delete on GitHub, then `git fetch --prune`).
- Conventions: commit message `type: description`; branches `feature/...` / `fix/...` / `docs/...`; PRs merged with "Create a merge commit".

## 3. Repository layout (`git ls-files` on `main`, as verified)
```
.gitignore
README.md                  (empty)
config.py                  (Task 1 in progress, see section 5)
requirements.txt           (17 pinned packages, verified)
run.py                     (empty)
app/__init__.py            (empty)
app/extensions.py          (empty)
app/models.py              (empty)
app/routing/__init__.py    (empty)
app/routing/distance.py    (empty)
app/routing/mock_data.py   (empty)
app/routing/routes.py      (empty)
app/routing/solver.py      (empty)
app/chatbot/__init__.py    (empty)
app/chatbot/intents.py     (empty)
app/chatbot/routes.py      (empty)
app/layover/__init__.py    (empty)
app/layover/routes.py      (empty)
app/static/.gitkeep
app/templates/.gitkeep
data/.gitkeep
diagrams/.gitkeep
tests/.gitkeep
```
All Python files other than `config.py` were empty when last checked. Not tracked/ignored: `venv/`, `__pycache__/`, `*.pyc`, `.pytest_cache/`, `instance/`, `*.db`, `.env`.

## 4. Finalized configs
`.gitignore` (verified rules; line 3 and 4 had typos that were fixed in commit `a68f48d`):
```
venv/
__pycache__/
*.pyc
.pytest_cache/
instance/
.env
*.db
```

## 5. Code and contracts future chats must match
**`config.py` (target, Task 1):**
```python
import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me")
    SQLALCHEMY_DATABASE_URI = "sqlite:///guardian.db"
```
- Class is named `Config` (capital C). With Flask-SQLAlchemy 3, the relative SQLite path puts `guardian.db` in `instance/`.
- **Current blocker:** `python -c "from config import Config; print(Config.SQLALCHEMY_DATABASE_URI)"` raised `ImportError: cannot import name 'Config' from 'config' ... Did you mean: 'config'?`. A command importing lowercase `config` succeeded silently, so the file most likely defines a lowercase name. The user is fixing it. Confirm with their pasted output.

**Planned contracts (not written yet, keep consistent):**
- `app/extensions.py` exports `db = SQLAlchemy()`.
- `app/__init__.py` exposes `create_app(config_class=Config)`; extensions and Blueprints are attached inside it.
- Blueprint names: `routing`, `chatbot`, `layover`; imports like `from app.routing import ...`.
- Models: `Trip`, `Leg`, `Itinerary` in `app/models.py` (legs separate from itineraries); fields defined in Task 3.
- Solver pipeline names (Tasks 9-12) live in `app/routing/solver.py`; mock data access only through `app/routing/mock_data.py`.
- Tests under `tests/`, run with `pytest`; no live API calls in tests.

## 6. Artifacts and references
- Living notes doc (Claude Doc): "The Guardian - Developer Notes", https://claude.ai/artifact/HxG4jNZsDGBYX6w6vqeGmw : cheat sheet, concepts, debugging log, commit log, and a Step-by-step log with the user's screenshots inline.
- Also worth adding to Project Knowledge: `project_explanation.docx` (original design, source of truth for thresholds and layover rules), the SRS/roadmap PDF, and `guardian_roadmap_tracker.xlsx` (Status dropdown + dated tasks).

## 7. Lessons already learned (do not repeat)
- A misnamed `.gitignore.txt` is silently ignored by git; patterns that match nothing raise no error; test with `git check-ignore -v <path>`.
- Renaming outside git looks like delete + untracked; stage both the old and new paths.
- `git add` snapshots at that moment; re-add after editing. Check `git status` for leftover unstaged deletions before committing.
- A folder with `__init__.py` is a package named after the folder; typos in folder names break imports.
- Python is case-sensitive: `config` vs `Config`.
- Long git output opens a pager showing `(END)`; press `q`.

## 8. Open items
1. Fix `config.py` class name, rerun the verify command, commit (`feat:`), then `extensions.py`, `create_app`, `run.py`.
2. Delete `origin/fix/project-skeleton` on GitHub and run `git fetch --prune`.
3. Confirm the current branch with `git branch`.
4. Tracker start date is 2026-12-07; re-baseline if the pace differs.

**##STATE UPDATE: Task 0b (docs into repo)**

(1) 02_STEP_BY_STEP_ROADMAP.md
- Add under Phase 0: "Task 0b: docs/ folder in repo [DONE]" (branch docs/project-state, PR #2, merge commit).
- Task 1 sub-step (a) config.py: BLOCKED -> DONE (committed cc19228, local only, not pushed).
  Sub-steps (b) extensions.py, (c) create_app, (d) run.py, (e) boot: still TODO. Task 1 stays [IN PROGRESS].
- Phase 0 leftover: delete origin/fix/project-skeleton on GitHub, then git fetch --prune (still TODO).

(2) 03_CURRENT_STATE_AND_CODE.md
- Sec 2: main = 7552e76 (merge of PR #2). feature/app-factory = cc19228 (1 commit ahead of fbb279c, unpushed).
  docs/project-state deleted locally and on GitHub. feature/distance-heuristic still at 9277be7.
- Sec 3: add docs/02_STEP_BY_STEP_ROADMAP.md and docs/03_CURRENT_STATE_AND_CODE.md (tracked on main).
  01_MASTER_BLUEPRINT.md stays in Project Knowledge only, not in the repo.
- Sec 5: config.py is FIXED on feature/app-factory (blob 3f8c09f): class Config, SECRET_KEY from env
  with fallback, SQLALCHEMY_DATABASE_URI = "sqlite:///guardian.db", two blank lines before the class,
  ends with a newline. Verified printing sqlite:///guardian.db. On main, config.py is still empty.
  Remove the "Current blocker" paragraph.

(3) Commits
- cc19228 feat: add Config class with SECRET_KEY and SQLite URI (feature/app-factory, unpushed)
- 2ed645a docs: add roadmap and project state (docs/project-state)
- 7552e76 Merge pull request #2 from Sarikapahal98/docs/project-state (main)

(4) Lessons for the notes
- Commands: del -- -files | git --no-pager diff/log | git switch -c | git push -u origin <branch>
  | git branch -d | git fetch --prune | git restore <file> | git rev-parse --short <branch>:<file>
- Red in git diff = trailing whitespace. "No newline at end of file" = add a final Enter. PEP 8: 2 blank lines before a class.
- LF/CRLF warning on Windows (autocrlf) is harmless.
- A filename starting with "-" needs "--" before it. Redirect typos can create stray files.
- Keep an editor tab open across a branch switch and VS Code may write the old file back,
  creating a phantom "modified" file. Fix: prove the content is committed (matching blob hash), then git restore.
- A clean "git branch -d" plus a two-line graph in the log confirm a real merge commit (no squash).

(5) Next: resume Task 1 (feature/app-factory), sub-step (b) app/extensions.py: db = SQLAlchemy().
- Depends on: close the config.py tab; git switch feature/app-factory; git status clean;
  type config.py shows the Config class (not yet confirmed after Task 0b).
- Then: create_app(config_class=Config), run.py, boot (404 at / is expected), push, PR, merge.
- Apply this STATE UPDATE to docs/ as the last "docs:" commit of the Task 1 branch.

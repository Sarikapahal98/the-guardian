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
  - `7552e76` Merge pull request #2 from docs/project-state (merge commit; adds `docs/`)
  - `9bff776` last of four direct web-editor commits to `main` (`6e73694`, `bfdd73f`, `7528dce`, `9bff776`) that updated the two docs
  - `218ae2d` Merge pull request #3 from docs/fix-state-notes (merge commit; four docs commits refreshing the two docs)
  - `837aa7f` merge: bring main into feature/app-factory (on the feature branch; brought docs/ in)
  - `64cc76a` Merge pull request #4 from feature/app-factory (merge commit; Task 1: Config, db, create_app, run.py)
- Task 1 commits on main via PR #4: `cc19228`, `c22c55e`, `5288343`, `a5ef61b`, `050c975`
- Branches: `main` (at `64cc76a`, in sync with origin); `feature/distance-heuristic` (still at `9277be7`, reserved for Tasks 4-5, must be updated from `main` before use). `feature/app-factory` was merged and deleted locally and on GitHub. No other remote branches.
- Conventions: commit message `type: description`; branches `feature/...` / `fix/...` / `docs/...`; PRs merged with "Create a merge commit".

## 3. Repository layout (`git ls-files` on `main`, as verified)
```
.gitignore
README.md                  (empty)
config.py                  (written, Task 1)
requirements.txt           (17 pinned packages, verified)
run.py                     (written, Task 1)
app/__init__.py            (app/__init__.py            (written, Task 1: create_app))
app/extensions.py          (app/extensions.py          (written, Task 1: db))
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
docs/02_STEP_BY_STEP_ROADMAP.md
docs/03_CURRENT_STATE_AND_CODE.md
diagrams/.gitkeep
tests/.gitkeep
```
All other Python files are still empty (verified 19 Dec 2026).

- Docs: `docs/02_STEP_BY_STEP_ROADMAP.md` and `docs/03_CURRENT_STATE_AND_CODE.md` are tracked on `main`. `01_MASTER_BLUEPRINT.md` stays in Project Knowledge only.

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
**`config.py` (written, Task 1):**
```python
import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-only-change-me")
    SQLALCHEMY_DATABASE_URI = "sqlite:///guardian.db"
```
- Class is named `Config` (capital C). With Flask-SQLAlchemy 3, the relative SQLite path puts `guardian.db` in `instance/`.
config.py is on main (blob 3f8c09f): class Config, SECRET_KEY from env with fallback, SQLALCHEMY_DATABASE_URI = "sqlite:///guardian.db", two blank lines before the class, ends with a newline. Verified printing sqlite:///guardian.db.
**Contracts (extensions.py, create_app and run.py written in Task 1; the rest still planned, keep consistent):**
- `app/extensions.py` exports `db = SQLAlchemy()`.  Written (c22c55e).
- `app/__init__.py` exposes `create_app(config_class=Config)` (written, 5288343): builds `Flask(__name__)`, loads config with `app.config.from_object(config_class)`, calls `db.init_app(app)`, returns the app. Blueprints are NOT registered yet (Task 2).
- `run.py` calls `create_app()` at module level and runs `app.run(debug=True)` under `if __name__ == "__main__":` (written, a5ef61b).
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
- Long git output opens a pager (`less`) showing `(END)` or `~` lines; press `q`. While it is open, keystrokes go to `less`, not the shell: `s` saves a stray file named after whatever you type next. Prefer `git --no-pager ...`. Delete a stray file with a wildcard, e.g. `del "e --short HEAD*config.py"`.
- A filename starting with `-` needs `--` before it (`del -- -files`). A mistyped `>` redirect can create stray files, so run `git status` before every commit.
- Red blocks in `git diff` are trailing whitespace; `\ No newline at end of file` means the last line has no final Enter; PEP 8 wants two blank lines before a top-level class.
- The LF/CRLF warning on Windows (autocrlf) is harmless; git converts line endings itself.
- Close editor tabs of files that differ between branches before `git switch`; VS Code can write the old content back and create a phantom change. Before `git restore`, prove the content is committed: `git rev-parse --short <branch>:<file>` must match the hash after the dots in `git diff`'s `index` line.
- If two diffs show the same `index a..b` hash, the file did not change (the edit was not saved).
- A clean `git branch -d` plus a two-line graph in `git log --graph` confirms a merge commit (no squash or rebase).
- Editing in GitHub's web editor commits straight to `main`; run `git fetch`, then `git pull` (fast-forward) before branching.
- `ImportError: cannot import name X` means Python found the module but the name is not inside it. Check the file's content and which branch you are on before suspecting anything else.
- A branch only holds the commits that existed when it was created. New work on `main` (like `docs/`) arrives with `git merge origin/main -m "merge: ..."`. Check with `git fetch`, then `git ls-tree --name-only origin/main` versus `HEAD`.
- `db = SQLAlchemy()` lives unattached in `app/extensions.py`; `db.init_app(app)` attaches it inside `create_app()`. This avoids circular imports and lets tests build their own app.
- A 404 at `/` is correct while no routes exist. A `/favicon.ico` 404 is the browser asking for a tab icon; ignore it.
- Write the PR description in your own words even when working solo. It is the permanent record of why (PR #4 was merged with none).

## 8. Open items
1. Task 2 next: branch `feature/blueprints` from an up-to-date `main` (`git switch main`, `git pull`, `git status`).
2. Tracker start date is 2026-12-07 but Task 1 finished on 19 Dec; re-baseline cell B2 or accept the lag.
3. `feature/distance-heuristic` is still at `9277be7`; update it from `main` before Task 4.
4. `findstr` is not recognized on this machine (`C:\Windows\System32` is probably missing from PATH); use git or VS Code search instead.

# 03 CURRENT STATE AND CODE: The Guardian

*Snapshot as of the end of the master chat. Items marked (unverified) were not confirmed by output the user pasted. Update this file after every task.*

## 1. Environment
- Windows, Command Prompt, VS Code. Project root: `C:\Users\sarik\the-guardian`.
- Python 3.13.7. Venv at `venv\` (activate: `venv\Scripts\activate`; prompt shows `(venv)`).
- `tree` is not recognized on this machine; use `git ls-files`.
- Installed (pinned in `requirements.txt`): blinker 1.9.0, click 8.5.0, colorama 0.4.6, Flask 3.1.3, Flask-SQLAlchemy 3.1.1, greenlet 3.5.6, iniconfig 2.3.0, itsdangerous 2.2.0, Jinja2 3.1.6, MarkupSafe 3.0.3, packaging 26.3, pluggy 1.6.0, Pygments 2.21.0, pytest 9.1.1, SQLAlchemy 2.0.54, typing_extensions 4.16.0, Werkzeug 3.1.8, certifi 2026.11.20, charset-normalizer 3.5.3, idna 3.22, requests 2.34.2, urllib3 2.8.1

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
  - - `da64040` docs: update roadmap and state after Task 1 (commit on `docs/task1-state`)
  - `86da736` Merge pull request #5 from docs/task1-state (merge commit; `main` was here when Task 2 started)
  - `e352569` Merge pull request #6 from feature/blueprints (merge commit; Task 2: Blueprints, /health, first pytest)
  - `b2d9a50` Merge pull request #7 from docs/task2-state (docs-only, records the Task 2 merge)
  - `4ac0bfc` Merge pull request #8 from feature/data-models (Task 3: models, ER draft)
  - `e667b91` Merge pull request #9 from docs/task3-state (docs-only)
  - `c76d113` Merge pull request #10 from feature/distance-heuristic (Task 4: geocoding)
- Task 4 commits on main via PR #10: `5e7fa71`, `189f125`, `0bd65ba`, `9203129`, `9567702`
- Task 1 commits on main via PR #4: `cc19228`, `c22c55e`, `5288343`, `a5ef61b`, `050c975`
- Task 2 commits on `feature/blueprints` (branched from `86da736`):
  - `0d0bd7d` feat: add routing blueprint with /health route
  - `dd9739c` feat: add chatbot blueprint
  - `cb36a14` feat: add layover blueprint
  - `91f5306` feat: register blueprints in create_app
  - `f3a3ad2` chore: add pytest.ini so tests can import the app package
  - `35196b6` test: add app fixtures and /health test
  - `3d6ede4` style: remove trailing blank lines in tests
  - `9f8ec5e` docs: update roadmap and state after Task 2 (last commit on the branch)
- Task 3 commits on main via PR #8: `133799c`, `cf3be9d`, `ac658dc`, `111b69f`
- The Task 3 docs PR's own merge commit is recorded in the Task 4 docs update.
- Branches: `main` (last code merge c76d113, PR #10; docs-only PRs after it are recorded in the next update, so `git log` is the source of truth for the exact tip). `feature/distance-heuristic` was merged and deleted locally and on GitHub; recreate it from `main` for Task 5. `feature/blueprints` and `feature/data-models` were merged and deleted too.
- `feature/app-factory` was merged and deleted locally and on GitHub. No other remote branches.
- Conventions: commit message `type: description`; branches `feature/...` / `fix/...` / `docs/...`; PRs merged with "Create a merge commit".

## 3. Repository layout (`git ls-files` on `main`, as verified)
```
.gitignore
README.md                  (empty)
config.py                  (Task 1)
pytest.ini                 (Task 2: pythonpath = ., testpaths = tests)
requirements.txt           (22 pinned packages)
run.py                     (Task 1)
app/__init__.py            (Tasks 1-2: create_app, registers the three Blueprints)
app/extensions.py          (Task 1: db)
app/models.py              (Task 3: Trip, Itinerary, Leg)
app/routing/__init__.py    (Task 2: exports bp)
app/routing/routes.py      (Task 2: bp + /health)
app/routing/distance.py    (Task 4: geocode)
app/routing/mock_data.py   (empty)
app/routing/solver.py      (empty)
app/chatbot/__init__.py    (Task 2: exports bp)
app/chatbot/routes.py      (Task 2: bp, no routes yet)
app/chatbot/intents.py     (empty)
app/layover/__init__.py    (Task 2: exports bp)
app/layover/routes.py      (Task 2: bp, no routes yet)
app/static/.gitkeep
app/templates/.gitkeep
data/.gitkeep
diagrams/.gitkeep
diagrams/er_diagram.md     (Task 3: ER draft)
docs/02_STEP_BY_STEP_ROADMAP.md
docs/03_CURRENT_STATE_AND_CODE.md
tests/.gitkeep
tests/conftest.py          (Task 2: fixtures app, client)
tests/test_app.py          (Task 2: test_health_return_ok)
tests/test_distance.py     (Task 4: geocode and rate limiter tests)

```
All other Python files are still empty (verified 20 Dec 2026).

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
- `app/__init__.py` exposes `create_app(config_class=Config)` (written, 5288343): builds `Flask(__name__)`, loads config with `app.config.from_object(config_class)`, calls `db.init_app(app)`, returns the app. Blueprints are registered (Task 2).
- `run.py` calls `create_app()` at module level and runs `app.run(debug=True)` under `if __name__ == "__main__":` (written, a5ef61b).
- Blueprint names: `routing`, `chatbot`, `layover`; imports like `from app.routing import ...`.
- Models (written, Task 3): Trip 1-many Itinerary 1-many Leg in `app/models.py`. Deletes cascade; `Itinerary.legs` is ordered by `sequence`. Money is whole rupees (`budget_inr`, `cost_inr`), times are naive IST, totals are calculated from legs. Tables are made with `db.create_all()`, which does not alter existing tables.
- Solver pipeline names (Tasks 9-12) live in `app/routing/solver.py`; mock data access only through `app/routing/mock_data.py`.
- Tests under `tests/`, run with `pytest`; no live API calls in tests.
**Task 2 contracts (written, verified: `pytest -v` shows 1 passed):**
- Each Blueprint package exports `bp`: `from app.routing import bp`, `from app.chatbot import bp`, `from app.layover import bp`. The Blueprint is defined in the package's `routes.py` and re-exported from `__init__.py`. Names are `"routing"`, `"chatbot"`, `"layover"`.
- `app/routing/routes.py`:
```python
from flask import Blueprint

bp = Blueprint("routing", __name__)


@bp.route("/health")
def health():
    """Tiny endpoint that proves the app is up."""
    return {"status": "ok"}, 200
```
- `create_app` imports the three as `routing_bp`, `chatbot_bp`, `layover_bp` and calls `app.register_blueprint(...)` for each, in that order, after `db.init_app(app)` and before `return app`.
- `GET /health` returns `{"status": "ok"}` with status 200 (verified in the browser at http://127.0.0.1:5000/health). It lives in the routing Blueprint; this is a design choice that can move later. The chatbot and layover Blueprints have no routes until Tasks 16 and 19.
- `tests/conftest.py` defines fixture `app` (builds `create_app()` and sets `TESTING=True`) and fixture `client` (`app.test_client()`).
- `pytest.ini` at the project root sets `pythonpath = .` and `testpaths = tests`.
- Tests run with plain `pytest -v` from the project root, with the venv active.
- `app/routing/distance.py` (Task 4): `geocode(place_name)` returns `(lat, lon)` floats and raises `GeocodingError`. Requests are spaced 1 second apart within one process. Tests fake `requests.get` and the clock.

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
- Plain `pytest` puts the folder of `conftest.py` (`tests\`) on `sys.path`, not the project root, so `from app import create_app` fails with `ModuleNotFoundError: No module named 'app'`. `python -m pytest` works because it adds the current folder. The permanent fix is `pythonpath = .` in `pytest.ini`.
- `git commit` records only what is staged: committing before `git add` fails with "no changes added to commit".
- `...` in instructions is a placeholder, not code; replace it with the real argument.
- A Blueprint is a bundle of routes that cannot run alone; `app.register_blueprint(bp)` plugs it into the app. Import each `bp` under a distinct alias (`routing_bp`, ...) so the names do not overwrite each other.
- A fixture is a function marked `@pytest.fixture`; a test receives it by listing its name as a parameter. Fixtures in `tests/conftest.py` are found automatically.
- A trailing blank line shows as a lone `+` or `-` in `git diff`. A removed line followed by `\ No newline at end of file` means the old last line had no newline.
- `git status` before a push says "up to date" only against the last fetch; run `git fetch` first.
- `git diff` does not list untracked files, so an empty diff on brand-new files is expected; use `git status` to see them.
- `git --no-pager grep -n "<text>" HEAD -- <path>` proves what a commit really contains, without opening the file.
- Pressing Enter at the end of a file can leave an invisible auto-indent line; the diff shows it as `-` followed by `\ No newline at end of file`.

## 8. Open items
1. Task 5 next: OSRM road distance and range classification.
2. Tracker start date is 2026-12-07 but Task 2 finished on 21 Dec; re-baseline cell B2 or accept the lag.
3. Parked: group booking (SRS REQ-3.3) has no table or roadmap task.
4. `findstr` is not recognized on this machine (`C:\Windows\System32` is probably missing from PATH); use git or VS Code search instead.
5. Parked: add a test that an unknown URL returns 404.
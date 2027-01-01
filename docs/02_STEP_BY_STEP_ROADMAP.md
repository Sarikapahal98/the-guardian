# 02 STEP-BY-STEP ROADMAP: The Guardian

Statuses: **[DONE]**, **[IN PROGRESS]**, **[TODO]**. One dedicated chat per task. Task N = Day N of the 28-day plan (Tasks 25 and 26 cover two days each). Update statuses here after each task; the tracker spreadsheet (`guardian_roadmap_tracker.xlsx`, start date cell B2 = 2026-12-07) mirrors this.

Each task: **Branch** | **In** (inputs) | **Out** (expected outputs) | **Files** | **Done when**. Every task ends with atomic commits, a PR merged with "Create a merge commit", and a STATE UPDATE block.

---

## PHASE 0: Planning and skeleton
### Task 0: SRS, roadmap, repo skeleton cleanup **[DONE]**
- Out: SRS + 28-day roadmap, repo on GitHub, PR #1 merged (merge commit `fbb279c`) fixing `.gitignore` name, `routiing` -> `routing`, `routes.[py` -> `routes.py`, `static/` moved into `app/`, `app/templates/` added. `requirements.txt` already correct.
- Leftover housekeeping **[DONE]**: fix/project-skeleton deleted locally and on GitHub, pruned.

### Task 0b: docs/ folder in repo **[DONE]**
- Out: `docs/02_STEP_BY_STEP_ROADMAP.md` and `docs/03_CURRENT_STATE_AND_CODE.md` tracked on `main` (branch `docs/project-state`, PR #2, merge commit `7552e76`). `01_MASTER_BLUEPRINT.md` stays in Project Knowledge only.

## PHASE 1: Foundations (Week 1)
### Task 1: Flask app factory **[DONE]** (Day 1)
- Branch: `feature/app-factory`
- In: empty skeleton, venv active.
- Out: `Config` class; `db = SQLAlchemy()`; `create_app(config_class=Config)`; `run.py`; app boots.
- Files: `config.py`, `app/extensions.py`, `app/__init__.py`, `run.py`.
- Sub-steps: (a) config.py DONE (cc19228). (b) extensions.py DONE (c22c55e). (c) create_app() DONE (5288343, style fix 050c975). (d) run.py DONE (a5ef61b). (e) first boot DONE: dev server runs, 404 at / as expected. Merged via PR #4 (merge commit 64cc76a); 837aa7f brought main (docs/) into the branch.
- Done when: `python config`-import check prints `sqlite:///guardian.db`; the dev server starts with no traceback (a 404 at `/` is expected, no routes yet).

### Task 2: Blueprints wiring **[DONE]** (Day 2)
- Branch: `feature/blueprints`
- In: Task 1 merged.
- Out: `routing`, `chatbot`, `layover` Blueprints registered in `create_app`; a `/health` route returning 200; first pytest using Flask's test client and an app fixture.
- Files: `app/routing/__init__.py`, `app/routing/routes.py`, `app/chatbot/__init__.py`, `app/chatbot/routes.py`, `app/layover/__init__.py`, `app/layover/routes.py`, `app/__init__.py`, `tests/conftest.py`, `tests/test_app.py`, `pytest.ini`.
- Done when: `pytest` passes and `/health` returns 200 in the browser.
- Result: Blueprints routing, chatbot, layover registered in create_app in that order; /health lives in the routing Blueprint; fixtures app and client in tests/conftest.py; 1 passed.
- Merged via PR #6 (merge commit e352569); feature/blueprints deleted locally and on GitHub.

### Task 3: Data layer and ER draft **[DONE]** (Day 3)
- Branch: `feature/data-models`
- In: Tasks 1-2 merged.
- Out: SQLAlchemy models `Trip`, `Leg`, `Itinerary` (legs modeled separately from itineraries); tables created in an app context; first ER diagram draft.
- Files: `app/models.py`, `app/extensions.py` (if needed), `diagrams/er_diagram.*`.
- Done when: a Python shell session creates tables, inserts an itinerary with legs, and queries it back; ER diagram committed.
- Result: Trip, Itinerary, Leg models in app/models.py; tables created, rows inserted and queried back in a shell; ER draft in diagrams/er_diagram.md.
- Merged via PR #8 (merge commit 4ac0bfc); feature/data-models deleted locally and on GitHub.

### Task 4: Nominatim geocoding **[DONE]** (Day 4)
- Branch: `feature/distance-heuristic` (already exists at `9277be7`; update it from `main` first, or recreate)
- In: Tasks 1-3 merged; `pip install requests` then re-run `pip freeze > requirements.txt` (Command Prompt).
- Out: `geocode(place_name) -> (lat, lon)` with User-Agent, timeout, and a clear error for "not found"; tests with a mocked HTTP response.
- Files: `app/routing/distance.py`, `tests/test_distance.py`, `requirements.txt`.
- Done when: a real call geocodes two Indian cities by hand; unit tests pass without network.
- Result: geocode(place_name) returns (lat, lon) floats or raises GeocodingError; limited to one request per second; Chandigarh and Delhi checked live; 7 tests pass without network.
- Merged via PR #10 (merge commit c76d113); feature/distance-heuristic deleted locally and on GitHub.

### Task 5: OSRM road distance and range classification (Day 5)
- Branch: `feature/distance-heuristic` (recreate from `main`)
- In: Task 4.
- Out: `road_distance(a, b) -> (km, minutes)`; `classify_trip(km) -> Short | Medium | Long` using thresholds from `project_explanation.docx`.
- Files: `app/routing/distance.py`, `tests/test_distance.py`.
- Done when: classification tests cover each band and its boundaries; manual run on a real city pair works.

### Task 6: Buffer and review (Day 6) **[TODO]**
- Catch up, commit-hygiene review, manual end-to-end test of geocode + distance + classification, update notes.

## PHASE 2: Mock data and routing engine (Week 2)
### Task 7: Mock flight dataset (Day 7)
- Branch: `feature/mock-data`
- Out: realistic simulated flights (routes, departure/arrival times, prices, variety of cheap/slow vs expensive/fast) as JSON + loader.
- Files: `data/flights.json`, `app/routing/mock_data.py`, `tests/test_mock_data.py`.

### Task 8: Mock train and road datasets (Day 8)
- Branch: `feature/mock-data` (continues)
- Out: trains and road options (cab, shared cab, bus, metro, auto, walk) with the same schema style; support for connecting/joint trips in flat data.
- Files: `data/trains.json`, `data/road_options.json`, `app/routing/mock_data.py`, tests.

### Task 9: Major Leg selection (Day 9)
- Branch: `feature/solver`
- In: classification (Task 5), mock data (Tasks 7-8).
- Out: function choosing candidate Major Legs by range, budget and excluded modes ("no trains" becomes a filter predicate).
- Files: `app/routing/solver.py`, `tests/test_solver.py`.

### Task 10: First/Last mile connectors (Day 10)
- Branch: `feature/solver` (continues)
- Out: connectors computed backward from the Major Leg's departure/arrival (first mile must end in time for departure).
- Files: `app/routing/solver.py`, `app/routing/mock_data.py`, tests.

### Task 11: Cost/time summation and validation (Day 11)
- Out: total cost and time across all legs; reject over budget or past deadline; careful money/time arithmetic.
- Files: `app/routing/solver.py`, tests.

### Task 12: Ranking and Top 10 (Day 12)
- Out: fit score (cost + time blend, formula agreed with the user), Top-10 selection, thorough solver unit tests.
- Files: `app/routing/solver.py`, `tests/test_solver.py`.
- Done when: solver tests pass including empty-result and tie cases.

## PHASE 3: Frontend, filters, chatbot (Week 3)
### Task 13: Input form (Day 13)
- Branch: `feature/frontend`
- Out: Jinja2 base template + search form (A, B, budget, deadline, preferences) posting to the routing Blueprint.
- Files: `app/templates/base.html`, `app/templates/index.html`, `app/routing/routes.py`, `app/static/`.

### Task 14: Results page (Day 14)
- Out: Top-10 itinerary cards (legs, total cost/time), "nothing found" state.
- Files: `app/templates/results.html`, `app/static/`, `app/routing/routes.py`.

### Task 15: Mode checkbox filters (Day 15)
- Out: dynamic inclusion/exclusion filters; decide client-side filtering vs server re-query (explain trade-off).
- Files: `app/templates/results.html`, `app/static/js/filters.js`, `app/routing/routes.py`.

### Task 16: Rule-based chatbot intents (Day 16)
- Branch: `feature/chatbot`
- Out: intent matcher for phrases like "no flights", "only shared cabs"; unit tests.
- Files: `app/chatbot/intents.py`, `app/chatbot/routes.py`, `tests/test_intents.py`.

### Task 17: Chatbot <-> filter state (Day 17)
- Out: chatbot intents update the same filter state the checkboxes use; UI chat panel.
- Files: `app/chatbot/routes.py`, `app/templates/results.html`, `app/static/js/`.

### Task 18: Integration pass and buffer (Day 18)
- Out: form -> engine -> results -> filters -> chatbot works end to end; bugs logged; atomic commits.

## PHASE 4: Layover Manager, polish, docs (Week 4)
### Task 19: Layover detection and Safe Window (Day 19)
- Branch: `feature/layover`
- Out: detect qualifying layovers; Safe Window and reverse-alarm calculation (rules in docx); unit tests.
- Files: `app/layover/routes.py` (+ a logic module under `app/layover/`), `tests/test_layover.py`.

### Task 20: Hotel/POI suggestions and sub-routes (Day 20)
- Out: simulated hotels/POIs within the Safe Window; reuse connector logic for "how to reach".
- Files: `data/hotels.json`, `data/pois.json`, `app/layover/`, tests.

### Task 21: Sleep/Explore chatbot flow and UI (Day 21)
- Out: chatbot offers Sleep/Explore; UI shows the nested mini-itinerary and reverse-alarm time.
- Files: `app/chatbot/`, `app/layover/routes.py`, `app/templates/`.

### Task 22: Test expansion (Day 22)
- Out: pytest coverage for solver, distance classification, layover math, intents; edge cases listed in `01` section 7.
- Files: `tests/`.

### Task 23: Polish and error states (Day 23)
- Out: friendly handling for not-found places, API failures, zero results, bad input; UI pass.

### Task 24: Documentation (Day 24)
- Branch: `docs/readme-diagrams`
- Out: README (setup, run, test, architecture, screenshots), final architecture diagram and ER diagram.
- Files: `README.md`, `diagrams/`.

### Task 25: Buffer, fixes, end-to-end retest (Days 25-26)
### Task 26: Wrap-up (Days 27-28)
- Out: demo script/walkthrough, final commit, tag `v1.0`, "what I'd build next" note.

---
**Pace note:** tracker dates are calendar days from 2026-12-07. Re-baseline the start date in the tracker if the real pace differs. If the schedule slips, simplify the Layover Manager (Tasks 19-21) first, never skip tests or docs.

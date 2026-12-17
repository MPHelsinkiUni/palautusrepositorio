## Did the agent arrive at a working solution, and how did you make sure of it?
It arrived at a working solution and I verified it by checking the tests, the live app and the code myself.
## How much did you have to steer the agent along the way?
Not much. Not anymore. It was self-propelled as long as I forcefully told it the restriction and forbiddden parameters at the start of the conversation.
## How good were the tests made by the agent?
Good enough, covered the necessary components for the app.
## Is the code made by the agent understandable, and how did the agent change the code you made in the previous exercise?
It was understandable and it often liked to use different wording and () -> function types of notation or writing. It was relatively easy to construct the app's overall structure to see.
## Was it easy to make the change yourself?
Quite.
## Did the agent follow the instructions of the prompt file? How did you make sure of it, and did the prompt file need to be changed?
Yes. I read it myself.
## What did the review find, and were the findings justified?
This was the review.
```
Findings
Coverage and quality of the tests
Test gap: core game classes are untested. test_app.py:13 covers Flask routes, but Tuomari, both AI implementations, KPSTemplate, concrete game classes, and luo_peli have no direct tests. Suggested fix: add focused unit tests for every move combination, memory rollover, AI move order, invalid moves, and factory return types.
Test gap: ties are not explicitly verified. There is a close-score test, but no round where both moves are identical. Add assertions in test_app.py:88 for the tie counter and unchanged win scores.
Good coverage: application and acceptance workflows. The 7 unittest cases and 8 passing Robot cases cover page modes, wins, losses, invalid moves, reset behavior, and game termination.
Robot static analysis found no undefined keywords or unresolved references.
Composition over inheritance
No significant violation found. kps_template.py:5 uses inheritance for the appropriate Template Method scenario; the concrete classes only override specific steps.
Static factory methods
factory.py:7 provides a clear luo_peli() static factory. It is type annotated and validates unknown types.
app.py:84 duplicates mode selection instead of using this factory, making the web and CLI entry points diverge. Suggested fix: introduce game-mode resolution shared by both interfaces or use the factory in the web layer.
Design patterns
Template Method: clearly implemented in kps_template.py:9. It centralizes the CLI game loop while subclasses implement AI setup and move selection.
Factory: factory.py:7 selects concrete game implementations.
Encapsulation and information hiding
Private state is accessed externally. app.py:124 assigns _siirto directly. This bypasses Tekoaly’s API and makes implementation details of the AI dependent on the web route. Suggested fix: add an explicit public nollaa() or aseta_siirto() method.
Public score fields in tuomari.py:4 are mutated through public assignment. A future change could silently bypass invariants. Suggested fix: expose read-only properties or dedicated methods for recording and querying scores.
Common-code extraction
Game-ending rules are duplicated. app.py:52 uses the web implementation’s constants, while kps_template.py:6 separately defines 3 wins and 2 lead. Changes can leave CLI and web behavior inconsistent. Suggested fix: create a shared game-state/service class used by both interfaces.
No unrelated utility extraction is needed in this small project.
Template methods
kps_template.py:42 includes no-op hook methods and one abstract method. This is a valid Template Method implementation.
Suggested improvement: return move-validation and game-ending operations as explicit methods instead of inlining their conditions in pelaa().
Stacks and builders
No stacks or builders are used. Nothing worth remarking found; neither pattern is required by this domain.
Security
Debug mode enabled in application startup. app.py:149 calls app.run(debug=True). Debug mode must not be used in production. Suggested fix: remove it or gate it behind an environment variable.
Fixed development secret is used as the application secret. app.py:17 uses a hard-coded key. Deployments could use the known key to forge Flask session cookies. Suggested fix: require SECRET_KEY from environment configuration and never ship a default secret.
No CSRF protection. State-changing routes exist at app.py:84, app.py:96, and app.py:137. Suggested fix: add Flask-WTF or another CSRF protection mechanism.
HTTPS/TLS is not configured. The application relies on Flask’s development server and does not enforce HTTPS or secure session configuration. Suggested fix: serve behind TLS-enabled production infrastructure and mark session cookies Secure, HttpOnly, and Lax or Strict.
No SQL injection surface exists. Jinja template rendering is autoescaped, and values displayed as move names come from a fixed mapping, so no immediate XSS finding was identified.
Validation
unittest: 7 tests passed.
Robot Framework: 8 tests passed.
RobotCode static analysis: 0 errors, warnings, infos, or hints.
Files reviewed
src/app.py
src/factory.py
src/index.py
src/AppLibrary.py
src/kps_template.py
src/kps_pelaaja_vs_pelaaja.py
src/kps_tekoaly.py
src/kps_parempi_tekoaly.py
src/tekoaly.py
src/tekoaly_parannettu.py
src/tuomari.py
tests/test_app.py
src/tests/web_ui.robot
src/templates/index.html
src/templates/game.html
src/static/style.css
pyproject.toml

```
It looked about right
## What new things did you learn?
Nothing. It's just AI.

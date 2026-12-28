# How we keep this real engineering

Two sources shaped this page: a developer's talk on why the system under your tools matters more than the tools, and published reports on what goes wrong in sites built by prompting an AI and shipping whatever comes out.

AI writes some of this code too. The difference is that every line is understood, tested and owned by a person.

## The ideas we took from the talk

| Idea | What we do about it |
|---|---|
| Tools come and go, and what's underneath stays | No framework. Lessons teach the idea in plain Python before any library does it for you. |
| AI can write syntax. You bring the understanding. | Every lesson has an AI-style answer with a mistake to find. No change is finished until the owner can explain it. |
| People care that it works, not what it's made with | We judge every change on an old phone with a weak signal |
| You can't wish away delay, memory limits or a huge download | `tests/page.py` sets size limits. Python downloads only when someone opens an editor. |
| Know what loads, what blocks the screen and what repeats | All scripts are requested at once, fonts load after the lesson, and nothing comes from another company's server |
| Someone will press the button twice | Three fast taps on Check count once, and a test proves it |
| Don't do heavy work for every key someone types | Saving waits for a short pause in typing |
| Every new package is one more suspect | Our only outside code is Brython. A new one needs a reason, a size and the owner's yes. |
| Real HTML, forms, keyboard and accessibility come first | Real buttons, labels and headings. Tests check names, tap size and contrast on every page. |
| Know what happens between the tap and the answer | "What really happens when..." on the Words page teaches it |
| Fetch only what you need | Nobody downloads thousands of items to show ten. When there's a database, lists come in pages. |
| Expect slow, failed and missing answers | Slow Python, no Python, full storage and damaged saves each have a message and a test |
| Good performance also saves battery, data and trust | The first page is under 130 KB |
| No framework can make security decisions for you | Text people type is cleaned, and a browser policy blocks anything that isn't ours |
| "It works on my machine" isn't proof | GitHub rebuilds and tests a clean copy after every change |
| Learn one main tool well, and add others when there's a reason | One route, one language and one project at a time |

We left out his advice on specific frameworks, because we don't use one. Closures, the event loop and memory clean-up belong in a later software subject, when learners can see why they matter.

## Mistakes vibe-coded sites make

| Mistake | How we avoid it now | Before accounts (phase 4) |
|---|---|---|
| Text from users runs as code. In [Veracode's 2026 tests](https://www.veracode.com/wp-content/uploads/2026-GenAI-Report-Infographic.pdf), AI failed to prevent this 85% of the time. | `esc` and `md` clean it, a security policy backs them up, and a test types code into every box | Clean it on the server too |
| Secret keys in the page. A scan of 5,600 apps [found over 400](https://reflektlab.ai/blog/vibe-coding-security/). | We have no keys | Keys live on the server only. Scan for them before every push. |
| A database anyone can read, because row rules are missing | No database | Row rules on every table, closed by default, with a test that person A can't read person B's rows |
| Checking who you are, but not what's yours | No accounts | Check ownership on the server for every request |
| Rules checked only in the browser | True for our checks today, so we never call a pass proof of skill | Run checks again on the server |
| No limit on sign-in attempts or costly requests | No sign-in | Limits on both, and a spending cap |
| No security headers | GitHub Pages doesn't let us set them, so the policy is in the page | Set real headers when we move to Cloudflare |
| Nothing happens after a click | Loading, failed, empty and done all have words | Same |
| Missing tab icon, link picture, description or not-found page | All there, and tested | Same |
| Buttons and links that go nowhere, or leftover sample text | Search for `YOUR-USERNAME` before launch and try every link | Same |
| The same look as every other AI site | Our own transit-line map, colours and words. No stock gradients or made-up reviews. | Same |
| One giant file nobody can read | Small files in `js/`, each with one job | Same |
| Packages that don't exist or weren't checked | One dependency, kept in the repo | Look up each one, its owner and its age before installing |
| No tests, or tests that can't fail | We break the site on purpose to see the tests catch it | Same |
| No way back | Git, with a commit after each change that works | Backups, and a practice restore |

## Before anything goes public

- [ ] `python tests/verify.py` and `python tests/page.py` both end with `PROBLEMS: 0`
- [ ] No `YOUR-USERNAME` or `YOUR NAME` anywhere, and every link opens the right place
- [ ] No keys, passwords, private notes or personal details in the repo
- [ ] Someone other than the builder tried to break it on a real phone
- [ ] The owner can explain what changed and why

## What we know is still weak

- Search engines see one page, because lessons sit behind `#` addresses. Phase 2 should give each lesson its own page.
- Progress lives in one browser. Clearing its data loses it.
- `pylib.js` was cut from Brython 3.15.1 with a one-off script. Before updating Brython, make that a proper build step.
- Splitting the code into small files made lessons appear about half a second later in our worst-case test, which was a slow phone and a basic test server. Measure it again on the live site.
- The voice, and saving the LinkedIn picture, haven't been tested on real phones.

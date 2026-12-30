# Contributing

## Setup

You need Blood `0.0.26` (the version pinned in `workspace.blood`), Clang 16 or newer, and a Chromium-based browser for the live tests.

```sh
git clone https://github.com/ohmymex/blood-cdp.git
cd blood-cdp
blood pkg lock
```

## Before you open a pull request

Run the same checks as CI:

```sh
blood check
blood lint
blood test
CDP_LIVE=1 blood test
```

`blood lint` must report 0 findings. On Linux hosts where Chrome's sandbox cannot start, add `CDP_NO_SANDBOX=1` to the live run.

## What a change needs

- A new `Browser` method gets a `MockTransport` test in `src/browser_tests.blood` that checks the exact frames it sends.
- A change to launch, connect, or close also gets a run of the live tests, and the pull request says which browser and version you used.
- A change to the public API gets a line under `Unreleased` in `CHANGELOG.md`.
- If you change the diagram, edit `docs/assets/architecture.py` and regenerate both SVGs with `python3 docs/assets/architecture.py`.

## Commits

Write the subject in the imperative and say what changed (`Add Browser.hover`, `Fix goto waiting on same-document navigation`). Keep built binaries such as `examples/scrape/demo` out of commits; `.gitignore` already excludes them.

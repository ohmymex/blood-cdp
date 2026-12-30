# Changelog

Notable changes to blood-cdp. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/). Before 1.0, a minor release can break the API.

## [Unreleased]

### Added

- CI on `ubuntu-24.04` and `macos-15`: `blood check`, `blood lint`, the offline tests, the live browser tests, and a run of the scrape example.
- Architecture diagram in the README, with light and dark variants.
- `CDP_NO_SANDBOX=1` in the live tests and the scrape example, for hosts where Chrome's sandbox cannot start.
- `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`, and issue and pull request templates.

## [0.1.0] - 2026-12-30

### Added

- `Browser.launch` starts Chrome, Chromium, Edge, or Brave with a temporary profile and connects through `DevToolsActivePort`.
- `Browser.connect` and `Browser.connect_endpoint` attach to a browser that is already running.
- Page automation: `goto`, `reload`, `evaluate`, `wait_for_selector`, `text_of`, `texts_of`, `attribute`, `click`, `type_text`, `press_key`, `screenshot`, `pdf`, `set_viewport`, `set_user_agent`, `cookies`, and `set_cookie`.
- `call` and `call_page` for CDP methods without a wrapper.
- `Client` with event buffering, `wait_event`, `drain_events`, and `poll_events`.
- `MockTransport` for tests that run without a browser.

[Unreleased]: https://github.com/ohmymex/blood-cdp/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/ohmymex/blood-cdp/releases/tag/v0.1.0

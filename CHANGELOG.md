# Changelog

Notable changes to blood-cdp. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/). Before 1.0, a minor release can break the API.

## [Unreleased]

## [0.2.0] - 2026-12-30

### Added

- Network and cookie helpers in `src/network.blood`: `HttpHeader`, `NetworkResponse` (with case-insensitive `header()`), `ResponseBody` (`bytes()` and `text()` auto-decoding Base64), `DeleteCookieOptions`, `wait_response`, `drain_responses`, `wait_loading_finished` (fails fast on `Network.loadingFailed`), `response_body`, `set_extra_headers`, `block_urls`, `delete_cookie`, and `clear_cookies` (#2).
- `Client.take_event_matching` and `Client.wait_event_matching` with forwarding error parameter `fails E`, keeping non-matching events buffered (#2).
- Runtime observability, dialog, and download helpers in `src/runtime.blood`: `Dialog`, `ConsoleMessage`, `PageError`, `DownloadBehavior`, `wait_dialog`, `handle_dialog`, `drain_console`, `drain_page_errors`, and `set_download_behavior` (#3).
- Page ergonomics: `wait_for_url`, `wait_for_function`, `add_init_script`, `remove_init_script`, `hover`, `scroll_into_view`, and `select_option` (#4).
- `jopt_u64` in `src/protocol.blood` (#2).
- CI on `ubuntu-24.04` and `macos-15`, architecture diagram in the README, `CDP_NO_SANDBOX=1` support in live tests and `examples/scrape`, plus `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`, and issue/PR templates (#1).

## [0.1.0] - 2026-12-30

### Added

- `Browser.launch` starts Chrome, Chromium, Edge, or Brave with a temporary profile and connects through `DevToolsActivePort`.
- `Browser.connect` and `Browser.connect_endpoint` attach to a browser that is already running.
- Page automation: `goto`, `reload`, `evaluate`, `wait_for_selector`, `text_of`, `texts_of`, `attribute`, `click`, `type_text`, `press_key`, `screenshot`, `pdf`, `set_viewport`, `set_user_agent`, `cookies`, and `set_cookie`.
- `call` and `call_page` for CDP methods without a wrapper.
- `Client` with event buffering, `wait_event`, `drain_events`, and `poll_events`.
- `MockTransport` for tests that run without a browser.

[Unreleased]: https://github.com/ohmymex/blood-cdp/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/ohmymex/blood-cdp/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/ohmymex/blood-cdp/releases/tag/v0.1.0

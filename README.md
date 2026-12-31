<p align="center">
  <img alt="blood-cdp: Drive Chrome from Blood over one WebSocket" src="docs/assets/banner.png" width="100%">
</p>

<p align="center">
  <a href="https://github.com/ohmymex/blood-cdp/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/ohmymex/blood-cdp/actions/workflows/ci.yml/badge.svg"></a>
  <a href="https://github.com/ohmymex/blood-cdp/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/ohmymex/blood-cdp?color=b0122d&amp;label=release"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-57606a"></a>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#api">API</a> ·
  <a href="#testing-without-a-browser">Testing</a> ·
  <a href="#development">Development</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

Drive Chrome, Chromium, Edge, or Brave from [Blood](https://blood-lang.org) over the Chrome DevTools Protocol: launch a headless browser, open pages, run JavaScript, click and type with real input events, capture network responses, and save screenshots or PDFs.

Written in Blood on top of the standard `http` package's RFC 6455 WebSocket client. The package declares no FFI.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/architecture-dark.svg">
  <img alt="A Blood program calls cdp.Browser; cdp.Client sends JSON-RPC over one WebSocket to Chrome, which runs in its own process group with one session per page. Launch spawns Chrome with a temporary profile and waits for DevToolsActivePort; close reaps or kills the group and removes the profile." src="docs/assets/architecture-light.svg" width="100%">
</picture>

```blood
namespace app

pub fn main() -> u8 {
    provide { cdp.Host } {
        let launched = try cdp.Browser.launch(cdp.LaunchOptions {})
        let b = match move launched {
            .Ok(b) => b,
            .Err(e) => {
                std.sys.Stdio.eprintln(e.describe())
                return 1u8
            }
        }
        let res = try run(mut b)
        let closed = try cdp.Browser.close(move b)
        if res.is_err() || closed.is_err() { 1u8 } else { 0u8 }
    }
}

fn run(mut b: cdp.Browser) needs {
    std.sys.Net, std.sys.Poll, std.sys.Clock, std.sys.Random, std.sys.Fs, std.sys.Stdio,
} fails { cdp.Error } {
    let page = b.new_page()?
    let _ = b.goto(page, "https://example.com/")?
    std.sys.Stdio.eprintln("title: ${b.title(page)?}")
    let _ = b.save_screenshot(page, "example.png", cdp.ScreenshotOptions { full_page: true })?
}
```

`Browser` is linear: the compiler rejects code paths that forget `Browser.close`, which shuts the browser down (killing its process group if it has not exited within 5 seconds) and deletes the temporary profile.

## Install

Requires Blood `0.0.26` and a Chromium-based browser.

```sh
blood pkg add github:ohmymex/blood-cdp@v0.3.0 --name cdp
```

`--name cdp` is required because Blood derives the package name from the repository name, and `blood-cdp` is not a valid package name.

`blood pkg add` prints the `Grant` lines your manifest needs for `cdp`'s transitive `http` dependencies. Paste them into `package.blood` (or `workspace.blood`), then run `blood pkg lock`.

Browser lookup order: `LaunchOptions.executable`, then `$CDP_CHROME`, `$CHROME_PATH`, `$CHROME_BIN`, then the standard macOS and Linux install paths, then `google-chrome`, `chromium`, `microsoft-edge` and similar names on `PATH`.

## API

Provide `cdp.Host` (std host layers plus DNS lookup) once at your program root or in a test.

| Call | What it does |
|---|---|
| `Browser.launch(LaunchOptions)` | Starts a browser with `--remote-debugging-port=0` and a private profile, reads `DevToolsActivePort`, connects |
| `Browser.connect_endpoint("127.0.0.1:9222")` | Attaches to a browser you started yourself; `close` leaves it running |
| `Browser.connect(ws_url, DialOptions)` | Attaches to a known `ws://.../devtools/browser/<id>` URL |
| `b.new_page()` / `b.close_page(page)` | Creates a tab and attaches a flat session with `Page` and `Runtime` enabled |
| `b.create_context()` / `b.new_page_in(ctx)` / `b.dispose_context(ctx)` | Isolated incognito browser contexts (separate cookies, storage, and cache) in one browser |
| `b.goto(page, url)` / `b.goto_with(page, url, NavigateOptions)` | Navigates and waits for `load`, `DOMContentLoaded`, or nothing |
| `b.reload(page)` | Reloads and waits for `load` |
| `b.evaluate(page, js)` | Runs JavaScript (awaiting promises) and returns the value as JSON text |
| `b.evaluate_str` / `evaluate_bool` / `evaluate_f64` | Same, decoded |
| `b.title` / `b.url` / `b.content` | Document title, current URL, rendered HTML |
| `b.wait_for_selector(page, css, timeout_ms)` | Polls inside the page until the selector matches |
| `b.wait_for_url(page, substr, timeout_ms)` / `b.wait_for_function(page, js, timeout_ms)` | Polls `location.href` or a JS expression (sync or async) inside the page |
| `b.add_init_script(page, js)` / `b.remove_init_script(page, id)` | Runs JavaScript on every new document before page scripts |
| `b.text_of` / `b.texts_of` / `b.attribute` | Reads `innerText` or an attribute |
| `b.click(page, css)` / `b.hover(page, css)` / `b.scroll_into_view(page, css)` | Scrolls the element into view and sends trusted mouse events |
| `b.type_text(page, css, text)` / `b.press_key(page, "Enter")` / `b.select_option(page, css, value)` | Focuses and inserts text; sends key down and up; selects `<option>` with `input`/`change` events |
| `b.set_input_files(page, css, paths)` | Sets files on `<input type="file">`, or clears the selection when given `[]` |
| `b.screenshot` / `b.save_screenshot` | PNG, JPEG, or WebP; `full_page: true` clips to the full content size |
| `b.pdf` / `b.save_pdf` | `Page.printToPDF` (headless only) |
| `b.set_viewport` / `b.set_user_agent` | Device metrics and user agent overrides |
| `b.enable_network` / `b.wait_response` / `b.wait_loading_finished` / `b.response_body` | Captures `Network.responseReceived`, waits for completion, and decodes text or Base64 bodies |
| `b.enable_fetch` / `b.wait_paused_request` / `b.continue_request` / `b.fulfill_request` / `b.fail_request` | Intercepts, overrides, mocks (Base64 body), or aborts requests via `Fetch` |
| `b.drain_responses` / `b.set_extra_headers` / `b.block_urls` | Drains buffered responses, sends extra headers, and blocks URL wildcard patterns |
| `b.cookies` / `b.set_cookie` / `b.delete_cookie` / `b.clear_cookies` | Cookie inspection, creation, deletion, and clearing |
| `b.wait_dialog` / `b.handle_dialog` | Handles `alert`, `confirm`, `prompt`, and `beforeunload` dialogs |
| `b.drain_console` / `b.drain_page_errors` / `b.set_download_behavior` | Collects `console` calls and uncaught JS errors; configures download behavior |
| `b.call(method, params_json)` / `b.call_page(page, method, params_json)` | Any CDP method not wrapped above |

Lower level, `b.client` is a `cdp.Client`:

- `call` / `call_with_timeout` send one command and return the raw `result` JSON.
- Every event that arrives while waiting is buffered (default cap 4,096, oldest dropped first; `dropped_events` counts them).
- `wait_event(method, session, timeout_ms)`, `wait_event_matching`, `take_event`, `take_event_matching`, `drain_events`, and `poll_events` read that buffer. Use them to collect `Network.*` traffic after `b.enable_network(page)` or console output from `Runtime.consoleAPICalled`.

Errors are one enum, `cdp.Error`: `Protocol` carries the CDP method, code, and message; `JsException` carries the thrown text; `Timeout` names what it waited for. `e.describe()` renders any of them as one line.

## Testing without a browser

`MockTransport` records every outgoing frame and answers from rules, so tests run offline and deterministically:

```blood
fn check_title(mut b: cdp.Browser) needs {
    std.sys.Net, std.sys.Poll, std.sys.Clock, std.sys.Random,
} fails { cdp.Error } {
    let page = b.new_page()?
    assert b.title(page)? == "Hi"
    assert b.client.sent_frames().len() == 5u64
}

test "title" {
    provide { std.sys.Host } {
        let m = cdp.MockTransport.new()
        m.on_method("Target.createTarget", "{\"targetId\":\"T1\"}")
        m.on_method("Target.attachToTarget", "{\"sessionId\":\"S1\"}")
        m.on_method("Page.enable", "{}")
        m.on_method("Runtime.enable", "{}")
        m.on_method("Runtime.evaluate", "{\"result\":{\"type\":\"string\",\"value\":\"Hi\"}}")
        let b = cdp.Browser.attach(cdp.Client.mock(move m))
        let res = try check_title(mut b)
        let closed = try cdp.Browser.close(move b)
        assert res.is_ok() && closed.is_ok()
    }
}
```

The test body lives in its own function because `b` is linear: writing `b.new_page()?` directly in the test is refused, since an early return would leak the browser.

Also available: `on_method_once`, `on_method_error`, `on_method_with_event` (for example `Page.navigate` followed by `Page.loadEventFired`), and `push_incoming` for raw frames.

## Development

```sh
blood check && blood lint && blood test     # 50 tests; 42 run offline
CDP_LIVE=1 blood test                       # also runs the 7 tests that launch a real browser
CDP_ENDPOINT=127.0.0.1:9222 blood test src/live_tests.blood -k connect_endpoint
blood build cdp_scrape.main -o ./examples/scrape/demo
./examples/scrape/demo https://example.com/ shot.png
```

On Linux hosts where Chrome's sandbox cannot start (Ubuntu 24.04 CI runners, many containers), add `CDP_NO_SANDBOX=1` to the live run and the example. CI runs these steps on `ubuntu-24.04` and `macos-15`; see [CONTRIBUTING.md](CONTRIBUTING.md).

`examples/scrape` is a separate workspace member, so the library package has no `main`. The diagram above comes from `docs/assets/architecture.py`.

## Design notes

- One WebSocket per browser. Pages use flat sessions (`Target.attachToTarget` with `flatten: true`), so page commands carry a `sessionId` instead of opening a socket per tab.
- Launch waits for `DevToolsActivePort` in the profile directory instead of parsing stderr. Between polls it waits 50 ms on the child process itself, so a browser that crashes on startup fails at the next poll rather than at the timeout.
- The browser runs in its own process group. `close` sends `Browser.close`, waits up to 5 seconds, then kills the group, and tries profile removal up to 5 times.
- `goto` drops buffered lifecycle events for the page before navigating, so a stale `load` event from an earlier page cannot end the wait early.
- `wait_for_selector` polls with `setTimeout` inside the page, so the library needs no host sleep or task runtime.

## Using with blood-browser

You can also attach `blood-cdp` to [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser) instead of Chromium:

```sh
blood-browser serve --cdp --host 127.0.0.1 --port 9222
```

Then connect with `Browser.connect_endpoint("127.0.0.1:9222")`. Checked against `blood-browser 0.1.14` across 21 basic calls (`version`, `new_page`, `goto`, `title`, `wait_for_selector`, `type_text`, `click`, `text_of`, `screenshot`, `pdf`, `set_viewport`, `set_cookie`, `enable_network`, `set_extra_headers`, `add_init_script`/`remove_init_script`, `create_context`/`dispose_context`, `enable_fetch`/`disable_fetch`, `close_page`). `set_input_files`, `wait_dialog`, `Fetch.fulfillRequest`, and full HTTP traffic on `blood-browser` were not exercised in that probe.

## Limitations

- Chromium-based browsers and CDP-compatible servers only. Firefox's WebDriver BiDi is a different protocol.
- No helpers yet for `RemoteObject` element handles or cross-origin iframe sessions; use `b.call_page` for those.
- Run locally on macOS (arm64) with Chrome 159. CI is set up for `ubuntu-24.04` (x86-64) and `macos-15`. Windows is untested.
- Blood's TLS stack is pre-alpha and unaudited. Local `ws://127.0.0.1` connections from `launch` do not use it; `wss://` endpoints and `connect_endpoint` over `https://` do.

## License

MIT. See [SECURITY.md](SECURITY.md) for how to report vulnerabilities and [CHANGELOG.md](CHANGELOG.md) for release notes.

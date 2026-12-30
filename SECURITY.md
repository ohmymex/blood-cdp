# Security policy

## Supported versions

Only the latest release gets fixes while the project is below 1.0.

## Reporting a vulnerability

Report it privately with the "Report a vulnerability" button under this repository's Security tab, not in a public issue. Include the blood-cdp version, the Blood version, the browser and its version, and the steps or code that trigger the problem.

## What to know before you deploy

- A browser controlled through this library has full access to the pages it opens and to the profile it uses. Treat every page as untrusted input, and do not point `user_data_dir` at a profile with logged-in sessions you need to protect.
- `LaunchOptions.no_sandbox` turns off Chrome's sandbox. Use it only inside a container or VM you control.
- `DialOptions` allows cleartext `ws://` and private addresses by default so `launch` can reach `127.0.0.1`. Anyone who can reach a DevTools port can control that browser, so never expose `--remote-debugging-port` beyond the machine, and use `wss://` for remote endpoints.
- `wss://` and `https://` connections use Blood's TLS stack, which its authors mark as pre-alpha and unaudited.

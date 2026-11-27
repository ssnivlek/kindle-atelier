# Private networking and optional dashboard

**English** · [Português (Brasil)](../NETWORK-AND-PANEL.md) · [Home](../../README.md)


## One Tailscale identity per reader

Follow the [KUAL extension's instructions](https://github.com/mitanshu7/tailscale_kual) and verify the binary runs on the actual kernel/ABI. The Go version used for compilation may raise the minimum kernel requirement. Copying a ZIP is not compatibility proof.

Each Kindle needs its own enrollment and state. Never copy authenticated state between readers. If using a temporary computer daemon for preparation, stop it before moving state to that device: two daemons must not operate with the same identity.

Grant only necessary access through tailnet rules. Do not expose SSH or the panel directly to the public Internet. Keep credentials outside the repository with restrictive file permissions. Test after USB removal and suspend. A manual KUAL connection shortcut is not a promise of boot-time reconnection.

## E-ink dashboard architecture

Optional and independent from reading. The reference uses a private backend to obtain real states and render e-ink pages; the reader receives images and sends authenticated actions.

To reproduce the architecture:

1. Use your own server and authorized automation integration. Keep credentials server-side when possible.
2. Create an independent client identity for each reader.
3. Separate page selection, timers and telemetry per reader. A global shared page variable must not make one reader navigate the other.
4. Restrict exposure to the private network; authenticate rendering and action requests.
5. Render 24-hour time, configured location, temperature, current weather and forecast cards. Never put a real location or private URL in public examples.
6. Equipment controls are optional and must use your authorized API without unnecessary secrets on the reader.

This repository documents the architecture; **it does not ship the private backend, equipment map, real endpoints or tokens**. This is not an official TRMNL client.

## Current weather is not a forecast

Check current conditions and forecast results separately. Modern integrations may fetch forecasts through a distinct action/API rather than an old entity attribute. Read the documentation for the installed integration.

Do not cache a failed request as an empty forecast for a long period. Use short error TTLs and longer successful-result TTLs. Mark old data as stale. Refresh must fetch again, not merely display an old image. Never pass simulated values off as live telemetry.

## SimpleUI Tools: Wi-Fi and airplane mode

The reference adds a native **Tools → page 2** entry for **Network: Wi-Fi and airplane mode**, with network selection, airplane mode and private reconnect. A direct reconnect shortcut also exists. These are local adaptations; this repository does not install them automatically.

Without AI, first use the network menu available in your KOReader release. If the desired shortcut is missing, consult that release's source/documentation and register a Tools plugin using the native network manager. Do not replace the native keyboard/password storage with custom scripts.

The KOReader 2026.07.1 reference behavior is:

- Wi-Fi on: request the native network chooser, forcing an explicit scan when opened by the user.
- Wi-Fi off: enable it and then show network selection.
- Protected network: use the masked password field and native keyboard. Cancel must not save or switch the network.
- Airplane mode: ask for confirmation before disabling Wi-Fi, since remote access will drop.

### Why did only the current network appear?

The Kindle backend could take a fast path and return only the connected profile when its state was `CONNECTED`. For explicit network selection, an optional forced-scan argument was passed through `kindleScanThenGetResults` and `kindleGetScanList`, respected by `NetworkMgr:getNetworkList()`. Normal automatic reconnection behavior was preserved.

Do not apply a line-number diff to a different release. Inspect the installed functions, use a minimal source-checked patch and verify an unsaved network appears. Open and cancel the native keyboard without switching the active connection merely to test it.

### Reconnect must probe more than local state

Local `Running` state or an assigned address can remain cached while a peer is unreachable. The shortcut must perform a bounded live probe to a user-configured local destination before reporting connected.

Recommended flow:

1. Check Wi-Fi without blocking the interface.
2. Reuse **this reader's** authenticated state; start a daemon only if absent.
3. Request connection with a timeout and run a real peer probe.
4. Report success only on a positive response; otherwise show an error and allow retry.

Do not kill a healthy daemon, copy another reader's state, reset authentication or publish the real destination/secret arguments. Run slow work asynchronously. An additional SSH authentication check differs from network connectivity: complete the service's normal check when required, without bypassing it.

Minimum logic tests: cached state without a responding peer must fail; a missing local destination must fail; a responding peer must succeed. Simulations do not replace opening the real button. An already-connected test does not prove recovery from offline.

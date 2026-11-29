# Changelog

## Unreleased

- Name both supported monitors in the package description.

## 0.4.0 — 2026-11-29

- Add the MSI MPG 322URX QD-OLED profile (HID model `126`, UART `21`, firmware `24`).
- Select the device profile automatically from the HID report descriptor.
- Make feature catalogs per profile; `get`/`set` report features that the detected model does not support.
- Add 322URX features: game and pro mode presets, EOTF Boost HDR mode, Smart Crosshair, refresh-rate overlay, alarm clock, PiP size and position, Info On Screen, RGB LED, power button action, and Navi key assignments.
- Add an optional Qt desktop GUI (`msi-monitor-gui`, extra `gui`) with tooltips and German, English, and Spanish translations.
- Omit black equalizer, response time, HDCR, and HDMI mode on the 322URX; they do not answer on firmware 24.
- Fix `--device` on Linux: a device path given on the command line crashed with an `AttributeError`.
- With no monitor controller connected, report a model-specific feature as unavailable on its own model instead of "not supported" on the MPG 341C.
- Discover HID controllers once per command; profile detection hands them to the controller.

## 0.3.1 — 2026-10-12

- Fix Linux input switching: pass the DDC input value to `ddcutil` in hex (`0x10`). A bare `10` reads as decimal 0x0a, which the monitor ignores, so every Linux input change failed verification.

## 0.3.0 — 2026-07-21

- Switch macOS input control to the verified MSI HID `00500` command.
- Remove the BetterDisplay runtime dependency and macOS DDC selectors.
- Keep Linux input control on `ddcutil` so it can restore input after USB KVM routing moves.

## 0.2.1 — 2026-07-21

- Poll DDC input read-back for up to five seconds so delayed source changes verify reliably.

## 0.2.0 — 2026-07-21

- Add native macOS HID discovery and I/O through IOKit identity data and HIDAPI.
- Add guarded macOS DDC input control through BetterDisplay CLI integration.
- Add macOS device selectors, packaging metadata, tests, and CI coverage.
- Preserve exact report-descriptor, model, UART, ambiguity, and read-back safety checks on both platforms.

## 0.1.0 — 2026-07-20

- Add guarded control for 36 writable monitor settings.
- Add read-only status and telemetry for 44 total features.
- Add DDC/CI input selection that remains available when USB KVM routing moves away.
- Verify the HID report descriptor, MSI model ID, and UART version before HID operations.
- Add explicit disconnect and OLED-panel safety acknowledgements.
- Add serial, `hidraw`, and DDC-bus device selectors.
- Add versioned JSON output, udev active-seat access, and hardware-free protocol tests.

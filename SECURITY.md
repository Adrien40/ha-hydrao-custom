# Security Policy

## Supported versions

Only the latest release receives fixes.

## Scope

This integration runs 100% locally inside Home Assistant and communicates directly with Hydrao smart shower devices over Bluetooth Low Energy (BLE). It makes no cloud or outbound HTTP requests. Configuration lives in Home Assistant's config entry storage and cumulative totals in `.storage`; the Bluetooth address, device name, and serial number are redacted from downloadable diagnostics.

## Reporting a vulnerability

Please do not open a public issue for a security problem.

Use GitHub's private reporting instead: go to the **Security** tab of this repository and click **Report a vulnerability**
(direct link: <https://github.com/Adrien40/ha-hydrao-custom/security/advisories/new>).

Include the integration version, the Home Assistant version, and steps to reproduce. You will get an answer as soon as possible, and the fix will be credited to you if you wish.

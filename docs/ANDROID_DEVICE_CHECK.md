# Identify and prepare the Galaxy S22 Ultra

Known project target: Galaxy S22 Ultra with 12 GB RAM. The processor variant is not yet confirmed.

## Identify the chipset

1. Open **Settings → About phone → Model number**.
2. Record the full model number, but do not post serial numbers or IMEI.
3. Optionally install a trusted device-information app and check SoC name.
4. Connect the phone to the PC and run:

```powershell
adb devices
adb shell getprop ro.product.model
adb shell getprop ro.board.platform
adb shell getprop ro.build.version.release
adb shell getprop ro.build.version.sdk
```

The platform property can help identify the SoC family, but verify it against the full model number and a reputable device specification.

## Enable USB debugging

1. Settings → About phone → Software information.
2. Tap Build number seven times.
3. Open Developer options.
4. Enable USB debugging.
5. Connect by USB and accept the RSA authorization dialog.
6. Run `adb devices`; the device should show as `device`, not `unauthorized`.

## Deployment cautions

- Keep a CPU baseline first.
- Do not assume Snapdragon and Exynos use the same accelerator delegate.
- NPU access is not automatic: vendor SDK, driver, delegate, supported operators and model conversion all matter.
- Measure sustained performance as well as a single inference. Thermal throttling can change results.
- Test with the phone disconnected from the internet to verify local-only operation.

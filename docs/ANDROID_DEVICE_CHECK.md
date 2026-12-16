# Galaxy S22 Ultra device check

Known: Galaxy S22 Ultra, 12 GB RAM. Processor variant not yet identified.

## Identify device
1. Settings → About phone → Model number. Record model number only; never share IMEI/serial.
2. With USB debugging enabled, run:

```powershell
adb devices
adb shell getprop ro.product.model
adb shell getprop ro.board.platform
adb shell getprop ro.build.version.release
adb shell getprop ro.build.version.sdk
```

Verify against the model number and a reputable specification.

## Enable debugging
Settings → About phone → Software information → tap Build number seven times. In Developer options enable USB debugging. Connect phone and accept the RSA prompt. `adb devices` should show state `device`.

## Deployment cautions
- Snapdragon 8 Gen 1 and Exynos 2200 may require different acceleration paths.
- NPU access requires compatible SDK, driver, delegate, operator support and model conversion.
- Establish CPU correctness first.
- Test sustained inference for thermal throttling and memory pressure.
- Use airplane mode to verify local-only operation.

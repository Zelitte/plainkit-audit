# plainkit. audit

Offline Android app that shows which known trackers and ad libraries your installed apps contain, and what permissions they have, in plain language.

**No INTERNET permission. No ads. No account. No tracking.** Everything runs on your device.

[Google Play](https://play.google.com/store/apps/details?id=app.plainkit.audit) · [Download APK](https://github.com/Zelitte/plainkit-audit/releases/latest/download/app-release.apk) · [plainkit.app/audit](https://plainkit.app/audit)

---

## What it does

- Scans the apps installed on your phone for known tracker and ad library signatures
- Explains each permission in plain language instead of raw system constants
- Shows what changed after an app update: new trackers, new permissions
- Phone check: looks for signs of spying or tampering, such as abused accessibility access, apps posing as system apps, apps signed with public or test keys, added CA certificates, wireless debugging left on, and apps allowed to change protected settings. It can't prove a phone is hacked or clean.
- PDF report and CSV export, saved to a file you choose
- Security tips: advice on things the app can't check by itself, one new tip with each update
- What's new: after an update, a robot explains the changes in a speech bubble (also in Settings)
- Who holds the keys: shows which app is the default for the browser, SMS, phone, keyboard, home screen and assistant, with its install source
- APK check before install: pick an .apk (or send it via Open with / Share) and see who signed it, what it will ask for and which tracking libraries are in its code. Not an antivirus, nothing is sent
- Works fully offline. Nothing leaves your device.

## Why trust it

The app has no `INTERNET` permission, so it cannot send anything anywhere, even if it wanted to. You don't have to take our word for it:

- Check the permissions in [`AndroidManifest.xml`](app/src/main/AndroidManifest.xml)
- Check the app info screen on your phone after installing
- Compare the SHA-256 hash of the APK with the one published on [plainkit.app/audit](https://plainkit.app/audit)

## Limitations

To be honest about what this app can and can't do:

- It detects **known** signatures. Unknown or obfuscated trackers may not be found.
- It shows what an app **contains**, not what it actually does at runtime. A tracker library in the code is not proof that data is being sent.
- It does not monitor network traffic.
- Tracker signatures are updated with new app versions. There is no online update, because the app has no internet access.

## Languages

7 languages, selectable on first launch.

## Build from source

Requirements: Android Studio, JDK 17

```
git clone https://github.com/Zelitte/plainkit-audit.git
cd plainkit-audit
./gradlew assembleRelease
```

Stack: Kotlin, Jetpack Compose.

## Bugs and suggestions

Please use [GitHub Issues](https://github.com/Zelitte/plainkit-audit/issues) rather than store reviews. That way the problem can actually be fixed.

## License

[GPL-3.0](LICENSE)

---

Part of **plainkit.**, free browser tools at [plainkit.app](https://plainkit.app). No ads, no signup, no tracking.
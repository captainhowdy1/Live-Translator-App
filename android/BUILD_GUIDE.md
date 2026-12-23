# Easy Dispatch Translator builds

Open the android directory in Android Studio with JDK 17 or 21 and SDK 35. From this directory run:

```sh
python check_privacy.py
gradle assembleDebug assembleRelease
```

Use Gradle 8.11.1. The Python checks inspect source and XML. Verify live speech on hardware before using it for work.

## Installation and updates

Preview uses com.puente.translator.preview and can coexist with the old app. Debug keys can change across hosted builds. Release retains com.puente.translator and must be signed separately. Never distribute app-release-unsigned.apk as an installer.

Compare the SHA-256 signer digest of the existing APK and replacement with Android SDK Build Tools:

```sh
adb shell pm path com.puente.translator
# Pull the returned base.apk path, without the package: prefix.
adb pull DEVICE_PATH existing.apk
apksigner verify --print-certs existing.apk
apksigner verify --print-certs EasyDispatch.apk
```

If certificates differ, keep the installed app and use Preview while planning migration. An in-place update needs the original signing identity. Keep an encrypted, recoverable backup of the release key and password outside Git.

## GitHub Actions

Push builds produce EasyDispatch-Preview. For a signed release, configure repository Actions secrets ANDROID_KEYSTORE_BASE64 (base64 of the keystore), KEYSTORE_PASSWORD, KEY_ALIAS and KEY_PASSWORD. Use the same key as the locally signed release. Never commit them. Run Build APK manually on main. The signing step requires all four secrets, verifies the result and uploads EasyDispatch-Release. Compare the printed certificate with your trusted local certificate.

## Device checks

Test both languages in airplane mode after model setup. Deny microphone permission and confirm no speech starts. Try a missing voice and verify that no remote fallback occurs. End a session, reopen and verify replay and transcript are empty. Enable the optional lock, background the app, cancel unlock, then reopen and authenticate. Confirm that the app stays inaccessible on cancellation.

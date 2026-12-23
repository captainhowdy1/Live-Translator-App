# Easy Dispatch Translator

An account-free Android interpreter for two people taking turns. Select two languages (English and Spanish by default), allow microphone access and tap **Start translating**. For a Teams call, use your computer speakers and place the phone nearby. Keep the app visible. It does not control Teams, access your work account or capture the call directly.

## Before a call

1. On Wi-Fi, install offline recognition and text-to-speech voices for both languages in Android settings. Start a practice session to download ML Kit translation models.
2. Leave **Offline speech only** checked. Android 12 or later and an on-device recognizer are required. If unavailable, check installed languages. The app does not switch to cloud recognition automatically.
3. Test both directions in airplane mode with Wi-Fi off. Use the language buttons if the expected speaker changes. Language identification works on recognized text within the selected pair.
4. Confirm employer approval and tell the other party before using the translator. Verify critical rates, addresses and identifiers separately.

## Privacy

Translation runs locally after model preparation. Offline speech requests Android's on-device recognizer and voices reported as installed and local. This setting does not block network access for model downloads or independently audit system services. Turning it off allows your speech services to process audio or text online. It resets when the app stops.

The app does not write conversations to its own files or logs. Ending a session or leaving the app clears the displayed transcript and replay reference. This is not a guarantee of secure memory erasure or third-party retention. Android screen capture protection is enabled. Optional unlock on Android 11+ uses device biometrics or the screen credential. Only the lock preference is stored by the app.

See [build and signing instructions](android/BUILD_GUIDE.md). The original HTML prototype requires a host providing Claude access. The Android privacy controls do not apply to it.

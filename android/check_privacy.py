"""Static regression checks for the native app, independent of an Android device."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

src = Path(__file__).parent / "app/src/main"
main = (src / "java/com/puente/translator/MainActivity.kt").read_text(encoding="utf-8")
for path in src.rglob("*.kt"):
    code = path.read_text(encoding="utf-8")
    if re.search(r"\b(Log\s*\.|Timber\s*\.|println\s*\(|printStackTrace\s*\(|System\.(out|err))", code):
        raise SystemExit(f"Review logging in {path.name} before shipping")

android = "{http://schemas.android.com/apk/res/android}"
layout = ET.parse(src / "res/layout/activity_main.xml")
box = next(v for v in layout.iter() if v.get(android + "id") == "@+id/offline")
assert box.get(android + "checked") == "true"
assert box.get(android + "saveEnabled") == "false"
assert "if (!offline) SpeechRecognizer.createSpeechRecognizer(this)" in main
assert "createOnDeviceSpeechRecognizer" in main
assert "!offline || !v.isNetworkConnectionRequired" in main
end = main.split("private fun endSession(", 1)[1].split("private fun", 1)[0]
for required in ("lastSpoken = null", 'lastPartial = ""', 'partialText.text = ""', "transcript.removeViewAt", "destroyRecognizer()", "stopSpeaking()"):
    assert required in end, required
assert 'signingConfigs.getByName("debug")' not in (src.parents[1] / "build.gradle.kts").read_text()
print("Privacy regression checks passed")

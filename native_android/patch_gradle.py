import os
import re

app_gradle = "android/app/build.gradle"
app_gradle_kts = "android/app/build.gradle.kts"

if os.path.exists(app_gradle):
    with open(app_gradle, "r", encoding="utf-8") as f:
        content = f.read()
    content = re.sub(r"minSdk\s*=\s*\d+", "minSdk = 29", content)
    content = re.sub(r"minSdkVersion\s+\d+", "minSdkVersion 29", content)
    content = re.sub(r"targetSdk\s*=\s*\d+", "targetSdk = 34", content)
    content = re.sub(r"targetSdkVersion\s+\d+", "targetSdkVersion 34", content)
    if "org.jetbrains.kotlinx:kotlinx-coroutines-android" not in content:
        content += '\ndependencies {\n    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.8.1")\n}\n'
    with open(app_gradle, "w", encoding="utf-8") as f:
        f.write(content)

elif os.path.exists(app_gradle_kts):
    with open(app_gradle_kts, "r", encoding="utf-8") as f:
        content = f.read()
    content = re.sub(r"minSdk\s*=\s*\d+", "minSdk = 29", content)
    content = re.sub(r"targetSdk\s*=\s*\d+", "targetSdk = 34", content)
    if "org.jetbrains.kotlinx:kotlinx-coroutines-android" not in content:
        content += '\ndependencies {\n    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-android:1.8.1")\n}\n'
    with open(app_gradle_kts, "w", encoding="utf-8") as f:
        f.write(content)

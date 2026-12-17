# Pixel APK

Pixel APK допомагає Codex і Claude створювати Android-застосунки на Kotlin і Jetpack Compose. Спільний модуль Family містить навігацію, елементи керування, теми й анімації у стилі Pixel. Design Lab показує, як ці компоненти працюють разом. Це незалежний проєкт.

## Початок роботи

Завантаж ZIP навички та SHA256SUMS зі [сторінки релізів](https://github.com/DKurocl/pixel-apk/releases/latest). Перевір контрольну суму ZIP, розпакуй його і поклади папку `pixel-apk` у `.agents/skills/` для Codex або в `.claude/skills/` для Claude Code. У клоні цього репозиторію обидві копії вже на місці.

Щоб створити перший проєкт із кореня клону, виконай:

```sh
python .agents/skills/pixel-apk/scripts/new_app.py --root ../my-tools --name counter --title Counter --package org.example.counter
```

Генератор створить застосунок у `../my-tools/apps/timer`, додасть спільний модуль Family та Gradle wrapper. Підписування релізу потребує власного Android keystore.

З каталогу згенерованого проєкту перевір синхронізацію компонентів і збери debug APK:

```sh
python .agents/skills/pixel-apk/scripts/check_family.py .
python .agents/skills/pixel-apk/scripts/check_design.py . --release
./gradlew :apps:counter:assembleDebug
```

У Windows заміни `./gradlew` на `.\gradlew.bat`. Потрібні JDK і Android SDK з версіями, вказаними у [посібнику зі збірки](.agents/skills/pixel-apk/references/build.md). APK з’явиться в `apps/timer/build/outputs/apk/debug/`.

## Спільні значки й Gemini Nano

[Каталог контурів](.agents/skills/pixel-apk/references/icons.md) задає однаковий градієнт і силует для звичайної й тематичної версій кожного значка. Параметр `--mark` обирає контур. Для застосунків зі зведенням є [спільні компоненти](.agents/skills/pixel-apk/references/nano.md). Параметр `--nano` додає клієнт ML Kit. Власник окремо вмикає його в налаштуваннях. Застосунок сам обчислює факти й визначає допустимі теми.

## Що подивитися

| Матеріал | Для чого |
| --- | --- |
| [Design Lab](.agents/skills/pixel-apk/examples/design-lab) | Екрани, переходи та стани компонентів у Compose |
| [Посібник зі стилю](.agents/skills/pixel-apk/references/family-style.md) | Вибір компонентів, руху і кольорів для нового екрана |
| [Навичка](.agents/skills/pixel-apk/SKILL.md) | Робота агента від специфікації до APK |
| [Перевірки продуктивності](docs/performance) | Виміри на емуляторі, бюджет розміру та відомі прогалини |
| [GitHub Actions](https://github.com/DKurocl/pixel-apk/actions) | Збірки, галерея, профілі ART та результати тестів |

Для змін у навичці редагуй `.agents/skills/pixel-apk` і синхронізуй `.claude/skills/pixel-apk`. CI перевіряє їхню тотожність. Для порівнянь із фізичним пристроєм публікуй виміри та схеми. Зберігай вихідні записи, скриншоти й ключі підпису за межами репозиторію.

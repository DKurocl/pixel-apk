# pixel-apk

Скіл для Claude і Codex: приватні Android-апки для Pixel 10 Pro XL (Android 17). Одна апка на одну задачу, Kotlin і Compose з Material 3 Expressive, спільний ключ власника, доставка через GitHub Releases і Obtainium.

Сам скіл лежить у двох однакових копіях:

| Папка | Хто читає |
|---|---|
| `.agents/skills/pixel-apk` | Codex (основна копія) |
| `.claude/skills/pixel-apk` | Claude Code |

`CLAUDE.md` і `AGENTS.md` вказують на скіл, тож у цьому репозиторії обидва агенти знаходять його самі.

## Як підключити

**Claude Code у хмарі (claude.ai/code).** Під час старту сесії вибери репозиторій `pixel-apk`, можна разом з репозиторієм апки. Скіл підвантажується автоматично.

**Claude Code на ПК (Windows).** Один раз:

```powershell
git clone https://github.com/DKurocl/pixel-apk
Copy-Item -Recurse pixel-apk\.claude\skills\pixel-apk $env:USERPROFILE\.claude\skills\
```

Після цього скіл доступний у всіх проєктах. Щоб оновити, зроби `git pull` і скопіюй папку ще раз.

**Codex.** Відкрий цей репозиторій або скопіюй `.agents/skills/pixel-apk` у `.agents/skills/` свого репозиторію.

## Що всередині

- `SKILL.md`: порядок роботи від перевірки середовища до підписаного APK.
- `references/`: збірка й доставка (`build.md`), дизайн (`design.md`), системні API (`system-apis.md`), перевірки перед релізом (`quality.md`).
- `scripts/`: перевірка середовища й версій, створення нової апки в монорепо, локальний підпис.
- `assets/template-monorepo/`: шаблон монорепо з однією апкою.
- `examples/quickfocus/`: приклад апки (таймер фокусу з плиткою і віджетом), ще не зібраний.

## Оновлення скіла

Змінюй основну копію в `.agents/skills/pixel-apk`, потім повтори зміну в `.claude/skills/pixel-apk`. Перевірка в CI (`.github/workflows/check.yml`) падає, якщо копії розійшлися.

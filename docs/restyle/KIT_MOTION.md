# Рух і завантаження в Pixel APK

Робоча гілка `restyle/kit-motion`. Перевіряли спільний модуль `:family`, навичку і згенеровані зразки counter та Design Lab. Дані нижче стосуються CI та записів, перелічених біля відповідного твердження.

## Перевірено

Частина 1: [47665433995](https://github.com/DKurocl/pixel-apk/actions/runs/47665433995) і [47665434002](https://github.com/DKurocl/pixel-apk/actions/runs/47665434002). Частина 2: [47666151449](https://github.com/DKurocl/pixel-apk/actions/runs/47666151449) і [47666151448](https://github.com/DKurocl/pixel-apk/actions/runs/47666151448). Контроль після додавання публічних джерел: [47677082412](https://github.com/DKurocl/pixel-apk/actions/runs/47677082412) і [47677082446](https://github.com/DKurocl/pixel-apk/actions/runs/47677082446). Частина 3 із повною реалізацією: [47677625685](https://github.com/DKurocl/pixel-apk/actions/runs/47677625685) і [47677625647](https://github.com/DKurocl/pixel-apk/actions/runs/47677625647).

На коміті `664466a` завдання Scaffold тривало 484 с. Час у звіті Gradle для всього набору :family становив 38.926s. Три додані класи разом зайняли 35.465 с при бюджеті 60 с. Архів займає 19336144 байтів. Містить 17 фільмів і 586 нумерованих кадрів, 50 PNG Design Lab та 32 PNG counter. Ці числа виміряні на CI. [Галерея і фільми](https://github.com/DKurocl/pixel-apk/actions/runs/47677625647/artifacts/15999926754).

Дев’ять регресійних тестів LoadHost перевіряють початковий стан, кеш, час очікування, видимість, помилки та координати. Тимчасова тестова реалізація порушувала кожну умову. У CI записано дев’ять очікуваних відмов, при цьому робоча реалізація пройшла ті самі перевірки. Тестовий варіант видалено в `25dd42c`. [47666664065](https://github.com/DKurocl/pixel-apk/actions/runs/47666664065).

## Лише на папері

Збіг із закритими застосунками Google потребує запису Pixel. Числа нижче для AOSP і Material є публічними контрактами або розрахунками за ними. У фільмі kit після повного жесту Back scale .90, X 10 dp, alpha 1.00. Для Shell у цій геометрії розраховано .85, 19 dp, 1.00. Різниця із дизайн-настановою про згасання до порога 35% лишається питанням. Таблиці обох жестів наведені покадрово. [Журнал порівнянь](kit-motion/LOG.md#frame-differences-14b). [47676839496](https://github.com/DKurocl/pixel-apk/actions/runs/47676839496).

## Не вдалося

Підключений до Compose effectContext годинник не отримав жодного запиту кадру. Кроки 8 мс просували віртуальний час, рендер лишився на сітці 16 мс. Перевірити на ньому старт анімації як на дисплеї 120 Гц не вдалося. Окремий необов’язковий PixelCopy-прогін пропущено. Фізичних вимірів FrameTimeline, затримки дотику чи вібрації в цьому етапі не було. [47675614021](https://github.com/DKurocl/pixel-apk/actions/runs/47675614021).

## Зміни та фактичні знахідки

| Ділянка | Що змінилося або виявлено |
| --- | --- |
| PageHost | При commit попередня версія повторно показувала дочірню сторінку на один кадр, що фіксував R6 на 272 мс. Виправлено передачу до нового settled transition. Обидва акти Back проходять. Старий і новий текст разом під час звичайного переходу досі видно. |
| LoadHost, LateText, FamilyButton | Єдиний API для першого результату, кешу, оновлення, помилки, пізнього поля та зайнятої дії. 150/200 мс затримки й мінімальної видимості мають позначку choice. |
| FamilyNavBar | В експорті є ширина та opacity обох капсул. У фільмі початок обох змін +48 мс від вибору нової вкладки, у Clock стара +17..26 мс, нова +26 мс. Після вирівнювання від першого видимого кадру 4/12 ширин у допуску. За однакового віку руху (kit +32 мс, Clock +30 мс) лінійна інтерполяція дає 11/12 у межах 1 dp. Виняток на +193 мс: 54.975 проти 56 dp. |
| FAB, перемикач, цифри, іконки, повідомлення | Проба, активна у тесті, читає властивості й геометрію. Для FAB вимірюється ефективна видима непрозорість тексту за пікселями. Жести іконок і початкові параметри руху збережено. |
| FamilyMotion | cardDown відповідає Standard FastSpatial .9/1400. Змінено позначку джерела. cardUp, pillSpring, backCancel та symbolRelease залишили власні позначки. |
| Галерея | У першій серії деякі назви PNG випереджали перемальовування. Була обрізана інформація Empty/Retry за звичайного розміру. Виправлено крокування, перевірку видимого стану, висоту області та геометрію тексту skeleton. Переглянуто три варіанти відображення. |

Раніше порогова оцінка підсвічувала R4 на сторінках і вкладках. Після переходу на середню різницю яскравості каналів, темну схему та локальні області цих R4 немає. Нові сирі результати нижче. Припустимі в CI вікна обмежують час і величину раніше переглянутих спрацювань.

| Фільм | Сирі сигнали | Що видно |
| --- | --- | --- |
| fab-expand | R6, R9 | Напис з’являється після початку розширення, піксельна відстань коротко зменшується. |
| number-tick | R4, R9 | Під час спільного руху двох цифр лишається мало видимого тексту. Є пізній помітний крок. |
| symbol-gesture | R0 | На оригінальних PNG CI верхівки стовпчиків піднялися на 4, 5 та 2 px (measured, density 3). Середньої зміни по значку недостатньо для доказу плавності. |
| tab-bar | R9 | Між зміною кольору й першим помітним кроком капсул є пауза. |
| load-busy | R9 | На 432 мс значна частина змін припадає на колір увімкненої кнопки. На попередніх кадрах спінер продовжує рух у маленькому слоті. |
| Решта 12 фільмів | 0 | Зокрема звичайна навігація, обидва жести Back, перше заповнення та refresh. |

## Кожне зауваження

| Дата | Фрагмент або ситуація | MM | Статус | Що перевірено або що потрібно |
| --- | --- | --- | --- | --- |
| 13.11 | «при спробі перемикання, бігають боксики» | 01, 15 | test | TransitionFilmTest.tabPage і LoadHostTest.initialLoadHasOneSlotOnEveryFrame перевіряють cut і фіксовану область. |
| 20.11, 06.12 | «щоб нічого не блимало під час перемикань» | 01, 02, 04, 05, 15 | test | TransitionFilmTest та R1..R9. Залишкові спрацювання перелічено нижче. |
| 20.11 | «серч ... перебудовує ... не солід сторінку дає» | 15 | test | LoadHostTest.cachedFirstFrameSkipsSkeleton та initialLoadHasOneSlotOnEveryFrame. Інтеграція застосунку окрема. |
| 15.11 | «скруглена капсула ... квадрат отак вилазить» | 02, 11 | test | NavUnderlayTest і пікселі tab-bar. Радіус і відблиск на Pixel потребують запису 9. |
| 05.12 | «починається анімація з ривка» | 03 | test | MorphFilmTest перевіряє кінці жестів, R1 шукає неправильний початок. R0 для bar_chart лишається відкритим. |
| 05.12 | «оберт цього глобусу ... дивишся не покадрово» | 03 | phone | Запис Clock, кожну вкладку окремо, включно з глобусом. |
| 15.11 | «анімацію гортання, щоб не пустота була» | 01, 15 | test | TransitionFilmTest.skeletonToContent та LoadHostTest.initialLoadHasOneSlotOnEveryFrame. |
| 20.11 | «формат ... дьоргається ... на мілісекунду погрузки» | 15 | test | LoadHostTest.lateFieldNeverMovesItsSibling перевіряє видимість поля та координату сусіда. |
| 20.11 | «кружок ... різко в іконку плей» | 15 | test | LoadHostTest.quickActionKeepsIconAndSize і slowActionKeepsOneIconSlot. Перевірено слот дії у kit. |
| 22.11 | «щоб не було знизу аневайбл» | 15 | test | LoadHostTest.lateFieldNeverMovesItsSibling, три знімки Late для кожного режиму. |
| 24.11 | «три крапки при переключеннях в віджетів» | 15, 16 | gap | Віджети поза модулем :family. Майбутній тест потребує хоста віджетів. |
| 20.11 | «розумну прогрузку скрізь, кешування» | 15 | test | LoadHostTest.cachedFirstFrameSkipsSkeleton і refreshKeepsContentAndIndicatorDwell. Джерело даних відповідає за кеш. |
| 04.12 | «ПРЕДІКТІВ БЕК ... 1 В 1» | 06 | phone | Записи 4..6 з Settings. Фільми перевіряють повернення, скасування та передачу сторінки. |
| 04.12 | «перемикання між вкладками через навбар ... не так» | 01, 02 | phone | Записи 1..3, покадрово порівняти капсули та початок зміни сторінки. |
| 04.12 | «там елементи та все інше як окремо» | 01, 02, 03 | test | TransitionFilmTest.tabPage і tabBar дають окремі пікселі сторінки й властивості обох капсул. |
| 03.12, 05.12 | «реальний рух ...» / «оці туда сюда анімації» | 02, 03 | phone | Запис Clock і Contacts, перевірити траєкторію кожного рухомого елемента. |
| 05.12 | «обведення 1 в 1 ... а чому заливка» | 03 | phone | Зняти перший та останній кадри вибору в Clock і Contacts. |
| 02.12 | «мд3е, має дихати та стрибати» | 07, 08, 11, 13 | phone | Записи 9..11 відрізняють зміни форми, масштабу і переліт пружини. |
| 05.12 | «різкі анімації в порівнянні з годинником» | 02, 04 | phone | Вкладки Clock та переміщення сторінки Settings. Числове порівняння ширини вже є. |
| 26.11 | «під кінець кружечок ... подбороює» | 13 | phone | Запис 10. Порівняти момент кольору і центр повзунка з експортом switch-toggle. |
| 27.11 | «всі підсвічування при натисканні» | 11 | phone | Запис 9, розширення ripple та згасання після відпускання. |
| 15.11 | «тягнеш то він трохи розтягується» | 17 | phone | Потягнути за край списку в Settings > Apps. |
| 15.11, 27.11, 22.11 | «повзунок ... 120 гц», «наче в 30 кадрів», «скидається до 60» | 14, 19 | phone | Повзунок Media volume, PTS і пізніше FrameTimingMetric на Pixel. |
| 20.11, 24.11, 04.12 | Холодний старт із віджета, «проста анімація спокійна», запуск | 16 | phone | Запис 8 окремо з іконки, віджета та при теплому старті. |
| 18.11, 20.11, 15.11 | Мініплеєр у плеєр, Back рухає мініплеєр, з артиста потрапляю в Search | 05, 07 | gap | Kit перевіряє збереження сторінок. Історію музичного застосунку та закріплення мініплеєра цей етап не змінював. Орієнтир переходу в записі 11. |

## Контрольні приклади

| Перевірка | Пошкоджений приклад | Коректний приклад |
| --- | --- | --- |
| R0 | Нерухомий рухомий сценарій | Явно статичний |
| R1/R2 | Неправильне перше / останнє зображення | Збіг з незалежним еталоном |
| R3 | Один кадр попереднього стану | Рівномірна зміна |
| R4 | Fade через колір сторінки | Перехресне згасання картки з контрастом .038 |
| R5/R6 | Привид після завершення / зворотний крок | Рух із дозволеним пружинним перельотом |
| R7/R8 | Проміжний кадр у cut / зсув стабільних меж | Чистий cut / нерухомі межі |
| R9 | Два застиглі кадри й стрибок | Оголошена пауза та плавний хвіст. Пропуск PTS окремо видає попередження. |
| Відеодекодер | R3 на синтетичному пакеті 6, 320 мс | Час узятий із PTS, кількість кадрів перевірено |
| Карта | Структура, відсутній ідентифікатор, дубль, назва, клас/метод, джерело, мітка, відсутня секція platform | Повна карта й справжнє numbered source проходять, прогалини надруковано |
| MOT-1..5 | Окремий заборонений Kotlin-приклад для кожного правила | Альтернатива з kit і явно пояснений виняток проходять |

## Скан застосунків

Перевірено локальні ревізії лише для читання. Правила для цих застосунків працюють у режимі звіту.

| App | Branch and commit | MOT-1 | MOT-2 | MOT-3 | MOT-4 | MOT-5 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| alerts | `main@2799f13` | 19 | 7 | 0 | 7 | 9 |
| battery | `main@9c858b0` | 5 | 1 | 0 | 0 | 2 |
| files | `main@5923013` | 0 | 1 | 0 | 0 | 28 |
| tools | `restyle/tools@8853cf1` | 0 | 0 | 0 | 0 | 0 |

## Прогалини інструмента

Піксельна відстань усереднює область і може приховати рух малого символу або повідомити про зупинку під час руху спінера. Проба відрізняє геометрію від пікселів. Внутрішній alpha Material FAB закритий, тому оцінка за гліфом включає кліпінг. Robolectric не бачить SurfaceFlinger, жест лаунчера та фізичну вібрацію. Історію навігації й кеш самого застосунку треба перевіряти після його підключення до kit.

## Прогалини карти

Вивід валідатора після перевірки ідентифікаторів і посилань. У strict-скані згенерованих counter та lab знайдено 0 порушень.

| id | situation | label | check |
| --- | --- | --- | --- |
| MM-01 | Tab page | needs-measurement | `TransitionFilmTest.tabPage` |
| MM-06 | Predictive Back | needs-measurement | phone |
| MM-12 | Extended FAB | needs-measurement | `TransitionFilmTest.fabCollapse`, `TransitionFilmTest.fabExpand` |
| MM-13 | Switch thumb | needs-measurement | phone |
| MM-14 | Slider and seek bar | needs-measurement | phone |
| MM-15 | Loading, empty and late data | needs-measurement | `LoadHostTest`, `LabGalleryTest.loadingLarge` |
| MM-16 | Start and splash | needs-measurement | phone |
| MM-17 | Scroll edge and bars | needs-measurement | phone |
| MM-18 | Pull to refresh | needs-measurement | phone |
| MM-19 | Frame cadence and jank | needs-measurement | phone |
| MM-20 | Haptics per action | needs-measurement | phone |
| MM-21 | Reduced motion and Battery Saver | needs-measurement | phone |

## Research notes: re-verified or not

R1 і R2 використано як підказки. У реєстрі збережено URL, версію і точні рядки для всіх використаних контрактів. [Реєстр першоджерел](../../.agents/skills/pixel-apk/references/motion-sources.md).

| Джерело або група записів | Статус і застосування |
| --- | --- |
| 1..6 | AndroidX Standard/Expressive, AnimatedContent, навігація AndroidX/Views і Motion.md. Перевірено формули, токени та різні тривалості у прикладах. |
| 7..21 | Android 17 open/close, офіційна настанова Back, Shell, інтерполятор, MDC, розміри, пружина й emphasized. Перевірено на тегу і в гілках із реєстру. |
| 22..31 | MDC container transform, AndroidX menu, Android dialog і ресурси, snackbar, ripple, FAB, switch, slider та indicator. Точні рядки повторно прочитані. |
| 32..38 | Shell splash, EdgeEffect, pull-to-refresh, настанови частоти й FrameTimingMetric, haptics і ValueAnimator. Перевірено публічні контракти. |
| 39..41 | AOSP RecordedMotion, джерело годинника у версії 1.12.1 та офіційна сторінка Test animations. Патерн часових рядів відтворено, зовнішньої залежності не додано. |
| Відкинуті або обмежені підказки | Для приватних іконок Clock, Google-специфічних skeleton/empty, реалізації переходу Settings та гарантованої частоти у Saver не знайдено підтвердження. Два помилкові шляхи AOSP замінено перевіреними. Інструменти Flicker, Roborazzi, JankStats у цей прогін не входили. |

| Джерело | Версія | Рядки | Статус |
| --- | --- | --- | --- |
| [1. StandardMotionTokens](../../.agents/skills/pixel-apk/references/motion-sources.md#1) | androidx-main | MM-02, MM-08, MM-10, MM-11, MM-13 | Звірено з першоджерелом |
| [2. ExpressiveMotionTokens](../../.agents/skills/pixel-apk/references/motion-sources.md#2) | androidx-main | MM-02, MM-08, MM-13 | Звірено з першоджерелом |
| [3. AnimatedContent](../../.agents/skills/pixel-apk/references/motion-sources.md#3) | androidx-main | MM-01 | Звірено з першоджерелом |
| [4. NavItem](../../.agents/skills/pixel-apk/references/motion-sources.md#4) | androidx-main | MM-02, MM-03 | Звірено з першоджерелом |
| [5. ViewNav](../../.agents/skills/pixel-apk/references/motion-sources.md#5) | master | MM-02 | Звірено з першоджерелом |
| [6. MaterialMotion](../../.agents/skills/pixel-apk/references/motion-sources.md#6) | master | MM-02, MM-07 | Звірено з першоджерелом |
| [7. OpenEnter](../../.agents/skills/pixel-apk/references/motion-sources.md#7) | android-17.0.0_r2 | MM-04 | Звірено з першоджерелом |
| [8. OpenExit](../../.agents/skills/pixel-apk/references/motion-sources.md#8) | android-17.0.0_r2 | MM-04 | Звірено з першоджерелом |
| [9. CloseExit](../../.agents/skills/pixel-apk/references/motion-sources.md#9) | android-17.0.0_r2 | MM-05 | Звірено з першоджерелом |
| [10. CloseEnter](../../.agents/skills/pixel-apk/references/motion-sources.md#10) | android-17.0.0_r2 | MM-05 | Звірено з першоджерелом |
| [11. PredictiveGuide](../../.agents/skills/pixel-apk/references/motion-sources.md#11) | Android Developers | MM-06 | Звірено з першоджерелом |
| [12. Back](../../.agents/skills/pixel-apk/references/motion-sources.md#12) | android-17.0.0_r2 | MM-06 | Звірено з першоджерелом |
| [13. DefaultBack](../../.agents/skills/pixel-apk/references/motion-sources.md#13) | android-17.0.0_r2 | MM-06 | Звірено з першоджерелом |
| [14. BackInterp](../../.agents/skills/pixel-apk/references/motion-sources.md#14) | android-17.0.0_r2 | MM-06 | Звірено з першоджерелом |
| [15. BackHelper](../../.agents/skills/pixel-apk/references/motion-sources.md#15) | master | MM-06 | Звірено з першоджерелом |
| [16. BaseBackHelper](../../.agents/skills/pixel-apk/references/motion-sources.md#16) | master | MM-06 | Звірено з першоджерелом |
| [17. ShellDims](../../.agents/skills/pixel-apk/references/motion-sources.md#17) | android-17.0.0_r2 | MM-06, MM-16 | Звірено з першоджерелом |
| [18. MdcDims](../../.agents/skills/pixel-apk/references/motion-sources.md#18) | master | MM-06 | Звірено з першоджерелом |
| [19. GestureSpring](../../.agents/skills/pixel-apk/references/motion-sources.md#19) | android-17.0.0_r2 | MM-06 | Звірено з першоджерелом |
| [20. PhysicsSpring](../../.agents/skills/pixel-apk/references/motion-sources.md#20) | android-17.0.0_r2 | MM-06 | Звірено з першоджерелом |
| [21. Interp](../../.agents/skills/pixel-apk/references/motion-sources.md#21) | android-17.0.0_r2 | MM-02, MM-05, MM-06, MM-07 | Звірено з першоджерелом |
| [22. Container](../../.agents/skills/pixel-apk/references/motion-sources.md#22) | master | MM-07 | Звірено з першоджерелом |
| [23. Menu](../../.agents/skills/pixel-apk/references/motion-sources.md#23) | androidx-main | MM-08 | Звірено з першоджерелом |
| [24. Dialog](../../.agents/skills/pixel-apk/references/motion-sources.md#24) | android-17.0.0_r2 | MM-09 | Звірено з першоджерелом |
| [25. CoreConfig](../../.agents/skills/pixel-apk/references/motion-sources.md#25) | android-17.0.0_r2 | MM-09 | Звірено з першоджерелом |
| [26. Snackbar](../../.agents/skills/pixel-apk/references/motion-sources.md#26) | androidx-main | MM-10 | Звірено з першоджерелом |
| [27. Session](../../.agents/skills/pixel-apk/references/motion-sources.md#27) | android-17.0.0_r2 | MM-11 | Звірено з першоджерелом |
| [28. Fab](../../.agents/skills/pixel-apk/references/motion-sources.md#28) | androidx-main | MM-12 | Звірено з першоджерелом |
| [29. Switch](../../.agents/skills/pixel-apk/references/motion-sources.md#29) | androidx-main | MM-13 | Звірено з першоджерелом |
| [30. ViewSlider](../../.agents/skills/pixel-apk/references/motion-sources.md#30) | master | MM-14 | Звірено з першоджерелом |
| [31. Progress](../../.agents/skills/pixel-apk/references/motion-sources.md#31) | androidx-main | MM-15 | Звірено з першоджерелом |
| [32. ShellTimes](../../.agents/skills/pixel-apk/references/motion-sources.md#32) | android-17.0.0_r2 | MM-16 | Звірено з першоджерелом |
| [33. Edge](../../.agents/skills/pixel-apk/references/motion-sources.md#33) | android-17.0.0_r2 | MM-17 | Звірено з першоджерелом |
| [34. Pull](../../.agents/skills/pixel-apk/references/motion-sources.md#34) | androidx-main | MM-18 | Звірено з першоджерелом |
| [35. AdaptiveRate](../../.agents/skills/pixel-apk/references/motion-sources.md#35) | Android Developers | MM-19 | Звірено з першоджерелом |
| [36. Perfetto](../../.agents/skills/pixel-apk/references/motion-sources.md#36) | Android Developers | MM-19 | Звірено з першоджерелом |
| [37. Haptic](../../.agents/skills/pixel-apk/references/motion-sources.md#37) | android-17.0.0_r2 | MM-20 | Звірено з першоджерелом |
| [38. Animator](../../.agents/skills/pixel-apk/references/motion-sources.md#38) | android-17.0.0_r2 | MM-21 | Звірено з першоджерелом |
| [39. AospMotion](../../.agents/skills/pixel-apk/references/motion-sources.md#39) | android17-release | MM-19 | Звірено з першоджерелом |
| [40. ComposeTestSources](../../.agents/skills/pixel-apk/references/motion-sources.md#40) | 1.12.1 | MM-19 | Звірено з першоджерелом |
| [41. TestAnimations](../../.agents/skills/pixel-apk/references/motion-sources.md#41) | Android Developers | MM-19 | Звірено з першоджерелом |

## Questions for me

Оновлений прототип повторює дві сторінки Pixel Settings та профіль часу ValueAnimator. [Модель, вимірювання B1/B2 та обмеження рендеру](kit-motion/PREDICTIVE_BACK.md).

Чи потрібна зміна параметрів після запису Pixel? Для утримуваної сторінки kit має .90, Shell .85. Для commit kit має 130 мс, Shell 450 мс. Для капсули kit використовує fit 1.2/2200, AndroidX Standard .9/700 або Expressive .8/380. Жодна розбіжність сама по собі не визначає вибір.

## Виміри, отримані з Pixel

Усі 26 відео проіндексовано. [Результати дванадцяти перевірок та рішення щодо записів](kit-motion/PHONE_CHECKS.md). Попередній план нижче збережено як вихідні прогнози для порівняння.

## Початковий план записів

Для кожного сценарію обрати 120 Гц і темну тему. Вести оригінальний запис 6 секунд, із секундою спокою перед дією та після неї. Залишати змінні часові мітки без обрізання або перекодування. Тривалість кліпів є вибором для перевірки. Числа нижче з позначкою `fit` є прогнозами, обчисленими з перевірених публічних контрактів `platform`. Записи Clock у карті мають власні позначки `measured` та `eye`.

| Розбіжність R1 | Рядок | Запис | Прогнози або критерій |
| --- | --- | --- | --- |
| 1 | MM-02 | Clock, з вкладки Alarm торкнутися вкладки Clock. Зберегти початкові кадри. | На +26, +42, +58 мс ширина в dp і непрозорість. Views 500 мс: 23.2, 24.5, 26.9 / 0.11, 0.31, 0.67. Views 450 мс: 23.3, 25.1, 28.3 / 0.14, 0.40, 0.88. Compose Standard: 8.8, 18.0, 26.9 / 0.16, 0.32, 0.48. У kit початкова ширина близько 12 dp. |
| 2 | MM-02 | Той самий запис, залишити кінець відкривання капсули. | На +193, +220, +300, +370 мс. Views 500: 52.8, 53.7, 55.1, 55.7. Views 450: 53.5, 54.2, 55.4, 55.9. Compose Standard: 55.4, 55.9, 56.1, 56.0. Expressive: 54.9, 56.2, 56.7, 56.3. Clock за попереднім виміром досяг 56 dp на +193 мс. |
| 3 | MM-02 | Той самий запис, стара і нова капсули в одному кадрі. | Стиснутий еліпс у Views чи круглі торці у Compose. Стара капсула Views 500 на +26/+42/+58: 55.2, 53.9, 51.5 dp, alpha 0.89, 0.69, 0.33. Compose Standard: 47.2, 38.0, 29.1 dp. |
| 4 | MM-06 | Settings > Display. З лівого краю повільно провести палець до повного прогресу, тримати секунду. Увімкнути показ дотиків. | При повному жесті Shell .85, MDC і дизайн-настанова .90. Kit .90. Темна тема, незмінна висота пальця. |
| 5 | MM-05/06 | Settings > Display. Повторити повний жест і відпустити. | На +50/+100/+170/+330 мс Shell 450 мс з emphasized передбачає 12, 71, 90, 99% шляху. Kit завершує commit за 130 мс. |
| 6 | MM-06 | Settings > Display. Довести жест до межі, потримати і повернутися без переходу. | До 90% відновлення з нульової швидкості: Android 1.0/1500 101 мс, kit .8/500 134 мс. Розрахунковий переліт kit 1.5%. |
| 7 | MM-04 | Settings > Display з кореня і назад. Обидва заголовки мають лишатися в записі. | Стандарт Activity зсуває стару сторінку до -96 dp за 450 мс, нову від +96 dp. Fade нової починається після 50 мс і триває 83 мс. Фільм kit показує накладений текст і згасання старої на місці. |
| 8 | MM-16 | Відкрити Clock з іконки після закриття, повторити теплий запуск. Окремий кліп відкриття з віджета Clock. | Shell 133 мс для іконки, reveal після 83 мс протягом 266 мс, зсув 20 dp. У kit іконка 180, fade 220 після 40, reveal 360 після 90 мс. |
| 9 | MM-11 | Clock, натиснути й потримати вкладку, відпустити через секунду. | Радіус ripple на 450 мс path(.4,0,.2,1): 50% на 158 мс і 90% на 285 мс. Згасання після release 375 мс лінійно. |
| 10 | MM-08/13 | Settings > Display, перемкнути доступний перемикач двічі. В іншому кліпі відкрити і закрити overflow у Clock. | FastSpatial: Standard .9/1400 передбачає 0.2% перельоту, Expressive .6/800 9.5%. Окремо визначити кадр зміни кольору і перший кадр руху повзунка. |
| 11 | MM-07 | Clock > Alarm, розгорнути картку будильника в редактор і згорнути назад. | Для прикладу MDC 500 мс: при +50/+100/+190 мс масштаб 0.09, 0.64, 0.90, маска форми 0.12, 0.85, 1.00. Fade обмежено інтервалом прогресу 0..0.25. Kit не має такого переходу. |
| 12 | MM-10 | Clock > Alarm, видалити тимчасовий будильник, потім Undo. Захопити весь FAB і snackbar. | Snackbar починається зі scale .8. FastEffects 1/3800 досягає 90% на 64 мс. Окремо прочитати зсув FAB. |

**Інші ситуації та питання з фільмів**

- MM-01, MM-02, MM-03. У Clock перемкнути вкладки Alarm, Clock, Timer, Stopwatch, Bedtime по одній, дати кожній іконці завершити жест. Окремо записати Contacts. Перевірити перший кадр заливки, напрям і рух внутрішнього елемента. Для bar_chart детектор у повній області значка дав R0.
- MM-04, MM-05, MM-06. На записі Settings з пункту 7 прочитати обидва написи між першими та останніми нерухомими кадрами. Чи є подвійний текст? Чи від’їжджає стара сторінка під нову? У тих самих кадрах видно стан перед commit чи cancel.
- MM-13. У записі перемикача з пункту 10 порівняти колір доріжки й положення центру. У kit зміна кольору видима, поки thumb ще на старому місці.
- MM-09. У Settings відкрити системний діалог підтвердження і скасувати. Захопити scrim, масштаб і перший видимий кадр діалогу.
- MM-12, MM-17. У Messages прокрутити список розмов униз та вгору до зміни розміру FAB, далі потягнути за верхню межу. Окремо в Settings > Apps потягнути за кінець списку і відпустити.
- MM-14, MM-19. У Settings > Sound & vibration рівномірно вести повзунок Media volume 2 секунди і відпустити. Повторити з увімкненим лічильником частоти дисплея. PTS відео та індикатор частоти зберегти окремо від оцінки пропущених кадрів.
- MM-15, MM-18. Відкрити ще не завантажену вкладку Play Store, потім ту саму вкладку з кешем. У Gmail потягнути список листів до появи refresh і відпустити. Вказати, чи старий вміст лишився, коли зник індикатор і коли з’явився результат.
- MM-20. У Clock порівняти дотик до вкладки, перемикач будильника й підтвердження. Біля часу кожної дії записати, чи відчувався відгук. Відео саме не вимірює вібрацію.
- MM-21. Повторити вкладку Clock і жест Back у Settings з Battery Saver, потім із системним Remove animations. Занотувати обидва параметри для кожного кліпу.
- Окремо пізніше, коли на Pixel буде дозволений APK. На фізичному пристрої записати Perfetto FrameTimeline або Macrobenchmark FrameTimingMetric для прокручування та повернення Back. Порівняти deadline і фактичну презентацію кадрів. Стан цього етапу: не запускався.

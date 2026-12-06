# Predictive Back у Pixel Settings

Правка до попередньої версії. Shell використовує інтерпольовану частку часу. Лінійний відлік давав помилкові 90 мс для згасання і 80.8 dp на +80 мс. Робочий PageHost залишається контрольним зразком. Експериментальна реалізація міститься у [патчі зразка](pagehost-back-preview.patch). У таблицях нижче `measured` означає вимірювання зі справжніх кадрів, `computed` означає обчислення з коду, `inferred` означає оцінку прихованої величини за підгонкою.

## Як подія доходить від пальця до PageHost

Рядки AOSP нижче перевірені на тезі `android-17.0.0_r2`. Версії з `:apps:lab:debugRuntimeClasspath` згенерованого зразка: Activity та Activity Compose 1.13.0, NavigationEvent Android 1.0.0. Це шлях жесту від краю екрана.

1. Shell обирає активний callback і передає дозвіл генерувати progress у застосунку. Дозвіл залежить від прапорця навігації та збігу областей дотику. Звичайний локальний шлях видно в `DecorView.dispatchTouchEvent` і `interceptBackProgress`, рядки 409-425: `viewRootImpl.getOnBackInvokedDispatcher().onMotionEvent(ev);`. Диспетчер приймає `ACTION_MOVE` активного жесту, оновлює трекер і передає його подію аніматору. У випадках, зокрема activity embedding або letterbox, Shell може надіслати її через Binder. Обидва шляхи сходяться на `mProgressAnimator.onBackProgressed(backEvent)`. [Вибір у Shell, рядки 734-742](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/libs/WindowManager/Shell/src/com/android/wm/shell/back/BackAnimationController.java#734) · [Умова дозволу, 512-515](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/libs/WindowManager/Shell/src/com/android/wm/shell/back/BackAnimationController.java#512) · [Передача через Binder, 863-871](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/libs/WindowManager/Shell/src/com/android/wm/shell/back/BackAnimationController.java#863) · [DecorView, 409-425](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/com/android/internal/policy/DecorView.java#409) · [Локальний шлях, 167-186](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/window/WindowOnBackInvokedDispatcher.java#167) · [Шлях через Binder, 741-747](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/window/WindowOnBackInvokedDispatcher.java#741)
2. `BackTouchTracker` спершу перетворює горизонтальну відстань з урахуванням краю та початкового порога на ціль. Залежно від налаштованих відстаней він ділить зміщення на сталу або змінну відстань і обмежує результат до [0, 1]. Тому за `p = 0.211` відновити частку фізичної ширини, яку пройшов палець, неможливо. [Створення події, 204-206](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/window/BackTouchTracker.java#204) · [Обчислення від відстані, 216-257](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/window/BackTouchTracker.java#216)
3. Початкова подія має свій прямий шлях. Для наступних подій диспетчер під'єднує `callback::onBackProgressed` до аніматора. Там ціль задає рядок 127: `mSpring.animateToFinalPosition(event.getProgress() * SCALE_FACTOR);`. На кожному оновленні пружини аніматор створює `BackEvent` зі значенням `progress / SCALE_FACTOR` і викликає `mCallback.onProgressUpdate(backEvent);`. `BackEvent.getProgress()` просто повертає поле. Пружина жесту має жорсткість 1500 та коефіцієнт демпфування 1 (`platform`). [Диспетчер, 725-730](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/window/WindowOnBackInvokedDispatcher.java#725) · [Пружина, 61-63](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/window/BackProgressAnimator.java#61) · [Оновлення кадру, 94-95](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/window/BackProgressAnimator.java#94) · [Ціль, 116-127](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/window/BackProgressAnimator.java#116) · [Подія застосунку, 235-248](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/window/BackProgressAnimator.java#235) · [Getter, 119-120](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/window/BackEvent.java#119) · [Константи SpringForce, 45 і 76](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/com/android/internal/dynamicanimation/animation/SpringForce.java#45)
4. Для скасування Android веде пружину назад до нуля, а тоді сповіщає callback про скасування. Для підтвердження диспетчер викликає `reset()` та `onBackInvoked`. Отже, анімація підтвердження всередині сторінки починається з останньої доставленої геометрії, яка може бути частковою. [Диспетчер, 751-779](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/window/WindowOnBackInvokedDispatcher.java#751) · [Повернення до нуля, 170-203](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/window/BackProgressAnimator.java#170)
5. Окремо Shell для переходу між Activity теж використовує `BackProgressAnimator`, а потім виконує `val progress = gestureInterpolator.getInterpolation(backEvent.progress)` перед інтерполяцією прямокутників. `Interpolators.BACK_GESTURE` створює `BackGestureInterpolator`, конструктор якого містить `super(0.1f, 0.1f, 0f, 1f);`. Саме цю геометричну операцію можна один раз застосувати до вже доставленого прогресу. [Старт і оновлення Shell, 609-616](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/libs/WindowManager/Shell/src/com/android/wm/shell/back/CrossActivityBackAnimation.kt#609) · [Геометрія, 275-283](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/libs/WindowManager/Shell/src/com/android/wm/shell/back/CrossActivityBackAnimation.kt#275) · [Прив'язка, 113](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/libs/WindowManager/Shell/src/com/android/wm/shell/back/CrossActivityBackAnimation.kt#113) · [Визначення, 123](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/libs/WindowManager/Shell/shared/src/com/android/wm/shell/shared/animation/Interpolators.java#123) · [Контрольні точки, 29](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/view/animation/BackGestureInterpolator.java#29)
6. В AndroidX `ComponentActivity.kt:671` передає системний диспетчер у `OnBackPressedDispatcher.kt:102-110`, де реєструються входи NavigationEvent. На Android 17 `OnBackInvokedInput.android.kt:100-101` виконує `dispatchOnBackProgressed(NavigationEvent(backEvent))`, а `NavigationEvent.android.kt:32` копіює `progress = backEvent.progress`. Далі `NavigationEventProcessor.kt:439` і `NavigationEventHandler.kt:224-226` передають ту саму подію. `BackHandlerCompat.kt:103-104` обгортає її в `BackEventCompat`, де рядок 83 копіює `progress = navigationEvent.progress`. У `PredictiveBackHandler.kt:249` стоїть `activeChannel?.trySend(element = event)`, а рядок 231 передає потік споживачу. Отримане значення проходить без додаткової кривої. Повний буфер каналу може пропустити подію. [Вихідний архів NavigationEvent Android 1.0.0](https://dl.google.com/dl/android/maven2/androidx/navigationevent/navigationevent-android/1.0.0/navigationevent-android-1.0.0-sources.jar) · [Activity 1.13.0](https://dl.google.com/dl/android/maven2/androidx/activity/activity/1.13.0/activity-1.13.0-sources.jar) · [Activity Compose 1.13.0](https://dl.google.com/dl/android/maven2/androidx/activity/activity-compose/1.13.0/activity-compose-1.13.0-sources.jar)

## Час і геометрія Shell

`computed`. У [CrossActivityBackAnimation, рядки 345-350](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/libs/WindowManager/Shell/src/com/android/wm/shell/back/CrossActivityBackAnimation.kt#345) ValueAnimator передає `animation.animatedFraction`. Його інтерполятор за замовчуванням є `new AccelerateDecelerateInterpolator()`. Getter повертає `mCurrentFraction`, а перед присвоєнням виконується `fraction = mInterpolator.getInterpolation(fraction)`. Для t у мс маємо u = (1 - cos(pi * clamp(t/450,0,1)))/2, P = EMPHASIZED(u). Непрозорість вихідної сторінки max(1 - 5u, 0) сягає нуля на 132.825 мс. На +80 мс вона становить 0.620, а центр B1 за правого жесту досягає +4.93 dp. На +100 мс це 0.415 та +13.44 dp (`computed`). На телефоні в B1 на +84.1 мс виміряно +6.10 dp, а в B2 на +99.9 мс +14.35 dp. Тонування попередньої сторінки дорівнює 0.8(1-u) для темної теми та 0.2(1-u) для світлої. [ValueAnimator, 145-146](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/animation/ValueAnimator.java#145) · [Getter, 1651-1652](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/animation/ValueAnimator.java#1651) · [Присвоєння, 1677-1678](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/core/java/android/animation/ValueAnimator.java#1677)

`computed`. Прогрес геометрії q = BACK_GESTURE(callback.progress). Правий жест масштабує вихідну сторінку навколо центра, лівий зсуває її центр на q*(0.075W - 8 dp). Масштаб 1 - 0.15q. Після commit вихідна сторінка прямує до повного розміру з центром у x = leftAtRelease + 96 dp. Попередня сторінка починає зі зсуву -max(96 dp, 0.15 * initialWidth) і масштабу min(0.95, 1 - 2r/H)*(1 - 0.15q). Вона повертається до центра й повного розміру за P. Обидві сторінки додатково масштабуються навколо власного центра пружиною 200/0.75, з початковою швидкістю від Android VelocityTracker. За q < 0.1 нижня межа імпульсу 120. Відсікання при |d| < 0.75 і |v| < 46.875 дає кінцевий стрибок. [Геометрія](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/libs/WindowManager/Shell/src/com/android/wm/shell/back/DefaultCrossActivityBackAnimation.kt#71) · [Пружина і швидкість](https://android.googlesource.com/platform/frameworks/base/+/refs/tags/android-17.0.0_r2/libs/WindowManager/Shell/src/com/android/wm/shell/back/CrossActivityBackAnimation.kt#329)

## B1 і B2 на телефоні

`measured` для реєстрації. Файл `screen-20261205-122947-1796466571532.mp4`, 1344 x 2992 px, 3 px/dp. Для вихідної сторінки ECC прив'язує кожний кадр до початкової нерухомої сторінки. Для попередньої реєстрація йде назад від її нерухомого стану. Яскравість отримано регресією після вирівнювання. Відхилено кореляції <=0.95 для вихідної сторінки та <=0.96 для попередньої. Непрозорість вихідної сторінки у змішаному кадрі безпосередньо не вимірювалася. Час відпускання, швидкість та початковий масштаб прихованої сторінки мають позначку `inferred`.

| Жест | Відпускання у відео, с | q на відпусканні | Імпульс | Початковий масштаб попередньої | RMS масштабу / центра dp вихідної | RMS масштабу / центра dp попередньої | RMS яскравості |
| --- | ---: | ---: | ---: | ---: | --- | --- | ---: |
| B1, cosine | 3.5853 | .068 | 97 | .8917 | .0008 / .10 | .0011 / .14 | .012 |
| B1, linear | 3.6197 | .223 | 56 | .9018 | .0049 / 4.54 | .0024 / 1.63 | .109 |
| B2, cosine | 7.2957 | .366 | 192 | .8824 | .0013 / .22 | .0013 / .11 | .022 |
| B2, linear | 7.3367 | .686 | 57 | .8417 | .0008 / 3.60 | .0034 / 2.04 | .120 |

Для B2 у вкладеному аналізі еталонний кадр на 7.9455 с уже потрапляє в наступний жест. Повторення з ним дає оцінку .9533 і RMS масштабу попередньої сторінки .0108. З чистим еталоном на 7.80 с RMS падає до .0013. Тому початковий масштаб .95 за попередньою підгонкою ненадійний. Для B1 оцінка 97 нижча за програмну нижню межу 120. Прототип дотримується межі в коді. Пік зменшення після відпускання у швидкому жесті не є утриманням.

### B1

| PTS с | Від відпускання мс | Вихідна масштаб / X dp | Попередня масштаб / X dp / gain |
| --- | ---: | --- | --- |
| 3.568878 | -16.422 | 0.9997 / 0.00 | низька кореляція |
| 3.585889 | 0.589 | 0.9892 / 0.00 | низька кореляція |
| 3.619467 | 34.167 | 0.9666 / 0.20 | низька кореляція |
| 3.652278 | 66.978 | 0.9609 / 2.45 | низька кореляція |
| 3.669422 | 84.122 | 0.9616 / 6.10 | низька кореляція |
| 3.685644 | 100.344 | низька кореляція | низька кореляція |
| 3.718811 | 133.511 | низька кореляція | низька кореляція |
| 3.752333 | 167.033 | низька кореляція | 0.9640 / -15.10 / 0.449 |
| 3.819544 | 234.244 | низька кореляція | 0.9883 / -4.00 / 0.627 |
| 3.828044 | 242.744 | низька кореляція | 0.9968 / -3.40 / 0.661 |
| 3.911400 | 326.100 | низька кореляція | 0.9996 / -0.40 / 0.889 |
| 4.036767 | 451.467 | низька кореляція | 1.0000 / 0.00 / 1.000 |

### B2

| PTS с | Від відпускання мс | Вихідна масштаб / X dp | Попередня масштаб / X dp / gain |
| --- | ---: | --- | --- |
| 7.278811 | -16.889 | 0.9720 / 0.00 | низька кореляція |
| 7.295100 | -0.600 | 0.9459 / 0.00 | низька кореляція |
| 7.328700 | 33.000 | 0.9022 / 0.20 | низька кореляція |
| 7.361956 | 66.256 | 0.8907 / 2.60 | низька кореляція |
| 7.379267 | 83.567 | 0.8931 / 6.25 | низька кореляція |
| 7.395611 | 99.911 | 0.9001 / 14.35 | низька кореляція |
| 7.428844 | 133.144 | низька кореляція | 0.8975 / -35.00 / 0.297 |
| 7.462278 | 166.578 | низька кореляція | 0.9393 / -15.20 / 0.416 |
| 7.529333 | 233.633 | низька кореляція | 0.9787 / -4.10 / 0.634 |
| 7.537733 | 242.033 | низька кореляція | 0.9822 / -3.30 / 0.664 |
| 7.629389 | 333.689 | низька кореляція | 0.9998 / -0.40 / 0.913 |
| 7.746144 | 450.444 | низька кореляція | 1.0000 / -0.00 / 1.000 |

Усі зареєстровані точки, кореляції й оцінені часові початки доступні в [B1 CSV](phone/b1.csv) та [B2 CSV](phone/b2.csv). [Покадрове порівняння з рендером](PHONE_BACK_FRAMES.md) містить інтерполяцію за PTS, похибку ширини і центра окремо для одного фіксованого початку та зсуву всього фільму на один кадр. Тест подає інверсію виміряної геометрії до callback, включно з q=.067/.367. Це реконструкція вводу, а не запис подій пальця. Розмір запасного радіуса тестового вікна і швидкість після дискретизації на 16 мс обмежують збіг масштабу. Модель яскравості відповідає підкладці під окремою вихідною сторінкою.

## Перевірка повного утримання в Movies3

`measured`. На записі 203119 при утриманні зліва у 23.40..24.20 с медіана масштабу .8511 та зсув центра +25.32 dp, кореляція .9991. При утриманні справа у 35.05..35.60 с відповідно .8509 та -0.10 dp, кореляція .9991. Очікування Shell для ширини 448 dp складають .85 і +25.6 / 0 dp (`computed`). Раніше позначене припущення про кінцевий масштаб тепер має вимірювання з обох країв. [Усі 12 перевірок і межі вимірювання](PHONE_CHECKS.md).

Результат критерію 1 dp одночасно для ширини та зсуву центра в межах одного 16-мс кадру (телефон і Compose, `measured`):

- b1 close: 15/19 within one frame and 1 dp in both width and centre at the same time.
- b1 enter: 34/39 within one frame and 1 dp in both width and centre at the same time.
- b2 close: 13/25 within one frame and 1 dp in both width and centre at the same time.
- b2 enter: 23/40 within one frame and 1 dp in both width and centre at the same time.

Найбільші розбіжності припадають на масштаб при відпусканні. У B1 діє програмна нижня межа імпульсу, у B2 відфільтрований і дискретизований вхід дає іншу оцінку швидкості. Для попередньої сторінки радіус фізичного екрана впливає на початковий масштаб; тестове вікно може повернути нуль для цього радіуса. Перевірка спочатку виявила повернення попередньої сторінки у стартову позицію в момент видалення дочірньої. Після виправлення параметри commit зберігаються до передачі сторінки.

Яскравість у вузькій відкритій правій смузі B2 (7.295 с, x=1342..1343 px, y=760..899 px) має каналову медіану 4 рівні RGB проти 25 на нерухомому фоні о 7.80 с, з 10-м і 90-м перцентилями 3..6 та 21..31 (`measured`). Це сумісно із чорним scrim у гамма-кодованих рівнях (приблизно 5). Вимір лише двох стовпців у B1 змішаний із краєм сторінки, його не використано для оцінки scrim.

# Фаза A. Спільний набір Pixel

Гілка `restyle/toolkit`. База аудиту `c6f3023`. Перевірена збірка `05e8a28`.

## Перевірено

- **A1.** На базовому коміті дві копії навички мали 32 різні або відсутні файли. Після синхронізації їхні Git-дерева збігаються. CI перевірив копії, заголовок навички, синтаксис shell і Python та довгі тире. [Початковий збій](https://github.com/DKurocl/pixel-apk/actions/runs/47547736365), [перший зелений запуск](https://github.com/DKurocl/pixel-apk/actions/runs/47644527995), [перевірка коду фінальної збірки](https://github.com/DKurocl/pixel-apk/actions/runs/47645927916).
- **A2.** Порівняно дев'ять репозиторіїв. На вихідній ревізії Alerts збігався з канонічним `:family`, Battery мав три додаткові файли, а у Files і Tools бракувало `Messages.kt`. До набору ввійшли картки, семантичні кольори стану й навігація з predictive Back. Для них є інтерактивний приклад у Design Lab. [Рішення для кожного файла](https://github.com/DKurocl/pixel-apk/blob/restyle/toolkit/docs/restyle/KIT-DECISIONS.md).
- **A3.** Перевірка з канонічної копії перелічує зайві, відсутні та змінені файли модуля й навички. На тимчасовому проєкті протестовано першу синхронізацію, повторний запуск, збереження власного файла застосунку й відновлення повністю відсутнього каталогу. [Тест](https://github.com/DKurocl/pixel-apk/blob/05e8a28/tests/test_family_sync.py), [запуск](https://github.com/DKurocl/pixel-apk/actions/runs/47645927899).
- **A4.** Виправлено вибір поверхонь для активної теми, обмеження масштабу підписів вкладок, поведінку індикатора, ролі доступності й обробку зменшеної анімації. Перша галерея показала, що Snackbar перекривав кнопку Add. Після виправлення тест звіряє їхні межі в усіх чотирьох конфігураціях. [Аудит компонентів і джерела](https://github.com/DKurocl/pixel-apk/blob/restyle/toolkit/docs/restyle/KIT-AUDIT.md), [початкова галерея](https://github.com/DKurocl/pixel-apk/actions/runs/47645209013/artifacts/15985243741).
- **A5.** `new_app.py` створив окремий проєкт, `check_family.py` підтвердив відповідність. GitHub Actions зібрав debug-варіанти згенерованого лічильника й Design Lab. Пройшли 4 тести модуля та 4 тести галереї Robolectric, без помилок і пропусків. Переглянуто 32 PNG для восьми станів у світлій і темній темах при 100% і 200%. У темній темі висота видимого напису Count зросла з 16 до 33 px. [Галерея](https://github.com/DKurocl/pixel-apk/actions/runs/47645927899/artifacts/15986376116). [Збірка й тести](https://github.com/DKurocl/pixel-apk/actions/runs/47645927899).

## Лише на папері

- Точні тривалості холодного старту Google, поріг згортання FAB у Messages, відчуття вібрації та оголошення TalkBack на Pixel потребують перевірки на пристрої. До кожної прогалини вказано, який екран, дію й налаштування записати. [Перелік записів](https://github.com/DKurocl/pixel-apk/blob/restyle/toolkit/docs/restyle/KIT-AUDIT.md#what-to-record-on-the-pixel).
- Міграція дев'яти застосунків належить до фаз B і C. У цій фазі перевірено їхні чисті робочі копії та зафіксовано рішення щодо розбіжностей. [Інвентаризація](https://github.com/DKurocl/pixel-apk/blob/restyle/toolkit/docs/restyle/KIT-DECISIONS.md).

## Не вдалося

- Локальна компіляція Windows має статус `not compiled`. Детектор обрав режим `b`. JDK 17+ і автентифікація GitHub доступні, локальних платформ Android SDK не виявлено. Компіляцію виконано на Linux-ранері GitHub Actions. [Запуск із встановленням SDK](https://github.com/DKurocl/pixel-apk/actions/runs/47645927899).
- Фізичний Pixel, окремий Android-емулятор із TalkBack, перевірка на 120 Гц і вимірювання холодного старту мають статус `not run`. Для оцінки на телефоні потрібні записи з переліку в аудиті. [План вимірювань](https://github.com/DKurocl/pixel-apk/blob/restyle/toolkit/docs/restyle/KIT-AUDIT.md#what-to-record-on-the-pixel).

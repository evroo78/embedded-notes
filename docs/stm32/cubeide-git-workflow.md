---
icon: material/source-branch
---

# Урок 0.1. Робочий процес: STM32CubeIDE, Git, Embedded Notes

<div class="article-meta" markdown="block">

**Створено:** 2026-11-29  
**Модуль:** M0. Робоче середовище та налагоджувач · тиждень 1

</div>

## Паспорт уроку

| | |
|---|---|
| **Мета** | Перетворити STM32-проєкт з «папки на моєму ПК» на **відтворюваний проєкт** (reproducible project) у Git з професійною історією комітів |
| **Очікувані результати** | Ти пояснюєш, які файли проєкту CubeIDE є джерелом (source), а які — артефактами збірки (build artifacts); маєш репозиторій вправ `embedded-exercises` з GPIO-проєктом F407, який збирається після `git clone` на чистому місці; маєш порожній, але правильно оформлений репозиторій `curve-tracer` |
| **Попередні знання** | Git на рівні щоденного використання (`add`, `commit`, `push`, гілки); перший проєкт LED + кнопка в CubeMX + CubeIDE ([твій конспект](STM32Cube.md)) |
| **Час** | ≈ 2,5 год: 40 хв джерела, 20 хв конспект, 80 хв практика, 10 хв самоперевірка |
| **Обладнання** | STM32F407G-DISC1 (лише для фінальної перевірки, що проєкт після клонування прошивається) |
| **Професійна цінність** | На співбесіді й у першій команді від тебе чекатимуть, що ти **не комітиш `Debug/`**, пишеш зрозумілі повідомлення комітів і можеш пояснити, чому проєкт збирається в колеги. Це перше, що бачить рекрутер, відкриваючи твій GitHub |

## 1. Мотивація: «у мене працює»

Уяви ситуацію. Через пів року ти відкриваєш свій GitHub на співбесіді, інженер клонує `curve-tracer`, імпортує в CubeIDE — і бачить одне з трьох:

1. Помилку збірки: немає linker script або папки `Drivers/`.
2. 400 змінених файлів у кожному коміті, бо в репозиторії лежить `Debug/` з `.o`, `.elf`, `.map`.
3. Історію комітів `update`, `fix`, `asdf`, `final2`.

Усі три — сигнал «немає досвіду командної роботи». Їх легко уникнути, якщо з першого тижня розуміти, **що саме генерує кожен інструмент** і **що з цього є твоїм кодом**.

У Embedded ця проблема гостріша, ніж у вебі: частину коду пише генератор (CubeMX), частину — ти, частину — компілятор, а IDE ще й зберігає свої налаштування поруч. Якщо не розділяти ці шари, Git перетворюється на смітник.

## 2. Маршрут проходження

!!! abstract "Порядок роботи"
    1. Прочитай цей конспект до розділу 5 (20 хв).
    2. Обов'язкові джерела з розділу 9 (≈ 40 хв).
    3. Практика: розділи 6 і 7 (≈ 80 хв).
    4. Самоперевірка: розділ 8. Відповіді напиши в гілці модуля M0, я перевірю.

## 3. Три шари STM32-проєкту

### 3.1. Звідки береться кожен файл { #file-origins }

```mermaid
flowchart LR
    MX["STM32CubeMX<br/>файл .ioc"] -- "GENERATE CODE" --> GEN["Згенерований код<br/>Core/, Drivers/,<br/>startup, linker script"]
    YOU["Ти<br/>USER CODE блоки,<br/>власні .c/.h"] --> SRC
    GEN --> SRC["Вихідний код проєкту"]
    SRC -- "Build (GCC)" --> ART["Debug/ або Release/<br/>.o .d .su .elf .map .bin .hex"]
    IDE["STM32CubeIDE<br/>(Eclipse CDT)"] -.-> META[".project, .cproject,<br/>.settings/, *.launch"]
    IDE -.-> WS["Workspace<br/>.metadata/"]
    ART -- "ST-LINK / SWD" --> MCU["STM32F407"]
```

Розділимо файли на чотири групи:

| Група | Приклади | Хто створює | Чи комітити |
|---|---|---|---|
| **Конфігурація заліза** | `*.ioc` | Ти в CubeMX | **Так** — це «джерело істини» для пінів і тактування |
| **Вихідний код** | `Core/Inc/*.h`, `Core/Src/*.c`, startup `*.s`, linker script `*.ld` | CubeMX + ти | **Так** |
| **Бібліотеки виробника** | `Drivers/CMSIS/`, `Drivers/STM32F4xx_HAL_Driver/` | CubeMX копіює з пакета STM32CubeF4 | Зазвичай **так** (див. 3.3) |
| **Опис проєкту для IDE** | `.project`, `.cproject` | CubeMX / CubeIDE | **Так** — без них проєкт не імпортується з налаштуваннями збірки |
| **Особисті налаштування IDE** | `.settings/`, `*.launch` | CubeIDE | Залежить від домовленості в команді |
| **Артефакти збірки** | `Debug/`, `Release/` | Компілятор | **Ні** — їх завжди можна відтворити |
| **Workspace** | `.metadata/` | CubeIDE | **Ні** — це твоє робоче місце, не проєкт |

Ключові терміни:

- **Workspace** (робоча область) — папка, де CubeIDE зберігає свій стан і список відкритих проєктів (`.metadata/`). Посібник UM2609, розділ 1.6 «Workspaces and projects», розрізняє workspace і project: проєкт — це окрема папка з файлами. Workspace **не повинен** бути всередині репозиторію.
- **Project** (проєкт) — папка з `.project` (опис Eclipse-проєкту) і `.cproject` (налаштування збірки CDT: опції компілятора, include paths, defines, build configurations).
- **Build configuration** — набір опцій збірки (`Debug` з `-O0 -g3`, `Release` з оптимізацією). Кожна конфігурація збирає результат у папку з тією ж назвою.
- **Build artifacts** — усе, що компілятор може створити заново з вихідного коду.

!!! warning "Linker script — не артефакт"
    Файл `STM32F407VGTX_FLASH.ld` (точна назва — у твоєму проєкті) створюється **лише один раз** під час створення проєкту. Співробітник ST у [гілці форуму про .gitignore](https://community.st.com/t5/stm32cubeide-mcus/standard-gitignore-project-setup-for-sharing-stm32cube-projects/td-p/625329) пише, що linker file «definitely necessary» і без нього збірка падає. Шаблон `*.ld` у `.gitignore` — класична помилка.

### 3.2. Що змінюється в CubeIDE 2.x

Ти вже працюєш за [офіційним workflow CubeIDE 2.0](https://community.st.com/t5/stm32-mcus/stm32cubeide-2-0-0-workflow-tutorial/ta-p/864831): CubeMX — окрема програма, вона генерує проєкт з **Toolchain: STM32CubeIDE**, а CubeIDE його **імпортує** (`File → STM32 Project Create/Import`). Після змін у CubeMX — повторна генерація і `File → Refresh` (F5) у CubeIDE.

Наслідок для Git: **розташування `.project` і `.cproject` залежить від налаштувань генерації** у CubeMX (Project Manager). Вони можуть лежати в корені проєкту або в окремій підпапці (у коментарях до того самого туторіалу користувачі описують підпапку `STM32CubeIDE/`). Тому в практиці ти не копіюватимеш чужий `.gitignore`, а **спершу дослідиш дерево власного проєкту**.

### 3.3. Спірні файли: інженерне рішення, а не правило

Тут немає єдиної «правильної» відповіді — є аргументи. Ось що кажуть джерела (усі перевірено 29.11.2026):

| Файл | За «комітити» | За «ігнорувати» |
|---|---|---|
| `Drivers/` | Це частина прошивки, яку ти фактично зашиваєш; без неї клон не збереться (Pavel A., [форум ST](https://community.st.com/t5/stm32cubeide-mcus/gitignore-in-cubeide-what-files-do-you-like-to-ignore/td-p/219061)) | Можна відтворити з пакета STM32CubeF4; займає місце |
| `.mxproject` | Допомагає імпорту (TDK, [форум ST](https://community.st.com/t5/stm32-mcus-products/what-are-the-important-files-to-push-to-git/td-p/158041)) | Створює конфлікти, CubeMX відтворює його (Pavel A., там само) |
| `.settings/` | Однакове форматування коду для всієї команди | Особисті налаштування користувача (там само) |
| `*.launch` | Спільні debug configurations | Часто специфічні для одного розробника (співробітник ST, [гілка 3.1](https://community.st.com/t5/stm32cubeide-mcus/standard-gitignore-project-setup-for-sharing-stm32cube-projects/td-p/625329)) |

!!! tip "Критерій для рішення"
    Постав собі одне запитання: **«Чи збереться і прошиється проєкт, якщо інша людина зробить `git clone` і імпортує його в чистий workspace?»** Усе, без чого відповідь «ні», — комітиш. Усе, що створюється автоматично під час збірки, — ігноруєш.

### 3.4. Блоки `USER CODE` і Git

Правила `USER CODE` уже є у [твоєму конспекті](STM32Cube.md) (крок 5). Додамо погляд з боку Git:

- Після кожної зміни в `.ioc` CubeMX **переписує** згенеровані файли. Код поза `USER CODE` зникне — і Git це покаже в `git diff` як видалені рядки. Тобто Git — твоя страховка від CubeMX.
- Комітуй **`.ioc` і перегенерований код разом, в одному коміті**. Інакше в історії буде стан, де конфігурація не відповідає коду.
- Перед генерацією робочий каталог має бути чистим (`git status` без змін). Тоді `git diff` після генерації показує **рівно те, що змінив CubeMX**.

## 4. Git для Embedded: що додається до твоєї бази

Твій рівень Git — 3, тому тут лише те, що специфічне для проєктів мікроконтролерів.

### 4.1. Структура репозиторію і workspace

```text
C:\dev\
├── stm32-workspace\          # CubeIDE workspace: .metadata\, НЕ в Git
└── Learning-embedded\
    ├── embedded-notes\       # репозиторій конспектів (вже є)
    ├── embedded-exercises\   # новий: вправи з уроків
    │   ├── README.md
    │   ├── .gitignore
    │   ├── .gitattributes
    │   └── f407-gpio-led-button\   # один CubeIDE-проєкт = одна підпапка
    └── curve-tracer\         # новий: портфоліо-проєкт
```

!!! note "Чому workspace окремо"
    Один workspace може відкривати проєкти з різних репозиторіїв. Якщо `.metadata/` лежить у репозиторії, кожен запуск IDE змінює десятки файлів, а на іншому ПК workspace не відкриється коректно.

Шлях `stm32-workspace` — лише приклад; обери свій, головне — поза репозиторіями.

### 4.2. Line endings на Windows

Ти працюєш на Windows (CRLF), а GitHub Actions і більшість інструментів — на Linux (LF). Щоб не отримати коміт, де «змінено» кожен рядок, GitHub радить ([Configuring Git to handle line endings](https://docs.github.com/en/get-started/getting-started-with-git/configuring-git-to-handle-line-endings)):

- глобально на Windows: `git config --global core.autocrlf true`;
- у корені репозиторію файл `.gitattributes`, який **перекриває** `core.autocrlf` для всіх учасників. Мінімальний рядок — `* text=auto`.

Твоє завдання в практиці — прочитати сторінку і вирішити, які ще типи файлів варто явно позначити (наприклад, бінарні `*.png`, `*.pdf` у `docs/`).

### 4.3. Повідомлення комітів: Conventional Commits

[Conventional Commits 1.0.0](https://www.conventionalcommits.org/uk/v1.0.0/) (є українською) задає формат:

```text
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

- `feat` — нова функціональність, `fix` — виправлення помилки (це два типи зі специфікації).
- Специфікація згадує й інші поширені типи: `build`, `chore`, `ci`, `docs`, `style`, `refactor`, `perf`, `test`.
- `BREAKING CHANGE:` у footer або `!` після типу — несумісна зміна (наприклад, змінився формат протоколу характеріографа).

Приклади в контексті Embedded:

```text
feat(gpio): toggle LED on user button press
fix(adc): use correct sampling time for channel 1
chore(cubemx): enable USART2 and regenerate code
docs: add wiring diagram to README
build: add Release configuration with -O2
```

Scope (`gpio`, `adc`, `cubemx`) — твій вибір; головне — бути послідовною.

Класична стаття [How to Write a Git Commit Message](https://cbea.ms/git-commit/) (Chris Beams) пояснює **сім правил** доброго повідомлення: тема до 50 символів, наказовий спосіб («add», а не «added»), без крапки в кінці, тіло пояснює *що* і *чому*, а не *як*.

!!! question "Знайди суперечність"
    Одне з семи правил Chris Beams суперечить звичному стилю Conventional Commits. Яке? Як ти вирішиш це у своїх репозиторіях? (Це запитання є і в самоперевірці.)

### 4.4. Гілки для уроків

Пропонована модель для `embedded-exercises` — проста **feature branch workflow** ([Pro Git, 3.4](https://git-scm.com/book/uk/v2/%d0%93%d0%b0%d0%bb%d1%83%d0%b6%d0%b5%d0%bd%d0%bd%d1%8f-%d0%b2-git-%d0%9f%d1%80%d0%be%d1%86%d0%b5%d1%81%d0%b8-%d1%80%d0%be%d0%b1%d0%be%d1%82%d0%b8-%d0%b7-%d0%b3%d1%96%d0%bb%d0%ba%d0%b0%d0%bc%d0%b8)):

```mermaid
gitGraph
    commit id: "chore: initial structure"
    commit id: "feat: import F407 GPIO project"
    branch lesson-0-2-debugger
    checkout lesson-0-2-debugger
    commit id: "feat: blink via ODR"
    commit id: "docs: notes on SFR view"
    checkout main
    merge lesson-0-2-debugger
    branch lesson-1-2-bitwise
    checkout lesson-1-2-bitwise
    commit id: "feat: bit helpers"
```

- `main` завжди збирається.
- Кожен урок — окрема гілка (`lesson/0-2-debugger` або інша схема, яку ти обереш).
- Злиття — через **Pull Request на GitHub**, навіть якщо ти єдина учасниця: PR — це місце для self-review і для мого code review, і так виглядає реальна робота в команді.

У `curve-tracer` (розділ 5.2 навчальної програми) гілки називатимуться за функціями: `feature/adc-dma`, `fix/...`, а версії позначатимуться тегами `v0.1`…`v1.0`.

## 5. Embedded Notes у цьому процесі

Твої три репозиторії мають різні ролі:

| Репозиторій | Мова | Для кого | Що в ньому |
|---|---|---|---|
| `embedded-notes` | українська | ти | конспекти, висновки, шпаргалки; сайт на GitHub Pages |
| `embedded-exercises` | англійська (код, README) | ти + рецензент | невеликі проєкти-вправи з уроків |
| `curve-tracer` | англійська | роботодавець | портфоліо-проєкт: код, схеми, документація, результати |

Правило: **код живе у вправах або в `curve-tracer`, а не в конспектах**. У конспекті — короткий фрагмент і посилання на коміт або файл на GitHub. Так конспект не застаріває, коли ти виправляєш код.

Перед `push` у `embedded-notes` запускай `mkdocs serve` і переглядай сторінку локально: зламаний відступ в admonition або Mermaid видно одразу.

## 6. Практика

### 6.1. Експеримент: анатомія власного проєкту (20 хв) { #practice-file-map }

**Мета:** скласти карту файлів твого GPIO-проєкту F407 замість того, щоб довіряти чужому `.gitignore`.

1. Знайди папку проєкту LED + кнопка (де вона зараз лежить?). Зроби **копію** для експерименту.
2. Виконай у копії `Project → Clean` у CubeIDE, потім закрий IDE.
3. Подивись дерево файлів, включно з прихованими (`dir /a /s` або `Get-ChildItem -Force -Recurse` у PowerShell, або Git Bash `find . -maxdepth 3`).
4. Заповни таблицю для **кожного** файлу й папки верхнього рівня та `Core/`:

    | Шлях | Хто створив | Що станеться, якщо видалити | Комітити? |
    |---|---|---|---|
    | `...` | | | |

5. Збери проєкт (Build). Знову подивись дерево: що з'явилося? Де лежить `.elf`? Який у нього розмір і чим він відрізняється від розміру `.bin`?
6. Відкрий `.cproject` текстовим редактором і знайди в ньому рядок з опцією оптимізації або include path. Що це тобі каже про роль цього файлу?

**Критерій успіху:** у таблиці немає рядків «не знаю», а для кожного «ні» є пояснення, як файл відтворюється.

### 6.2. Рівень 1 — закріплення: `embedded-exercises` (30 хв) { #practice-exercises-repo }

!!! tip "Довідка"
    Синтаксис, два корені і перевірка — у нотатці [.gitignore і .gitattributes](../git/gitignore-gitattributes.md).

1. Створи репозиторій `embedded-exercises` (локально і на GitHub).
2. Склади **власний** `.gitignore`. Відправна точка — офіційний шаблон [github/gitignore: Global/STM32CubeIDE.gitignore](https://github.com/github/gitignore/blob/main/Global/STM32CubeIDE.gitignore). Не копіюй бездумно: для кожного рядка додай коментар англійською, **чому** він там. Перевір, чи покриває шаблон `.metadata/` (якщо workspace раптом опиниться поруч).
3. Додай `.gitattributes` (розділ 4.2).
4. Перенеси GPIO-проєкт F407 у підпапку `f407-gpio-led-button/`.
5. Перед першим комітом виконай `git status --ignored` і переконайся, що в списку ігнорованих лише те, що ти задумала.
6. Перші коміти — у форматі Conventional Commits. README англійською: що за вправи, яка плата, як імпортувати проєкт у CubeIDE 2.x.

**Критерій успіху:** `git ls-files` не містить жодного `.o`, `.elf`, `Debug/`; README пояснює, як зібрати проєкт.

### 6.3. Рівень 2 — інженерна практика: перевірка відтворюваності (20 хв) { #practice-clone-rebuild }

Це головний тест уроку.

1. Клонуй `embedded-exercises` з GitHub у **нову** папку (наприклад, `C:\temp\clone-test`).
2. Відкрий **новий порожній workspace** у CubeIDE і імпортуй проєкт з клону.
3. Збери і проший Discovery. LED і кнопка мають працювати.
4. Якщо щось не так — це знахідка, а не провал: з'ясуй, якого файлу бракує, виправ `.gitignore`, коміт `fix: ...`, повтори.

**Критерій успіху:** проєкт з чистого клону збирається без ручних правок і працює на платі. Запиши, скільки ітерацій знадобилося і що саме виправляла.

!!! info "Експеримент з CubeMX + `git diff` (бонус, 10 хв)"
    У гілці `experiment/regenerate` зміни в `.ioc` щось дрібне (наприклад, назву User Label піна LED), перегенеруй код і подивись `git diff --stat`, а потім `git diff Core/Src/main.c`. Які файли зачепив CubeMX? Чи вижив твій код у `USER CODE`? Гілку потім можна видалити без злиття.

### 6.4. Рівень 3 — професійний виклик: репозиторій `curve-tracer` (30 хв) { #practice-project-repo }

Вимоги свідомо неповні — частину рішень приймаєш ти.

1. Створи репозиторій `curve-tracer` за структурою з розділу 5.2 навчальної програми. Прошивки ще немає, тому створи лише те, що має сенс зараз. Подумай: як зберегти в Git порожню папку і чи це взагалі потрібно?
2. `README.md` англійською: problem statement (2–3 речення: що таке характеріограф і навіщо), planned features, target hardware (STM32G431), status: *planning*. Без вигаданих характеристик — лише те, що вже вирішено.
3. Обери **ліцензію** і поясни вибір одним реченням у коміті. Для навчального портфоліо поширені MIT, Apache-2.0, GPL-3.0 — подумай, яка з них підходить, якщо колись захочеш, щоб твій код використовувала компанія.
4. `CHANGELOG.md` — подивись формат [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) і створи заготовку з розділом `[Unreleased]`.
5. Той самий `.gitignore` для CubeIDE + записи для Python (`host/`) — бо в M8 там буде GUI. Які це записи?
6. На GitHub створи **issues** для етапів CT-A і CT-B (назви й короткий опис англійською).

**Критерій успіху:** незнайомий інженер за 30 секунд на сторінці репозиторію розуміє, що це за проєкт і на якому він етапі; у репозиторії немає порожніх «заглушок» без змісту.

## 7. Типові помилки

| Помилка | Симптом | Як діагностувати | Як запобігти |
|---|---|---|---|
| Закомічено `Debug/` | Кожен коміт змінює десятки бінарних файлів, конфлікти злиття | `git ls-files Debug` | `.gitignore` до першого коміту; якщо вже закомічено — `git rm -r --cached Debug` |
| `*.ld` у `.gitignore` | Клон не збирається: linker script not found | Тест відтворюваності (6.3) | Знати, що `.ld` генерується лише при створенні проєкту |
| Workspace у репозиторії | `.metadata/` у `git status` після кожного запуску IDE | `git status` | Окремий workspace поза репозиторіями |
| Код поза `USER CODE` | Після генерації в CubeMX код зник | `git diff` після генерації | Чистий `git status` перед генерацією |
| `.ioc` і код у різних комітах | Стан історії, де конфігурація не відповідає коду | `git log --stat` | Один коміт: `chore(cubemx): ...` |
| CRLF/LF-шум | Diff показує зміну кожного рядка | `git diff` показує `^M` | `.gitattributes` з `* text=auto` |
| Абсолютні шляхи в налаштуваннях збірки | Збирається лише на твоєму ПК | Тест 6.3 у іншій папці | Не додавати include paths вручну через `C:\...`; перевіряти `.cproject` у diff |

!!! bug "Знайди помилки"
    Колега надіслав такий `.gitignore` для CubeIDE-проєкту. Знайди щонайменше три проблеми і поясни наслідки кожної:

    ```gitignore
    Debug/
    *.ld
    .project
    .cproject
    Drivers/
    *.ioc
    ```

## 8. Самоперевірка і підготовка до співбесіди

!!! note "Як працювати з запитаннями"
    Відповіді не наведені навмисно. Напиши свої відповіді в гілці модуля M0 (можна коротко, своїми словами) — я перевірю і дам зворотний зв'язок. Запитання позначені **[EN]** відповідай англійською: так звучатимуть запитання на співбесіді.

**Самоперевірка**

1. Чим workspace відрізняється від project у CubeIDE? Чому workspace не повинен бути в репозиторії?
2. Назви три файли, без яких проєкт CubeIDE не збереться після клонування.
3. Чому linker script не можна ігнорувати, а `.elf` — треба?
4. Що станеться з кодом, написаним у `main.c` поза блоками `USER CODE`, після повторної генерації? Як Git допоможе це помітити?
5. Яке правило Chris Beams суперечить стилю Conventional Commits і як ти розв'язала цю суперечність?
6. Навіщо `.gitattributes`, якщо можна налаштувати `core.autocrlf`?

**Запитання співбесіди**

7. **[EN]** Which files of an STM32CubeIDE project do you keep under version control, and why?
8. **[EN]** How do you make sure that a firmware project builds on a colleague's machine or on a CI server?
9. **[EN]** Would you commit vendor HAL drivers to the repository? What are the alternatives? (Підказка: подивись, що Pavel A. пише про git submodules.)
10. **[EN]** What is in a `.map` file, and why might you want to archive it for a release even though you do not commit it?
11. Практичне: колега закомітив `Debug/` пів року тому, репозиторій важить 200 МБ. Що робитимеш зараз і що — щоб це не повторилося? (Подумай, чи достатньо `git rm --cached`.)

## 9. Джерела

Усі безкоштовні, перевірені 29.11.2026.

**Обов'язкові**

| Ресурс | Джерело, мова | Що опрацювати | Час |
|---|---|---|---|
| [Standard GitIgnore / Project Setup for Sharing STM32Cube Projects](https://community.st.com/t5/stm32cubeide-mcus/standard-gitignore-project-setup-for-sharing-stm32cube-projects/td-p/625329) | ST Community, EN | Відповіді співробітника ST (позначка *ST Employee*) про `.project`, `.cproject`, `.ioc`, linker file; дискусію про `*.ld` | 10 хв |
| [Global/STM32CubeIDE.gitignore](https://github.com/github/gitignore/blob/main/Global/STM32CubeIDE.gitignore) | GitHub, EN | Увесь файл, критично | 5 хв |
| [Conventional Commits 1.0.0](https://www.conventionalcommits.org/uk/v1.0.0/) ([англійською](https://www.conventionalcommits.org/en/v1.0.0/)) | conventionalcommits.org, UK/EN | Розділи «Підсумок», «Приклади», «Специфікація» | 15 хв |
| [Configuring Git to handle line endings](https://docs.github.com/en/get-started/getting-started-with-git/configuring-git-to-handle-line-endings) | GitHub Docs, EN | Вкладка Windows, розділ про `.gitattributes` | 10 хв |

**Додаткові (вибірково)**

| Ресурс | Джерело, мова | Що опрацювати |
|---|---|---|
| [Pro Git, розділ 3 «Галуження в git»](https://git-scm.com/book/uk/v2/%d0%93%d0%b0%d0%bb%d1%83%d0%b6%d0%b5%d0%bd%d0%bd%d1%8f-%d0%b2-git-%d0%93%d1%96%d0%bb%d0%ba%d0%b8-%d1%83-%d0%ba%d1%96%d0%bb%d1%8c%d0%ba%d0%be%d1%85-%d1%81%d0%bb%d0%be%d0%b2%d0%b0%d1%85) ([англійською](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell)) | git-scm.com, UK/EN | Повторення: 3.4 «Процеси роботи з гілками», 3.5 «Віддалені гілки» |
| [How to Write a Git Commit Message](https://cbea.ms/git-commit/) | Chris Beams, EN | Сім правил |
| [What are the important files to push to git?](https://community.st.com/t5/stm32-mcus-products/what-are-the-important-files-to-push-to-git/td-p/158041) і [Gitignore in CubeIDE](https://community.st.com/t5/stm32cubeide-mcus/gitignore-in-cubeide-what-files-do-you-like-to-ignore/td-p/219061) | ST Community, EN | Аргументи щодо `.mxproject`, `.settings`, `Drivers/` |
| [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) ([українською](https://keepachangelog.com/uk/1.1.0/)) | keepachangelog.com, EN/UK | Розділ `[Unreleased]` і типи змін (Added, Changed, Fixed…) — для `CHANGELOG.md` у `curve-tracer` |
| [UM2609 STM32CubeIDE user guide](https://www.st.com/resource/en/user_manual/um2609-stm32cubeide-user-guide-stmicroelectronics.pdf) | ST, EN | Розділ 1.6 «Workspaces and projects»; розділ 2.1 про створення та імпорт проєктів |
| [STM32CubeIDE basics MOOC](https://www.st.com/content/st_com/en/support/learning/stm32-education/stm32-moocs/STM32CubeIDE_basics_MOOC.html) | ST, EN, відео | Відео «Projects management within STM32CubeIDE workspace». Курс знято на CubeIDE 1.x з вбудованим CubeMX і NUCLEO-G071RB, тож меню відрізняються від твоєї 2.x |

!!! note "Уточнення до програми"
    У програмі для цього уроку вказано, що MOOC містить відео про repository management. Під час перевірки з'ясувалося, що «Repository management within STM32CubeIDE» стосується **пакетів бібліотек STM32Cube**, а не Git. Тому MOOC перенесено в додаткові джерела, а основними стали матеріали ST Community і GitHub.

## 10. Підсумок

- STM32-проєкт складається з конфігурації (`.ioc`), вихідного коду, бібліотек, опису проєкту для IDE, особистих налаштувань і артефактів збірки. Комітиш перші чотири групи, ігноруєш артефакти, про особисті налаштування домовляєшся.
- Критерій правильного `.gitignore` — успішна збірка і прошивка з чистого клону в чистому workspace.
- `.ioc` і перегенерований код — в одному коміті; перед генерацією — чистий `git status`.
- Історія комітів у форматі Conventional Commits і робота через гілки та PR — те, що роботодавець бачить на твоєму GitHub.

### Терміни

| Українською | English |
|---|---|
| робоча область | workspace |
| відтворюваний проєкт | reproducible project |
| артефакти збірки | build artifacts |
| конфігурація збірки | build configuration |
| сценарій компонувальника | linker script |
| кінці рядків | line endings (CRLF / LF) |
| запит на злиття | pull request (PR) |
| рецензування коду | code review |

### Чекліст засвоєння

- [ ] Я можу пояснити роль кожного файлу верхнього рівня свого CubeIDE-проєкту
- [ ] `embedded-exercises` з GPIO-проєктом на GitHub, без артефактів збірки
- [ ] Проєкт з чистого клону зібрано і прошито на Discovery
- [ ] `curve-tracer` створено: README, LICENSE, CHANGELOG, `.gitignore`, issues для CT-A і CT-B
- [ ] Коміти в обох репозиторіях — у форматі Conventional Commits
- [ ] Відповіді на запитання розділу 8 надіслано на перевірку

### Повторення попередніх тем

Перечитай свій конспект [Світлодіод та кнопка](GPIO-digital-LED-button.md) і запиши в README вправи англійською: який пін у LED, який у кнопки, яка підтяжка (pull-up/pull-down) і **звідки ти це знаєш** (схема плати UM1472 чи CubeMX?).

### Зв'язок з наступним уроком

В уроці 0.2 ти відкриєш цей самий проєкт з `embedded-exercises` у налагоджувачі, в гілці `lesson/0-2-debugger`, і вперше зміниш регістр `GPIOD->ODR` без жодного рядка коду.

### Застосування в характеріографі

Сьогодні з'являється репозиторій `curve-tracer` — головний елемент портфоліо. Усі наступні етапи (CT-A — технічне завдання в тижні 5–6, далі v0.1…v1.0) живуть у ньому як issues, гілки, PR і теги. Чим охайніша історія з першого коміту, тим переконливіше проєкт виглядатиме на співбесіді.

---
icon: material/source-commit
---

# Повідомлення комітів: мінімум, який треба знати

<div class="article-meta" markdown="block">

**Створено:** 2026-11-29  
**Пов'язаний урок:** [Урок 0.1. Робочий процес CubeIDE + Git](../stm32/cubeide-git-workflow.md)

</div>

!!! abstract "Коротко"
    ```text
    <type>(<scope>): <description>
    ```
    Тип — одне з чотирьох слів. Опис — дієслово в наказовому способі + що саме змінено.

Формат — [Conventional Commits 1.0.0](https://www.conventionalcommits.org/uk/v1.0.0/) (є українською).

## 1. Рецепт на 3 кроки { #recipe }

### Крок 1. Тип: одне з чотирьох слів

| Тип | Коли | Приклад |
|---|---|---|
| `feat` | змінилося, **що робить прошивка** (нова функція) | `feat(gpio): add F407 LED and button project` |
| `fix` | **виправлено помилку** — щось працювало неправильно | `fix(adc): use correct sampling time for channel 1` |
| `docs` | документація, README, коментарі | `docs: add wiring diagram to README` |
| `chore` | **службове**: налаштування, структура, конфіги, `.gitignore` | `chore: add .gitignore and .gitattributes` |

Специфікація згадує й інші типи (`build`, `ci`, `refactor`, `test`, `perf`, `style`), але для старту вистачає цих чотирьох.

### Крок 2. Опис: «If applied, this commit will…»

Подумки почни речення з *If applied, this commit will…* і продовж його описом. Це автоматично дає **наказовий спосіб**: `add`, а не `added` / `adds`. Прийом зі статті Chris Beams [How to Write a Git Commit Message](https://cbea.ms/git-commit/).

- ✅ If applied, this commit will **add F407 LED and button project**
- ❌ If applied, this commit will **project added**

### Крок 3. Конкретика: зрозуміло через пів року?

Уяви, що через пів року бачиш лише цей рядок у `git log --oneline` серед 200 інших. Зрозуміло, **що саме** змінено?

- ❌ `feat: project added` — який проєкт? яка плата?
- ✅ `feat(gpio): add F407 LED and button project`

**Scope** у дужках (`gpio`, `adc`, `cubemx`) — необов'язковий: каже, *якої частини* проєкту стосується зміна.

## 2. Правила-мастхев

- [ ] Тип — з таблиці, не вигаданий (`setup:` ❌ → `chore:` ✅).
- [ ] Дієслово одразу після двокрапки, у наказовому способі (`add`, `fix`, `remove`, `update`).
- [ ] `fix` — лише коли **щось було зламано**. Додала правила чи файли — це не `fix`.
- [ ] Назви файлів — **точно як на диску**. Копіюй з виводу `git status`, не друкуй вручну (`.gitattributes`, не `.gitatribute`).
- [ ] Один коміт — одна логічна зміна (окремо `.gitignore`, окремо проєкт).
- [ ] Без крапки в кінці; коротко (орієнтир — до 50 символів у темі).

## 2a. Тема і тіло коміту

| GitHub Desktop | Git | Що писати |
|---|---|---|
| **Summary** | тема (subject) | коротко, що зроблено: `docs: add README` |
| **Description** | тіло (body) | необов'язково: подробиці, *що* і *чому*, якщо з теми не очевидно |

У терміналі тіло додається другим `-m` (кожне `-m` — окремий абзац):

```text
git commit -m "docs: add README" -m "Describe repository purpose, hardware, build steps and the first GPIO exercise."
```

Тіло потрібне, коли зміна неочевидна: наприклад, *чому* змінено підтяжку кнопки, з посиланням на схему.

## 3. Як виправити повідомлення

Поки коміт **ще не відправлено на GitHub** (`push` не було):

```text
git commit --amend -m "chore: ..."
```

`--amend` переписує **останній** коміт.

!!! warning "Після push — не переписувати"
    Якщо коміт уже на GitHub, `--amend` змінить історію, і для відправки знадобиться force push. У спільних репозиторіях так не роблять: просто будь уважнішою в наступному коміті.

## 4. Мої приклади: було → стало

| Було | Що не так | Стало |
|---|---|---|
| `setup: gitignore and gitatribute added` | нестандартний тип, минулий час, помилка в назві файлу | `chore: add .gitignore and .gitattributes` |
| `feat: project added` | минулий час, незрозуміло, який проєкт | `feat(gpio): add F407 LED and button project` |
| `feat: gpio training project add` | дієслово в кінці | `feat(gpio): add F407 LED and button project` |
| `chore: fix .gitartubute` | `fix` без помилки, назва файлу з помилкою, незрозуміло що змінено | `chore: add .s, .ld, .ioc setup in .gitattributes` |
| `f407-gpio-led-button: add button controll` | довгий scope, орфографія, незрозуміло, що робить кнопка | `feat(gpio): cycle through LEDs while button is pressed` |

## 5. Корисні вирази англійською

| Українською | English |
|---|---|
| по черзі перемикати (перебирати) LED | cycle through LEDs |
| поки кнопку натиснуто | while button is pressed |
| при натисканні кнопки | on button press |
| перейти до наступного LED | switch to next LED |

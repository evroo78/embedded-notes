---
icon: material/book-open-variant-outline
---

# Вступ до Git: база для новачків

<div class="article-meta" markdown="block">

**Створено:** 2026-12-06  
**Пов'язаний урок:** [Урок 0.1. Робочий процес CubeIDE + Git](../stm32/cubeide-git-workflow.md)

</div>

!!! abstract "Коротко"
    - **Git** — система контролю версій (version control system, VCS): зберігає історію змін файлів проєкту.
    - Кожен **коміт** (commit) — знімок (snapshot) проєкту, до якого можна повернутися.
    - Файл проходить шлях: **робоча папка → staging area → репозиторій**.
    - **GitHub** — сервіс, де зберігається копія репозиторію. Git ≠ GitHub.

## 1. Навіщо Git в Embedded

- Прошивка перестала працювати після змін → `git diff` показує, **що саме** змінилося з останньої робочої версії.
- CubeMX перегенерував код → видно, які файли він зачепив.
- Роботодавець дивиться на GitHub: **історія комітів** показує, як ти працюєш.

## 2. Основні поняття

| Термін | Що це |
|---|---|
| **Repository** (репозиторій, сховище) | папка проєкту + прихована папка `.git` з усією історією |
| **Working tree** (робоча папка) | файли, які ти бачиш і редагуєш |
| **Staging area** / **index** | «чернетка» наступного коміту: що саме в нього увійде |
| **Commit** (коміт) | збережений знімок з автором, датою і повідомленням |
| **Branch** (гілка) | окрема лінія комітів; основна зазвичай `main` |
| **Remote** (віддалене сховище) | копія репозиторію на сервері, зазвичай з назвою `origin` |
| **Clone** | повна копія чужого/свого віддаленого репозиторію на комп'ютер |
| **Push / Pull** | відправити коміти на remote / забрати нові коміти з remote |

## 3. Три стани файлу

```mermaid
flowchart LR
    W["Working tree<br/>змінені файли"] -- "git add" --> S["Staging area<br/>підготовлено"]
    S -- "git commit" --> R["Repository (.git)<br/>збережено"]
    R -- "git push" --> G["Remote (GitHub)"]
    G -- "git pull" --> W
```

Чому є проміжний крок `add`: можна змінити 5 файлів, а закомітити лише 2, що стосуються однієї логічної зміни. Детально — [Pro Git 1.5 «Три стани»](https://git-scm.com/book/uk/v2/%d0%92%d1%81%d1%82%d1%83%d0%bf-%d0%a2%d1%80%d0%b8-%d1%81%d1%82%d0%b0%d0%bd%d0%b8).

## 4. Одноразове налаштування

Git підписує кожен коміт твоїм ім'ям і email. Налаштовується один раз на комп'ютері:

```text
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
git config --list
```

!!! tip "Email і GitHub"
    Якщо не хочеш показувати свою пошту в публічних комітах, GitHub дає адресу виду `...@users.noreply.github.com` (Settings → Emails). Покроково — у нотатці [Пошта в комітах](commit-email-privacy.md).

Джерело: [Pro Git 1.8 «Початкове налаштування Git»](https://git-scm.com/book/uk/v2/%d0%92%d1%81%d1%82%d1%83%d0%bf-%d0%9f%d0%be%d1%87%d0%b0%d1%82%d0%ba%d0%be%d0%b2%d0%b5-%d0%bd%d0%b0%d0%bb%d0%b0%d1%88%d1%82%d1%83%d0%b2%d0%b0%d0%bd%d0%bd%d1%8f-Git).

## 5. Базовий цикл роботи

```text
git init                   # зробити поточну папку репозиторієм (один раз)
# або
git clone <url>            # скопіювати існуючий репозиторій з GitHub

git status                 # що змінено? що в staging? — найчастіша команда
git diff                   # що саме змінено (ще не в staging)
git add main.c             # додати файл у staging
git add .                  # додати всі зміни в поточній папці (перевір status!)
git commit -m "feat(gpio): add button handling"
git log --oneline          # коротка історія комітів
git push                   # відправити коміти на GitHub
git pull                   # забрати зміни з GitHub
```

!!! warning "Звичка №1: `git status` перед `add` і перед `commit`"
    Більшість помилок новачка (закомітила `Debug/`, забула файл, закомітила не те) видно в `git status` заздалегідь.

Детально: [Pro Git 2.1 «Створення Git-сховища»](https://git-scm.com/book/uk/v2/%d0%9e%d1%81%d0%bd%d0%be%d0%b2%d0%b8-Git-%d0%a1%d1%82%d0%b2%d0%be%d1%80%d0%b5%d0%bd%d0%bd%d1%8f-Git-%d1%81%d1%85%d0%be%d0%b2%d0%b8%d1%89%d0%b0), [2.2 «Запис змін до репозиторія»](https://git-scm.com/book/uk/v2/%d0%9e%d1%81%d0%bd%d0%be%d0%b2%d0%b8-Git-%d0%97%d0%b0%d0%bf%d0%b8%d1%81-%d0%b7%d0%bc%d1%96%d0%bd-%d0%b4%d0%be-%d1%80%d0%b5%d0%bf%d0%be%d0%b7%d0%b8%d1%82%d0%be%d1%80%d1%96%d1%8f), [2.3 «Перегляд історії комітів»](https://git-scm.com/book/uk/v2/%d0%9e%d1%81%d0%bd%d0%be%d0%b2%d0%b8-Git-%d0%9f%d0%b5%d1%80%d0%b5%d0%b3%d0%bb%d1%8f%d0%b4-%d1%96%d1%81%d1%82%d0%be%d1%80%d1%96%d1%97-%d0%ba%d0%be%d0%bc%d1%96%d1%82%d1%96%d0%b2), [2.5 «Взаємодія з віддаленими сховищами»](https://git-scm.com/book/uk/v2/%d0%9e%d1%81%d0%bd%d0%be%d0%b2%d0%b8-Git-%d0%92%d0%b7%d0%b0%d1%94%d0%bc%d0%be%d0%b4%d1%96%d1%8f-%d0%b7-%d0%b2%d1%96%d0%b4%d0%b4%d0%b0%d0%bb%d0%b5%d0%bd%d0%b8%d0%bc%d0%b8-%d1%81%d1%85%d0%be%d0%b2%d0%b8%d1%89%d0%b0%d0%bc%d0%b8).

## 6. Термінал, GitHub Desktop, вебінтерфейс GitHub

| Інструмент | Плюс | Мінус |
|---|---|---|
| Термінал (Git Bash, PowerShell) | видно, що відбувається; так питають на співбесідах | треба пам'ятати команди |
| GitHub Desktop | наочний staging і diff | ховає деталі |
| Вебінтерфейс GitHub | швидко поправити README | коміти зі стандартними повідомленнями (`Update README.md`), легко розійтися з локальною копією |

Порада: основну роботу — локально (термінал або Desktop), вебінтерфейс — лише для дрібних правок, і після них одразу `git pull` локально.

## 7. Як скасувати зміни (безпечні варіанти)

| Ситуація | Команда |
|---|---|
| Скасувати зміни у файлі (повернути як в останньому коміті) | `git restore main.c` |
| Прибрати файл зі staging, зміни залишити | `git restore --staged main.c` |
| Виправити повідомлення останнього коміту (до push) | `git commit --amend -m "..."` |

!!! danger "Обережно"
    `git restore <file>` **безповоротно** стирає незакомічені зміни у файлі. Перед ним подивись `git diff`.

Детально: [Pro Git 2.4 «Скасування речей»](https://git-scm.com/book/uk/v2/%d0%9e%d1%81%d0%bd%d0%be%d0%b2%d0%b8-Git-%d0%a1%d0%ba%d0%b0%d1%81%d1%83%d0%b2%d0%b0%d0%bd%d0%bd%d1%8f-%d1%80%d0%b5%d1%87%d0%b5%d0%b9).

## 8. Типові помилки новачка

- Працювати у двох копіях репозиторію одночасно (наприклад, в оригіналі і в тестовому клоні) і плутати, де зміни.
- Комітити результати збірки (`Debug/`, `*.elf`) → див. [.gitignore і .gitattributes](gitignore-gitattributes.md).
- Повідомлення на кшталт `update` або `fix` → див. [Повідомлення комітів](commit-messages.md).
- Робити правки на GitHub у браузері й забувати `git pull` локально → при наступному `push` Git відмовляє.

## 9. Самоперевірка

1. Чим відрізняються Git і GitHub?
2. Ти змінила `main.c` і `README.md`, але хочеш закомітити тільки `main.c`. Які команди?
3. Що покаже `git status` одразу після `git commit`?
4. `git push` відповів `rejected ... fetch first`. Що це означає і що робити?

## Джерела

- [Pro Git українською, розділ 1 «Вступ»](https://git-scm.com/book/uk/v2) — безкоштовна книга; для старту достатньо розділів 1.1, 1.3, 1.5, 1.8
- Pro Git, розділ 2 «Основи Git» — посилання на підрозділи вище в тексті
- [GitHub Docs: About Git](https://docs.github.com/en/get-started/using-git/about-git) — англійською, огляд Git і GitHub

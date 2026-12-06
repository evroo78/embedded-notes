---
icon: material/source-branch
---

# Крок 0.1. Робочий процес: CubeIDE + Git, відтворюваний проєкт

## Мета

Будь-хто може клонувати твій репозиторій, зібрати проєкт без ручних правок і зрозуміти з README, що це і як запустити.

## Покроково за конспектами

Основний конспект — [Урок 0.1. Робочий процес CubeIDE + Git](../../stm32/cubeide-git-workflow.md). Якщо Git новий, спершу прочитай [Вступ до Git](../../git/basics.md).

- [ ] Скласти карту файлів свого проєкту: хто створив кожен файл і чи його комітити → [Урок 0.1, §6.1](../../stm32/cubeide-git-workflow.md#practice-file-map), довідка: [§3.1](../../stm32/cubeide-git-workflow.md#file-origins)
- [ ] Репозиторій вправ: **власний** `.gitignore` з коментарем до кожного рядка → [Урок 0.1, §6.2](../../stm32/cubeide-git-workflow.md#practice-exercises-repo), [Мій .gitignore](../../git/gitignore-gitattributes.md#my-gitignore), [перевірка до коміту](../../git/gitignore-gitattributes.md#check-gitignore)
- [ ] `.gitattributes` для кінців рядків → [.gitattributes і кінці рядків](../../git/gitignore-gitattributes.md#gitattributes)
- [ ] Налаштувати пошту noreply **до** першого push → [Пошта в комітах, §2](../../git/commit-email-privacy.md#setup-new-commits)
- [ ] Перші коміти у форматі Conventional Commits → [Повідомлення комітів: рецепт](../../git/commit-messages.md#recipe)
- [ ] README англійською: плата, документація, як імпортувати й зібрати, які піни використано → [Урок 0.1, §6.2, п. 6](../../stm32/cubeide-git-workflow.md#practice-exercises-repo)
- [ ] **Clone-rebuild test**: клонувати в нову папку, імпортувати в чистий workspace, зібрати і прошити → [Урок 0.1, §6.3](../../stm32/cubeide-git-workflow.md#practice-clone-rebuild)
- [ ] Репозиторій наскрізного проєкту: README, ліцензія, `CHANGELOG.md`, issues → [Урок 0.1, §6.4](../../stm32/cubeide-git-workflow.md#practice-project-repo)

!!! success "Готово, коли"
    Проєкт з чистого клону збирається і працює без ручних правок; `git ls-files` не містить `Debug/`, `*.o`, `*.elf`; незнайомий інженер за 30 секунд розуміє з README, що це за репозиторій.

!!! warning "Типові помилки"
    - Шлях у `.gitignore` зі слешем на початку (`/.settings/`) рахується від кореня **репозиторію**, а не проєкту: якщо проєкт у підпапці, правило не спрацює. Перевіряй `git status --ignored`.
    - Працювати в тестовому клоні замість основної папки і потім шукати, де зміни.
    - Повідомлення комітів у минулому часі (`added`), з вигаданими типами (`setup:`) або `fix` без помилки.
    - Комітити через вебінтерфейс GitHub з повідомленнями за замовчуванням (`Update README.md`).
    - Особиста пошта в публічних комітах: налаштуй noreply **до** першого push.

## Додаткові джерела

- [Pro Git українською](https://git-scm.com/book/uk/v2), розділи 1–3 (вибірково)
- [github/gitignore: STM32CubeIDE.gitignore](https://github.com/github/gitignore/blob/main/Global/STM32CubeIDE.gitignore) — офіційний шаблон як відправна точка
- [Conventional Commits українською](https://www.conventionalcommits.org/uk/v1.0.0/)
- [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)

---

← [Крок 0.0. Перший проєкт](0-0-first-project.md) · [Модуль M0](index.md) · Наступні кроки з'являться згодом

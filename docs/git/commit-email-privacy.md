---
icon: material/email-lock-outline
---

# Пошта в комітах: як сховати і як переписати історію

<div class="article-meta" markdown="block">

**Створено:** 2026-12-06  
**Пов'язана нотатка:** [Вступ до Git](basics.md)

</div>

!!! abstract "Коротко"
    - Кожен коміт містить **ім'я та email автора** (author) і того, хто зробив коміт (committer). У публічному репозиторії їх бачить будь-хто: `git log` або сторінка коміту з `.patch` у кінці адреси.
    - GitHub дає службову адресу **noreply** виду `ID+login@users.noreply.github.com`. Коміти з нею так само зараховуються в профіль.
    - Нові налаштування діють лише на **нові** коміти. Старі змінюються тільки переписуванням історії (rewrite history) і force push.

## 1. Чи це проблема

- **Ризик:** боти збирають адреси з публічних комітів → спам і фішинг. Акаунт від цього не зламають.
- **Користь для роботи:** майже нуль. Контакт для роботодавців краще показати свідомо: Public email у профілі GitHub, README профілю, резюме.

**Рекомендація:** у комітах — noreply.

## 2. Нові коміти: налаштування (один раз) { #setup-new-commits }

1. GitHub → [Settings → Emails](https://github.com/settings/emails):
    - [x] **Keep my email addresses private** — там же показано твою адресу noreply;
    - [x] **Block command line pushes that expose my email** — GitHub відхилить push з приватною адресою (помилка `GH007`).
2. На ПК:

    ```text
    git config --global user.email "ID+login@users.noreply.github.com"
    git config --global user.email
    ```

3. Перевірка після нового коміту:

    ```text
    git log -1 --format="%an <%ae>"
    ```

    Якщо адреса стара — у репозиторії є **локальне** налаштування, сильніше за глобальне: `git config user.email` у папці репозиторію.

!!! warning "Незапушений коміт зі старою адресою"
    Після вмикання блокування такий коміт не пройде push. Якщо це **останній** коміт і його ще немає на GitHub:

    ```text
    git commit --amend --reset-author --no-edit
    git push
    ```

## 3. Старі коміти: переписати історію

Інструмент — [git filter-repo](https://github.com/newren/git-filter-repo) (його рекомендує документація Git замість застарілого `filter-branch`).

!!! danger "Що станеться"
    - Зміняться **хеші всіх комітів**. Інші клони репозиторію (на іншому ПК, у колег) після цього треба клонувати заново.
    - Потрібен `push --force` — у спільних репозиторіях так не роблять без домовленості.
    - Копії, які вже встигли зібрати, нікуди не зникнуть; старі коміти ще якийсь час відкриваються за прямим посиланням з хешем.

### 3.1. Підготовка (один раз)

1. `pip install git-filter-repo`, перевірка: `git filter-repo --version`.
    Якщо `'filter-repo' is not a git command` — папка зі скриптами Python не в PATH; тоді замість `git filter-repo` пиши `python -m git_filter_repo`.
2. Файл `mailmap.txt` **поза репозиторієм** (UTF-8; не створювати через `echo >` у PowerShell — може вийти UTF-16):

    ```text
    Your Name <ID+login@users.noreply.github.com> <old.address@example.com>
    ```

    Читається як: «усе, що підписано старою адресою, підписати новою». Старих адрес може бути кілька — по рядку на кожну.

### 3.2. Для кожного репозиторію

Перед початком: `git status` — clean, `git pull` виконано, `git log origin/main..HEAD` нічого не виводить (усе запушено). Поки не зроблено force push, резервна копія — на GitHub.

```text
cd path\to\repo

# 1. rewrite history in place (--force: not a fresh clone)
git filter-repo --mailmap path\to\mailmap.txt --force

# 2. check: old address must not appear
git log --format="%h %an <%ae> | %ce"

# 3. filter-repo removes origin on purpose
git remote add origin https://github.com/<login>/<repo>

# 4. push rewritten history
git push --force --all origin
git push --force --tags origin
git branch -u origin/main
```

Якщо на кроці 2 щось не так — **не пушити**: локальну папку можна відновити клоном з GitHub.

!!! note "Що ще можна побачити після переписування"
    - Коміти, зроблені у вебінтерфейсі GitHub, мають committer `noreply@github.com` — це нормально. Позначка **Verified** біля них зникне, бо підпис GitHub уже не відповідає новому коміту.
    - Гілку `gh-pages` (MkDocs) переписувати не треба: GitHub Actions перезбере її після наступного push у `main`.

## Джерела

- [GitHub Docs: Setting your commit email address](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address)
- [GitHub Docs: Blocking command line pushes that expose your personal email address](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/blocking-command-line-pushes-that-expose-your-personal-email-address)
- [git filter-repo](https://github.com/newren/git-filter-repo) — README і розділ про `--mailmap`

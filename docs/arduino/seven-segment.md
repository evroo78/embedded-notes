---
icon: material/numeric-8-box-outline
---

# Семисегментний індикатор і функції { #seven-segment }

__Мета:__ під'єднати семисегментний індикатор, описати цифри масивами і написати власну функцію `showDigit(n)`, яка показує будь-яку цифру.

Перед цим: [масиви](arrays.md), [кнопка і фронт](button.md#edge).

!!! abstract "Коротко"
    - Семисегментний індикатор (7-segment display) — 7 світлодіодів `a`…`g` (+ крапка `dp`) з одним спільним виводом `COM`.
    - Спільний катод: `COM` → `GND`, сегмент світить при `HIGH`. Спільний анод: `COM` → `5V`, сегмент світить при `LOW`.
    - Кожному сегменту свій резистор, бо сегменти ввімкнені паралельно.
    - Цифра — масив із 7 нулів і одиниць, усі цифри — таблиця `digits[10][7]`.
    - Функція — шматок коду з ім'ям: `void showDigit(int n) { ... }`, виклик `showDigit(4);`.

## 1. Сім світлодіодів в одному { #segments }

<figure markdown="block" id="fig-segment-names">

![Сегменти індикатора](imgs/seven-segment.svg){ width="220" }

<figcaption>Сегменти a…g (за годинниковою стрілкою від верхнього, g посередині) і крапка dp</figcaption>

</figure>

Вісімка складена з усіх семи сегментів, тож 7 «паличок» вистачає на будь-яку цифру. Кожен сегмент — окремий світлодіод.

### Спільний катод і спільний анод

| Тип | Що з'єднано всередині | `COM` | Сегмент світить при |
|---|---|---|---|
| Спільний катод (common cathode) | катоди | `GND` | `HIGH` |
| Спільний анод (common anode) | аноди | `5V` | `LOW` |

Тип указано в datasheet. Перевірити можна батарейкою 3 В через резистор 330 Ом: якщо сегмент світить, коли `−` на `COM`, це спільний катод. У Tinkercad тип вибирається у властивостях компонента.

!!! note "Чому так"
    **Чому не один резистор на `COM`?** Через нього йшов би один струм на всі ввімкнені сегменти. У «1» він ділився б на 2 сегменти, у «8» — на 7, і яскравість залежала б від цифри. Тому кожному сегменту свій резистор 330 Ом.

## 2. Схема { #circuit }

Типова цоколівка однорозрядного індикатора 0,56″ (вигляд спереду, крапка внизу праворуч, ніжки нумеруються проти годинникової стрілки від лівої нижньої):

| Ніжка | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Сегмент | e | d | COM | c | dp | b | a | COM | f | g |

!!! warning "Увага"
    Цоколівка залежить від моделі. Перед збиранням звір із datasheet свого індикатора або перевір батарейкою через резистор: `−` на `COM`, `+` по черзі на ніжки.

Підключення (піни підібрано так, щоб дроти на макетці не перехрещувались):

| Сегмент | a | b | c | d | e | f | g |
|---|---|---|---|---|---|---|---|
| Пін | `D4` | `D5` | `D6` | `D7` | `D8` | `D3` | `D2` |

Кожен сегмент через резистор 330 Ом; `COM` і `dp` — на `GND` (крапка сьогодні не світиться).

!!! danger "Незворотно"
    Збирай при від'єднаному USB. Кожному сегменту — свій резистор.

<figure markdown="block" id="fig-seven-segment-circuit">

=== "Принципова схема"

    ![Семисегментний індикатор](imgs/circuits/seven-segment-schematic.svg)

=== "Як у Tinkercad"

    ![Семисегментний індикатор](imgs/circuits/seven-segment-real.svg)

<figcaption>Сегменти через 7 резисторів 330 Ом на D2–D8, COM до GND. Дроти перехрещуються, бо піни підібрано під зручну розводку на макетці</figcaption>

</figure>

Яка ніжка на якому піні, записуємо один раз:

```cpp
#define A 4
#define B 5
#define C 6
#define D 7
#define E 8
#define F 3
#define G 2
#define LEN 7

int segments[LEN] = {A, B, C, D, E, F, G};
```

!!! example "Завдання 1. Перевір кожен сегмент"
    Одним циклом по `segments` засвіти сегменти по черзі, по 500 мс. Мають іти за годинниковою стрілкою, `g` останній.

    ??? tip "Підказка"
        Як [вогник у будь-якому порядку](arrays.md#pin-array). Інший порядок — помилка в дротах: міняй дроти, а не масив.

??? success "Рішення"
    ```cpp title="segment_test.ino"
    #define A 4
    #define B 5
    #define C 6
    #define D 7
    #define E 8
    #define F 3
    #define G 2
    #define LEN 7

    int segments[LEN] = {A, B, C, D, E, F, G};

    void setup() {
      for (int i = 0; i < LEN; i++) {
        pinMode(segments[i], OUTPUT);
      }
    }

    void loop() {
      for (int i = 0; i < LEN; i++) {
        digitalWrite(segments[i], HIGH);
        delay(500);
        digitalWrite(segments[i], LOW);
      }
    }
    ```

## 3. Цифра — це масив { #digit-array }

Які сегменти горять у «4»? `b`, `c`, `f`, `g`. Запишемо в порядку `a`…`g`, 1 — горить, 0 — ні:

```cpp
int four[LEN] = {0, 1, 1, 0, 0, 1, 1};
```

Порядок той самий, що в `segments`, тому один індекс зв'язує обидва масиви, як `ledPins` і `beepMs` у [темі про масиви](arrays.md#durations). А `digitalWrite` розуміє `1` і `0` так само, як `HIGH` і `LOW`.

!!! example "Завдання 2. Покажи «4»"
    Циклом подай на кожен `segments[i]` значення `four[i]`. Потім зміни одне число в `four`: що зміниться?

??? success "Рішення"
    Верх програми і `setup()` — як у завданні 1.

    ```cpp title="show_four.ino"
    int four[LEN] = {0, 1, 1, 0, 0, 1, 1};

    void loop() {
      for (int i = 0; i < LEN; i++) {
        digitalWrite(segments[i], four[i]);   // 1 = HIGH, 0 = LOW
      }
    }
    ```

    Кожне число — один сегмент: заміниш `0` на `1` у першій комірці, і додасться верхній сегмент `a`.

!!! example "Завдання 3. Цифри 1, 7 і 0"
    Склади масиви `one`, `seven`, `zero` і покажи їх по черзі, по 1 с.

??? success "Рішення"
    ```cpp title="one_seven_zero.ino"
    int one[LEN]   = {0, 1, 1, 0, 0, 0, 0};
    int seven[LEN] = {1, 1, 1, 0, 0, 0, 0};
    int zero[LEN]  = {1, 1, 1, 1, 1, 1, 0};

    void loop() {
      for (int i = 0; i < LEN; i++) {
        digitalWrite(segments[i], one[i]);
      }
      delay(1000);
      for (int i = 0; i < LEN; i++) {
        digitalWrite(segments[i], seven[i]);
      }
      delay(1000);
      for (int i = 0; i < LEN; i++) {
        digitalWrite(segments[i], zero[i]);
      }
      delay(1000);
    }
    ```

    Три однакові цикли — сигнал, що час для функції (розділ 4).

## 4. Власна функція { #function }

У завданні 3 той самий цикл повторився тричі, змінювалось лише ім'я масиву. А цифр десять.

Шматок коду, що повторюється, можна назвати іменем і викликати за іменем. Це **функція** (function). Чужі функції ми вже викликали: `pinMode`, `digitalWrite`, `delay`. Тепер пишемо свою.

```cpp
void clearDisplay() {          // definition
  for (int i = 0; i < LEN; i++) {
    digitalWrite(segments[i], LOW);
  }
}

// ...
clearDisplay();                // call
```

- `void` — функція нічого не повертає, лише виконує дії;
- `clearDisplay` — ім'я, вигадуємо самі;
- `()` — дужки обов'язкові, навіть порожні;
- `{ ... }` — тіло.

Програма «стрибає» у функцію, виконує тіло й повертається туди, звідки її викликали. Функцію пишемо над `setup()`.

!!! example "Завдання 4. Блимаюча «4»"
    Використай `clearDisplay()`: «4» світить 1 с, гасне на 0,5 с.

??? success "Рішення"
    ```cpp title="blink_four.ino"
    int four[LEN] = {0, 1, 1, 0, 0, 1, 1};

    void clearDisplay() {
      for (int i = 0; i < LEN; i++) {
        digitalWrite(segments[i], LOW);
      }
    }

    void loop() {
      for (int i = 0; i < LEN; i++) {
        digitalWrite(segments[i], four[i]);
      }
      delay(1000);
      clearDisplay();
      delay(500);
    }
    ```

### Параметр: яку цифру показати? { #parameter }

`clearDisplay` завжди робить одне й те саме. Щоб функція показувала різні цифри, їй потрібен **параметр** — «коробка» в дужках, куди при виклику кладеться значення:

```cpp
void showDigit(int n) {   // n: parameter
  // ...
}

showDigit(4);             // 4: argument
```

Шаблони всіх цифр складаємо в таблицю (двовимірний масив): `digits[10][LEN]` — 10 рядків по 7 чисел. `digits[n]` — рядок цифри `n`, `digits[n][i]` — сегмент `i` цієї цифри.

!!! example "Завдання 5. `showDigit(n)`"
    1. Склади таблицю `int digits[10][LEN]` для цифр 0…9 (рядок 4 у тебе вже є).
    2. Напиши `void showDigit(int n)`.
    3. У `loop()` покажи відлік 0…9 по 700 мс.

    ??? tip "Підказка"
        Тіло функції — цикл із завдання 2, тільки замість `four[i]` — `digits[n][i]`. Якщо якась цифра «крива», помилка в її рядку таблиці. Перевір себе за рисунком сегментів.

??? success "Рішення"
    ```cpp title="count_0_9.ino"
    #define A 4
    #define B 5
    #define C 6
    #define D 7
    #define E 8
    #define F 3
    #define G 2
    #define LEN 7

    int segments[LEN] = {A, B, C, D, E, F, G};

    int digits[10][LEN] = {
      {1, 1, 1, 1, 1, 1, 0},  // 0
      {0, 1, 1, 0, 0, 0, 0},  // 1
      {1, 1, 0, 1, 1, 0, 1},  // 2
      {1, 1, 1, 1, 0, 0, 1},  // 3
      {0, 1, 1, 0, 0, 1, 1},  // 4
      {1, 0, 1, 1, 0, 1, 1},  // 5
      {1, 0, 1, 1, 1, 1, 1},  // 6
      {1, 1, 1, 0, 0, 0, 0},  // 7
      {1, 1, 1, 1, 1, 1, 1},  // 8
      {1, 1, 1, 1, 0, 1, 1}   // 9
    };

    void showDigit(int n) {
      for (int i = 0; i < LEN; i++) {
        digitalWrite(segments[i], digits[n][i]);
      }
    }

    void setup() {
      for (int i = 0; i < LEN; i++) {
        pinMode(segments[i], OUTPUT);
      }
    }

    void loop() {
      for (int n = 0; n <= 9; n++) {
        showDigit(n);
        delay(700);
      }
    }
    ```

### Область видимості { #scope }

Чому це не компілюється (`'shown' was not declared in this scope`)?

```cpp
void showDigit(int n) {
  int shown = n;
}

void loop() {
  showDigit(4);
  delay(shown);   // error
}
```

Змінна, оголошена **всередині** функції, живе лише від її `{` до `}`. Тому `n` чи `i` в різних функціях не заважають одна одній. Змінні, оголошені нагорі програми, поза функціями, бачать усі. Це область видимості (scope).

## 5. Кнопковий лічильник { #counter }

Кнопка на `D9` з резистором 10 кОм до `GND` (як у [темі про кнопку](button.md)).

!!! example "Завдання 6. Лічильник 0…9"
    Кожне натискання збільшує число на 1, після 9 знову 0. Одразу після старту світиться 0.

    ??? tip "Підказка"
        Фронт `now`/`prev`, як у перемикачі. Число по колу — остача: як [вогник без `if`](loops.md#increment). Показ — `showDigit(count)`. Що треба викликати в `setup()`, щоб 0 світився одразу?

??? success "Рішення"
    Верх програми, таблиця `digits` і `showDigit()` — як у завданні 5.

    ```cpp title="button_counter.ino"
    #define BTN 9

    int count = 0;
    int prev = LOW;

    void setup() {
      for (int i = 0; i < LEN; i++) {
        pinMode(segments[i], OUTPUT);
      }
      pinMode(BTN, INPUT);
      showDigit(count);   // 0 is shown right after start
    }

    void loop() {
      int now = digitalRead(BTN);
      if (now == HIGH && prev == LOW) {
        count = (count + 1) % 10;   // 9 -> 0
        showDigit(count);
      }
      prev = now;
      delay(20);
    }
    ```

!!! example "Завдання 7–9 ★. Зроби сам"
    7. **Кубик:** натискання — випадкове число 1…6.
    8. **`blinkDigit(n, times)`:** функція з двома параметрами, цифра `n` блимає `times` разів.
    9. **Рахунок униз:** друга кнопка на `D10` зменшує число: 3 → 2 → 1 → 0 → 9.

    ??? tip "Підказки"
        7. `random(1, 7)`: верхня межа не входить.
        8. Параметри через кому: `void blinkDigit(int n, int times)`.
        9. Чому не просто `count - 1`? Що буде після 0, і чи є рядок `digits[-1]`?

??? success "Рішення 7–9"
    Скрізь верх програми, таблиця `digits`, `showDigit()` і `clearDisplay()` — як вище.

    7\. Кубик: як лічильник, лише в `if` замість `count + 1`:

    ```cpp
    count = random(1, 7);   // 1..6; add randomSeed(analogRead(A0)) to setup()
    showDigit(count);
    ```

    8\. Функція з двома параметрами:

    ```cpp title="blink_digit.ino"
    void blinkDigit(int n, int times) {
      for (int k = 0; k < times; k++) {
        showDigit(n);
        delay(300);
        clearDisplay();
        delay(300);
      }
    }

    void loop() {
      blinkDigit(3, 5);   // digit 3 blinks 5 times
      delay(1000);
    }
    ```

    9\. Друга кнопка на `D10` з резистором 10 кОм до `GND`, у `setup()` ще `pinMode(BTN_DOWN, INPUT);`:

    ```cpp title="up_down_counter.ino"
    #define BTN_UP   9
    #define BTN_DOWN 10

    int count = 0;
    int prevUp = LOW;
    int prevDown = LOW;

    void loop() {
      int up = digitalRead(BTN_UP);
      int down = digitalRead(BTN_DOWN);
      if (up == HIGH && prevUp == LOW) {
        count = (count + 1) % 10;
        showDigit(count);
      }
      if (down == HIGH && prevDown == LOW) {
        count = count - 1;
        if (count < 0) {
          count = 9;   // there is no digits[-1]
        }
        showDigit(count);
      }
      prevUp = up;
      prevDown = down;
      delay(20);
    }
    ```

    Просто `count - 1` після 0 дає `-1`, а рядка `digits[-1]` немає: вихід за межі масиву.

## Самоперевірка { #self-check }

!!! question "Самоперевірка"
    1. Які сегменти горять у «7»?
    2. У виклику `showDigit(5)` що параметр, а що аргумент?
    3. Що станеться після `showDigit(10)`?
    4. Індикатор зі спільним анодом: куди `COM` і яким рівнем запалити сегмент?

    ??? success "Відповіді"
        1. `a`, `b`, `c`.
        2. `n` — параметр, `5` — аргумент.
        3. Рядка `digits[10]` немає: вихід за межі масиву, на індикаторі «сміття».
        4. `COM` на `5V`, сегмент світить при `LOW`.

## Джерела

- Arduino Language Reference: [`void`](https://docs.arduino.cc/language-reference/en/variables/data-types/void/), [`array`](https://docs.arduino.cc/language-reference/en/variables/data-types/array/), [variable scope](https://docs.arduino.cc/language-reference/en/variables/variable-scope-qualifiers/scope/)
- SparkFun: [Light-Emitting Diodes (LEDs)](https://learn.sparkfun.com/tutorials/light-emitting-diodes-leds/all)

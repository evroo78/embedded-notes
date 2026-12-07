---
icon: material/gesture-tap-button
---

# Кнопка: підтяжка, `digitalRead` і натискання { #button }

__Мета:__ правильно під'єднати кнопку, читати її програмою, рахувати натискання (а не час утримання) і отримувати випадкові числа.

Перед цим: [кнопка і резистор підтяжки (теорія)](../electronics/inputs.md#switches), [потенціометр і `if/else`](analog-input.md).

!!! abstract "Коротко"
    - Arduino не бачить кнопку, лише **напругу** на піні: ≈ 5 В → `HIGH`, ≈ 0 В → `LOW`.
    - Пін без з'єднання «висить» (floating) і читає що завгодно. Резистор підтяжки (pull-down/pull-up) дає йому визначений рівень.
    - **Рівень** (поки тримаєш) ≠ **натискання**. Натискання — це фронт (edge): «було 0, стало 1». Для нього потрібна пам'ять `prev`.
    - `random(a, b)` дає число від `a` до `b − 1`; `randomSeed()` робить послідовність різною після кожного перезапуску.

## 1. Що бачить Arduino { #what-arduino-sees }

Тактова кнопка (tactile switch) має 4 ніжки: пари з'єднані завжди, а натискання з'єднує пари між собою. На схемі кнопка — просто ключ: замкнений або розімкнений.

Як під'єднати пін, щоб читати то 0, то 1?

| Схема | Що читаємо | Проблема |
|---|---|---|
| Пін дротом до `5V` | завжди 1 | не змінюється |
| Пін дротом до `GND` | завжди 0 | не змінюється |
| Пін лише через кнопку до `5V`, більше нічого | натиснута: 1; відпущена: **будь-що** | пін «висить» |
| Кнопка до `5V` + резистор 10 кОм до `GND` | відпущена: 0; натиснута: 1 | ✅ |

<figure markdown="block" id="fig-button-led">

![Кнопка на D2 і світлодіод на D8](imgs/circuits/button-led-real.svg)

<figcaption>Кнопка між 5V і D2, резистор pull-down 10 кОм до GND; світлодіод з резистором на D8 знадобиться в завданні 2</figcaption>

</figure>

!!! info "Контекст"
    Чому потрібен резистор, що таке «плаваючий» вхід і pull-up/pull-down, детально в [Кнопка, потенціометр і фоторезистор](../electronics/inputs.md#pull-resistor).

Якщо поміняти місцями `5V` і `GND`, логіка інвертується: відпущена — 1, натиснута — 0. Це підтяжка до живлення (pull-up).

!!! tip "Практична порада"
    В Arduino є вбудований резистор підтяжки до 5 В (20–50 кОм): `pinMode(pin, INPUT_PULLUP)`. Тоді кнопку ставлять між піном і `GND`, зовнішній резистор не потрібен, а натиснута кнопка читається як `LOW`. На STM32 так само: Pull-up / Pull-down у налаштуваннях GPIO. Порівняй з [кнопкою на Discovery](../stm32/GPIO-digital-LED-button.md), де підтяжка зовнішня.

## 2. `digitalRead`: програма читає кнопку { #digitalread }

| | Вихід | Вхід |
|---|---|---|
| Режим | `pinMode(LED, OUTPUT);` | `pinMode(BTN, INPUT);` |
| Дія | `digitalWrite(LED, HIGH);` — **кладемо** значення на пін | `int now = digitalRead(BTN);` — **беремо** значення з піна |

!!! example "Завдання 1. Що читає пін"
    1. Збери схему з рисунка: кнопка до 5 В, резистор 10 кОм до `GND`, середня точка на піні 2.
    2. Напиши програму, яка 10 разів на секунду друкує в Serial Monitor значення `digitalRead(2)`.
    3. Клацай кнопку: які числа бачиш?
    4. Поміняй місцями `5V` і `GND`. Що змінилося?
    5. Від'єднай резистор. Що друкує пін, якщо до нього не торкатися? А якщо піднести руку?

    ??? tip "Підказка"
        Структура як у `read_pot.ino` з [попередньої теми](analog-input.md#adc), лише `digitalRead` замість `analogRead` і `pinMode(..., INPUT)` у `setup()`.

??? success "Рішення"
    ```cpp title="read_button.ino"
    #define BTN 2

    void setup() {
      pinMode(BTN, INPUT);
      Serial.begin(9600);
    }

    void loop() {
      Serial.println(digitalRead(BTN));  // 0 or 1
      delay(100);                        // 10 times per second
    }
    ```

    3. Відпущена — `0`, натиснута — `1`.
    4. Навпаки: відпущена — `1`, натиснута — `0` (pull-up).
    5. Без резистора пін «висить»: числа випадково скачуть між 0 і 1, особливо коли підносиш руку.

!!! example "Завдання 2. Світить, поки тримаєш"
    Додай світлодіод з резистором на пін 8. Світлодіод світить, поки кнопка натиснута.

    ??? tip "Підказка"
        Один `if / else` з порівнянням `digitalRead(BTN) == HIGH`.

??? success "Рішення"
    ```cpp title="hold_to_light.ino"
    #define BTN 2
    #define LED 8

    void setup() {
      pinMode(BTN, INPUT);
      pinMode(LED, OUTPUT);
    }

    void loop() {
      if (digitalRead(BTN) == HIGH) {
        digitalWrite(LED, HIGH);
      } else {
        digitalWrite(LED, LOW);
      }
    }
    ```

## 3. Натискання, а не рівень { #edge }

Тепер хочемо **перемикач**: натиснув один раз — світить, ще раз — гасне. «Поки тримаєш» тут не годиться, адже `loop()` за одне натискання пробігає сотні разів.

**Будь Arduino.** Програма читала кнопку 10 разів: `0 1 1 1 0 0 1 1 0 0`.

- Якщо рахувати кожну 1 (рівень, level): 5.
- Якщо рахувати лише «було 0, стало 1» (фронт, rising edge): 2.

Справжніх натискань 2. Щоб упіймати фронт, програма має пам'ятати попереднє значення:

| Змінна | Що зберігає |
|---|---|
| `now` | що прочитали зараз |
| `prev` | що було на минулому колі `loop()` |

Натискання: `now == HIGH && prev == LOW` (`&&` — «і»: обидві умови разом). Наприкінці кожного кола: `prev = now;`.

Змінні-пам'ять (`prev`, а для перемикача ще й стан світлодіода) оголошуються **перед** `setup()`, інакше вони створюватимуться заново на кожному колі.

### Брязкіт контактів

Механічні контакти при натисканні кілька мілісекунд «підстрибують»: 0 1 0 1 1 1 ([детальніше](../electronics/inputs.md#bounce)). Програма може побачити це як кілька натискань. Найпростіший захист — коротка пауза `delay(20)` наприкінці `loop()`. Це явище називається брязкіт (contact bounce), а захист від нього — debounce.

!!! example "Завдання 3. Перемикач"
    1. Напиши програму: кожне натискання змінює стан світлодіода на протилежний.
    2. Прибери рядок `prev = now;`. Що зміниться?
    3. Збільш паузу до 500 мс. Що відбувається при швидких натисканнях?

    ??? tip "Підказка"
        Потрібні дві змінні перед `setup()`: `prev` і `ledOn` (поточний стан світлодіода). Усередині `if` для фронту перемкни `ledOn` з `LOW` на `HIGH` чи навпаки й подай його на пін.

??? success "Рішення"
    ```cpp title="toggle.ino"
    #define BTN 2
    #define LED 8

    int prev = LOW;    // button value on the previous loop
    int ledOn = LOW;   // current LED state

    void setup() {
      pinMode(BTN, INPUT);
      pinMode(LED, OUTPUT);
    }

    void loop() {
      int now = digitalRead(BTN);
      if (now == HIGH && prev == LOW) {   // rising edge = one press
        if (ledOn == LOW) {
          ledOn = HIGH;
        } else {
          ledOn = LOW;
        }
        digitalWrite(LED, ledOn);
      }
      prev = now;
      delay(20);   // debounce
    }
    ```

    2. Без `prev = now;` змінна `prev` назавжди `LOW`, тож умова правдива на кожному колі, поки тримаєш: світлодіод швидко мерехтить, а після відпускання стан випадковий.
    3. З `delay(500)` програма читає кнопку лише двічі на секунду й пропускає швидкі натискання.

## 4. `random`: випадкове число { #random }

Програма виконує команди по порядку. Звідки в ній випадковість?

```cpp
int n = random(0, 4);   // 0, 1, 2 or 3: upper bound is excluded
```

Але `random()` — генератор **псевдо**випадкових чисел: після кожного перезапуску послідовність та сама. Щоб вона щоразу була іншою, генератору дають «зерно» (seed) з шуму непідключеного аналогового входу:

```cpp
void setup() {
  randomSeed(analogRead(A0));   // A0 must be left unconnected
}
```

!!! example "Завдання 4. Кубик"
    Чотири світлодіоди з резисторами на пінах 8–11, кнопка на піні 2. Кожне натискання гасить усі світлодіоди й вмикає один випадковий.

    ??? tip "Підказка"
        Візьми перемикач із завдання 3. Номер піна і є номером світлодіода: `random(8, 12)` дає 8…11. `pinMode` для чотирьох пінів можна написати чотирма рядками; у темі [Цикли](loops.md) навчимося робити це одним.

??? success "Рішення"
    ```cpp title="dice.ino"
    #define BTN 2

    int prev = LOW;

    void setup() {
      pinMode(BTN, INPUT);
      pinMode(8, OUTPUT);
      pinMode(9, OUTPUT);
      pinMode(10, OUTPUT);
      pinMode(11, OUTPUT);
      randomSeed(analogRead(A0));   // A0 is not connected
    }

    void loop() {
      int now = digitalRead(BTN);
      if (now == HIGH && prev == LOW) {
        digitalWrite(8, LOW);
        digitalWrite(9, LOW);
        digitalWrite(10, LOW);
        digitalWrite(11, LOW);
        int pin = random(8, 12);    // 8, 9, 10 or 11
        digitalWrite(pin, HIGH);
      }
      prev = now;
      delay(20);
    }
    ```

Далі: зберемо гру «Меморі» з 4 світлодіодів і 4 кнопок, але для неї знадобляться [цикли](loops.md) та [масиви](arrays.md).

## Самоперевірка { #self-check }

!!! question "Самоперевірка"
    1. Пін з'єднаний з `GND`. Що читає `digitalRead`?
    2. У схемі з підтяжкою до 5 В кнопку натиснули. Яке значення?
    3. Читання: `0 0 1 1 0 1 0 0`. Скільки натискань дає «фронт»?
    4. Навіщо змінна `prev`?
    5. Для чого `delay(20)` у коді кнопки?
    6. Які числа може дати `random(0, 4)`?

    ??? success "Відповіді"
        1. 0 (`LOW`).
        2. 0 (`LOW`): натиснута кнопка з'єднує пін з `GND`.
        3. 2.
        4. Щоб порівняти з попереднім читанням і впіймати перехід 0 → 1.
        5. Відсіяти брязкіт контактів.
        6. 0, 1, 2 або 3: верхня межа не входить.

## Джерела

- Arduino: [Digital Pins](https://docs.arduino.cc/learn/microcontrollers/digital-pins/) (вхід, `INPUT_PULLUP`, «плаваючий» пін)
- Arduino: [Debounce on a Pushbutton](https://docs.arduino.cc/built-in-examples/digital/Debounce/), [State Change Detection](https://docs.arduino.cc/built-in-examples/digital/StateChangeDetection/)
- Arduino Language Reference: [`digitalRead()`](https://docs.arduino.cc/language-reference/en/functions/digital-io/digitalread/), [`random()`](https://docs.arduino.cc/language-reference/en/functions/random-numbers/random/), [`randomSeed()`](https://docs.arduino.cc/language-reference/en/functions/random-numbers/randomSeed/)

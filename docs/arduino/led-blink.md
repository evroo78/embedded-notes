---
icon: material/led-on
---

# Два світлодіоди: `#define` і змінні { #two-leds }

__Мета:__ під'єднати власні світлодіоди до Arduino, змусити їх блимати по черзі й навчитися давати числам імена.

Перед цим: [Перша програма (Blink)](arduino-hello-world.md) і [Світлодіод і резистор](../electronics/leds.md).

!!! abstract "Коротко"
    - Зовнішній світлодіод: пін → резистор 220 Ом → анод, катод → `GND`.
    - Пін тримає `HIGH`, доки не отримає `LOW`. Вимикати треба явно.
    - `#define` — ім'я для числа, яке **не змінюється** (номер піна).
    - Змінна `int` — «коробка» для числа, яке **може змінитися** під час роботи (пауза).

## 1. Схема { #circuit }

Вбудований світлодіод `L` на піні 13 уже має свій резистор на платі. Для власного світлодіода резистор ставимо самі (розрахунок у [Світлодіод і резистор](../electronics/leds.md#resistor)).

| Пін | Через | Куди |
|---|---|---|
| `8` | резистор 220 Ом | анод LED1, катод → `GND` |
| `9` | резистор 220 Ом | анод LED2, катод → `GND` |

<figure markdown="block" id="fig-two-leds">

![Два світлодіоди на D9 і D8](imgs/circuits/two-leds-real.svg)

<figcaption>Два світлодіоди з резисторами 220 Ом на D9 і D8, катоди до GND</figcaption>

</figure>

!!! danger "Незворотно"
    Схему збираємо при **від'єднаному USB**. Кожному світлодіоду свій резистор.

## 2. Два світлодіоди по черзі { #alternate }

Мета: поки світить LED1, LED2 не світить, і навпаки, з паузою 500 мс.

!!! example "Завдання 1. Спроба перша: передбач"
    Не запускаючи, передбач, що зробить цей код. Потім запусти в Tinkercad.

    ```cpp title="two_leds_try1.ino"
    void setup() {
      pinMode(8, OUTPUT);
      pinMode(9, OUTPUT);
    }

    void loop() {
      digitalWrite(8, HIGH);
      delay(500);
      digitalWrite(9, HIGH);
      delay(500);
    }
    ```

    ??? info "Що відбувається"
        Обидва світлодіоди вмикаються й більше не гаснуть. Пін тримає `HIGH`, доки не отримає `LOW`, а `LOW` у коді немає. «Ніхто не вимкне за тебе».

!!! example "Завдання 2. Виправ програму"
    Зроби так, щоб світлодіоди блимали по черзі.

    ??? tip "Підказка"
        У кожному «кадрі» кажи обом пінам, що робити: один `HIGH`, інший `LOW`. Кадрів два, після кожного пауза.

??? success "Рішення"
    ```cpp title="two_leds.ino"
    void setup() {
      pinMode(8, OUTPUT);
      pinMode(9, OUTPUT);
    }

    void loop() {
      // frame 1: LED1 on, LED2 off
      digitalWrite(8, HIGH);
      digitalWrite(9, LOW);
      delay(500);
      // frame 2: LED1 off, LED2 on
      digitalWrite(8, LOW);
      digitalWrite(9, HIGH);
      delay(500);
    }
    ```

## 3. `#define`: ім'я для числа { #define }

Тепер другий світлодіод переїхав на пін 10, а паузу треба зробити 200 мс. Скільки місць у програмі доведеться правити? А через місяць згадаєш, що таке `8`: світлодіод, кнопка, щось інше?

```cpp
#define LED1 8   // no semicolon here
#define LED2 9
```

`#define` каже компілятору: всюди, де бачиш `LED1`, підстав `8`. Після нього немає `;`, а ім'я за домовленістю пишемо ВЕЛИКИМИ літерами.

!!! example "Завдання 3. Імена замість чисел"
    Заміни в своїй програмі всі номери пінів на `LED1` і `LED2`. Перенеси LED2 на пін 10: скільки рядків змінилося?

??? success "Рішення"
    ```cpp title="two_leds_define.ino"
    #define LED1 8
    #define LED2 10  // moved from 9: only this line changes

    void setup() {
      pinMode(LED1, OUTPUT);
      pinMode(LED2, OUTPUT);
    }

    void loop() {
      digitalWrite(LED1, HIGH);
      digitalWrite(LED2, LOW);
      delay(500);
      digitalWrite(LED1, LOW);
      digitalWrite(LED2, HIGH);
      delay(500);
    }
    ```

    Змінився один рядок: `#define LED2 10`. Без `#define` довелося б правити три місця з числом `9`.

## 4. Змінна: коробка з числом { #variable }

```cpp
int pause_ms = 500;  // int: integer, pause_ms: name, 500: value
```

- `int` — тип: ціле число.
- `pause_ms` — ім'я «коробки».
- `500` — що в ній лежить зараз.

На відміну від `#define`, значення змінної можна змінити, поки програма працює: `pause_ms = 100;`.

| | `#define` | змінна |
|---|---|---|
| Що це | ім'я для числа | коробка з числом |
| Чи змінюється під час роботи | ні | так |
| Приклад | номер піна | тривалість паузи |

!!! example "Завдання 4. Спершу повільно, далі швидко"
    1. Заміни обидва `delay(500)` на `delay(pause_ms)`.
    2. Додай у кінці `loop()` рядок `pause_ms = 100;`. Передбач: яким буде перше коло, а яким усі наступні?
    3. **Виклик:** LED1 світить 1 с, потім LED2 світить 0,25 с, по черзі. Обидві тривалості — змінні вгорі програми.

    ??? tip "Підказка до виклику"
        Дві змінні, наприклад `led1_ms` і `led2_ms`, і кожна у своєму `delay()`.

??? success "Рішення"
    Пункти 1–2: перше коло по 500 мс, далі всі кола по 100 мс, бо змінна вже містить `100`.

    ```cpp title="slow_then_fast.ino"
    #define LED1 8
    #define LED2 9

    int pause_ms = 500;

    void setup() {
      pinMode(LED1, OUTPUT);
      pinMode(LED2, OUTPUT);
    }

    void loop() {
      digitalWrite(LED1, HIGH);
      digitalWrite(LED2, LOW);
      delay(pause_ms);
      digitalWrite(LED1, LOW);
      digitalWrite(LED2, HIGH);
      delay(pause_ms);
      pause_ms = 100;  // all next rounds are fast
    }
    ```

    Виклик:

    ```cpp title="long_short.ino"
    #define LED1 8
    #define LED2 9

    int led1_ms = 1000;
    int led2_ms = 250;

    void setup() {
      pinMode(LED1, OUTPUT);
      pinMode(LED2, OUTPUT);
    }

    void loop() {
      digitalWrite(LED1, HIGH);
      digitalWrite(LED2, LOW);
      delay(led1_ms);
      digitalWrite(LED1, LOW);
      digitalWrite(LED2, HIGH);
      delay(led2_ms);
    }
    ```

!!! tip "Практична порада"
    Імена й налаштування — вгорі програми. Тоді, щоб перенести світлодіод чи змінити ритм, правиш одне число в одному місці. На STM32 те саме роблять іменами пінів у CubeMX (`LED_GREEN_Pin`).

## Самоперевірка { #self-check }

!!! question "Самоперевірка"
    1. У програмі `HIGH` на LED1, пауза, `HIGH` на LED2, пауза, і так по колу. Що побачиш і чому?
    2. Що робить рядок `#define LED1 8` і чому в його кінці немає `;`?
    3. Номер піна і пауза, яку програма змінює: що з них `#define`, а що змінна?

    ??? success "Відповіді"
        1. Обидва засвітяться й більше не згаснуть: `LOW` ніхто не подає.
        2. Підставляє `8` усюди замість `LED1`. Це команда препроцесора, а не оператор C++, тому `;` не потрібна (з нею `;` підставилася б у код разом із числом).
        3. Номер піна — `#define`, пауза — змінна.

## Джерела

- Arduino: [Blink](https://docs.arduino.cc/built-in-examples/basics/Blink/)
- Arduino Language Reference: [`#define`](https://docs.arduino.cc/language-reference/en/structure/further-syntax/define/), [`int`](https://docs.arduino.cc/language-reference/en/variables/data-types/int/), [`digitalWrite()`](https://docs.arduino.cc/language-reference/en/functions/digital-io/digitalwrite/)

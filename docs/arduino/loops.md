---
icon: material/repeat
---

# Числа і цикл `for` { #loops }

__Мета:__ навчитися рахувати в програмі (паузу, яскравість, номер пікселя) і повторювати дії циклом `for` замість копіювання однакових рядків.

Перед цим: [кнопка](button.md), [`#define` і змінні](led-blink.md).

!!! abstract "Коротко"
    - Ціле / ціле = ціле: `9 / 4` дає `2`, дріб відкидається. `%` — остача: `9 % 4` дає `1`.
    - `int` — цілі числа, `float` — дробові. Щоб отримати дріб, хоча б одне число пиши з крапкою: `9.0 / 4`.
    - `=` у програмі — «поклади в коробку»: `pos = pos + 1` або коротко `pos++`.
    - `for (старт; умова; крок) { тіло }` повторює тіло, поки умова правдива.

!!! tip "Правило"
    Перед кожним запуском запиши прогноз, потім порівняй з результатом. Змінюй одну річ за раз.

## 1. Смуга NeoPixel у Tinkercad { #neopixel }

Щоб керувати вісьмома звичайними світлодіодами, потрібно вісім пінів. У смузі NeoPixel у кожному пікселі сидить крихітний чип і три світлодіоди (червоний, зелений, синій), а команди йдуть по **одному** дроту даних. Це зручна «дошка» для вправ з циклами.

| Смуга | Arduino |
|---|---|
| `5V` | `5V` |
| `GND` | `GND` |
| `DIN` (вхід даних) | `D6` |

!!! warning "Увага"
    Номер пікселя (0…7) — не номер піна: усі вісім пікселів сидять на одному `D6`. Справжню довгу стрічку не підключай за цією схемою без розрахунку живлення: багато пікселів споживають великий струм. Тут працюємо лише в симуляторі.

<figure markdown="block" id="fig-neopixel">

![Смуга NeoPixel на D6](imgs/circuits/neopixel-real.svg)

<figcaption>Смуга NeoPixel на 8 пікселів: 5V, GND і дані з D6 на DIN</figcaption>

</figure>

**Паспорт смуги** — готовий початок програми. Скопіюй один раз, усе нове пиши в `loop()`:

```cpp title="neopixel_base.ino"
#include <Adafruit_NeoPixel.h>
#define DATA_PIN 6
#define NUMPIXELS 8

Adafruit_NeoPixel strip(NUMPIXELS, DATA_PIN, NEO_GRB + NEO_KHZ800);

void setup() {
  strip.begin();
  strip.clear();
  strip.show();
}

void loop() {
}
```

Три «слова» для смуги:

| Функція | Що робить |
|---|---|
| `strip.clear()` | очищає «чернетку» в пам'яті Arduino |
| `strip.setPixelColor(n, r, g, b)` | малює піксель `n` у чернетці; `r`, `g`, `b` — 0…255 |
| `strip.show()` | відправляє чернетку на смугу |

Без `show()` смуга нічого не покаже. Беремо помірні значення кольору (до 80), щоб не сліпило.

!!! example "Завдання 1. Перший піксель"
    Засвіти піксель 0 червоним, потім додай піксель 1 зеленим. Потім прибери `show()` і передбач, що станеться.

??? success "Рішення"
    Нижче лише `loop()` (і змінні перед `setup()`, якщо є). Верх програми — без змін з `neopixel_base.ino`.

    ```cpp title="first_pixels.ino"
    void loop() {
      strip.setPixelColor(0, 30, 0, 0);   // pixel 0 red
      strip.setPixelColor(1, 0, 30, 0);   // pixel 1 green
      strip.show();                       // send the draft to the strip
    }
    ```

    Без `show()` смуга залишиться темною: колір намальовано лише в чернетці в пам'яті Arduino.

## 2. Рахуємо { #arithmetic }

| Дія | Запис | Результат |
|---|---|---|
| додавання | `7 + 2` | `9` |
| віднімання | `7 - 2` | `5` |
| множення | `7 * 2` | `14` |
| ділення | `7 / 2` | `3` (чому не 3,5?) |
| остача | `7 % 2` | `1` |

Множення й ділення виконуються раніше за додавання: `2 + 3 * 4` = 14, а `(2 + 3) * 4` = 20.

**Чому `9 / 4 = 2`.** Ділимо 9 цукерок між 4 друзями, цукерки не ріжемо: кожному по 2, одна зайва. Коли обидва числа цілі, Arduino ділить так само: дріб відкидає, а «зайву цукерку» показує `%`. На нуль ніколи не ділимо.

### `int` і `float`

| Тип | Що зберігає | Приклад |
|---|---|---|
| `int` | цілі числа | `int base = 150;` |
| `float` | дробові числа | `float voltage = 2.5;` |

!!! warning "Типові помилки"
    Arduino спершу рахує праву частину, а вже потім кладе в «коробку»:
    ```cpp
    float a = 9 / 4;     // 2.0: the fraction was lost before assignment
    float b = 9.0 / 4;   // 2.25
    ```

!!! example "Завдання 2. Центр смуги"
    `int middle = NUMPIXELS / 2;` — передбач, який піксель засвітиться для `NUMPIXELS` 8, а який для 7. Перевір.

??? success "Рішення"
    Нижче лише `loop()` (і змінні перед `setup()`, якщо є). Верх програми — без змін з `neopixel_base.ino`.

    ```cpp title="middle.ino"
    void loop() {
      int middle = NUMPIXELS / 2;
      strip.setPixelColor(middle, 0, 0, 30);
      strip.show();
    }
    ```

    Для 8: `8 / 2 = 4`, п'ятий піксель (справжнього центру в парної смуги немає). Для 7: `7 / 2 = 3`, рівно посередині (0 1 2 **3** 4 5 6).

!!! example "Завдання 3. Чому піксель темний?"
    Хочемо 30 % від 255 у червоному каналі:
    ```cpp
    int percent = 30;
    int red = percent / 100 * 255;
    ```
    Передбач значення `red`, запусти, виправ формулу.

    ??? tip "Підказка"
        Порахуй вручну `30 / 100` у цілих числах. Можна змінити порядок дій, щоб ділення було останнім.

??? success "Рішення"
    Нижче лише `loop()` (і змінні перед `setup()`, якщо є). Верх програми — без змін з `neopixel_base.ino`.

    `red` дорівнює 0: спершу `30 / 100 = 0`, а `0 * 255 = 0`. Ділимо останнім:

    ```cpp title="percent.ino"
    void loop() {
      int percent = 30;
      int red = percent * 255 / 100;   // 7650 / 100 = 76
      strip.setPixelColor(0, red, 0, 0);
      strip.show();
    }
    ```

## 3. Змінна, яка змінюється { #increment }

Як змусити вогник крокувати: піксель 0, потім 1, потім 2…?

```cpp
pos = pos + 1;
```

У математиці це неможливо, але в програмі `=` означає «поклади в коробку»: спершу рахуємо праву частину зі старим значенням, потім кладемо результат у ту саму коробку.

| Довгий запис | Короткий | Назва |
|---|---|---|
| `pos = pos + 1;` | `pos++;` | інкремент |
| `pos = pos - 1;` | `pos--;` | декремент |
| `pos = pos + 2;` | `pos += 2;` | |

!!! note "Чому так"
    Змінна, оголошена всередині `loop()`, створюється заново на кожному колі. Щоб вона пам'ятала значення між колами, оголошуй її **перед** `setup()`.

!!! example "Завдання 4. Вогник крокує"
    Зроби вогник, що біжить 0 → 7 і знову з 0, крок 200 мс. Потім заміни `pos++` на `pos += 2` і передбач результат.

    ??? tip "Підказка"
        Після `pos++` перевір `if (pos >= NUMPIXELS)` і поверни на 0.

??? success "Рішення"
    Нижче лише `loop()` (і змінні перед `setup()`, якщо є). Верх програми — без змін з `neopixel_base.ino`.

    ```cpp title="runner.ino"
    int pos = 0;   // before setup(): keeps its value between loops

    void loop() {
      strip.clear();
      strip.setPixelColor(pos, 30, 0, 0);
      strip.show();
      delay(200);
      pos++;
      if (pos >= NUMPIXELS) {
        pos = 0;
      }
    }
    ```

    З `pos += 2` світяться лише парні пікселі 0, 2, 4, 6. Для 8 пікселів `pos` після 6 стає 8 і повертається на 0. Для смуги з 7 пікселів після 6 буде 8 → 0, і піксель 7 теж ніколи не світиться.

!!! example "Завдання 5 ★. По колу без `if`"
    Заміни `pos++` і весь `if` одним рядком з остачею `%`.

    ??? tip "Підказка"
        Порахуй `(7 + 1) % 8`.

??? success "Рішення"
    ```cpp
    pos = (pos + 1) % NUMPIXELS;   // 0 1 2 ... 7 0 1 ...
    ```

## 4. Цикл `for` { #for }

Вісім однакових рядків `setPixelColor(0…7, ...)` відрізняються лише номером, і щоразу на 1. Для такого повторення є цикл `for`:

```cpp
for (int i = 0; i < 8; i++) {
  strip.setPixelColor(i, 0, 0, 30);
}
```

1. **Старт** `int i = 0` — виконується один раз.
2. **Умова** `i < 8` — перевіряється перед кожним колом. Правда — ще коло, неправда — вихід.
3. **Крок** `i++` — після кожного кола.

`i < 8` — це вісім кіл: 0…7. Замість числа 8 краще писати `NUMPIXELS`, тоді цикл підійде для будь-якої смуги.

!!! info "Контекст"
    `loop()` повторює всю програму. `for` виконує свою частину кілька разів за **один** прохід `loop()`.

!!! example "Завдання 6. Шкала"
    Засвіти перші `n` пікселів зеленим (`int n = 5;`). Перевір для `n` = 0, 3, 8: скільки пікселів світиться?

??? success "Рішення"
    Нижче лише `loop()` (і змінні перед `setup()`, якщо є). Верх програми — без змін з `neopixel_base.ino`.

    ```cpp title="bar.ino"
    void loop() {
      int n = 5;
      strip.clear();
      for (int i = 0; i < n; i++) {
        strip.setPixelColor(i, 0, 30, 0);
      }
      strip.show();
    }
    ```

    Світиться рівно `n` пікселів: 0, 3, 8. Для `n = 0` умова `0 < 0` неправдива одразу, тіло не виконується жодного разу.

!!! example "Завдання 7. Шкала з ручкою"
    Додай потенціометр на `A0` (як у [темі про `analogRead`](analog-input.md)) і обчисли `n` з показу ручки, щоб шкала росла від 0 до 8 пікселів.

    ??? tip "Підказка"
        0…8 пікселів — це 9 станів. Вираз `analogRead(A0) * 9 / 1024` ділить 0…1023 на 9 майже рівних частин. Для такого перерахунку діапазонів є готова функція [`map()`](https://docs.arduino.cc/language-reference/en/functions/math/map/).

??? success "Рішення"
    Нижче лише `loop()` (і змінні перед `setup()`, якщо є). Верх програми — без змін з `neopixel_base.ino`.

    ```cpp title="bar_pot.ino"
    void loop() {
      int n = analogRead(A0) * 9 / 1024;   // 0..8
      strip.clear();
      for (int i = 0; i < n; i++) {
        strip.setPixelColor(i, 0, 30, 0);
      }
      strip.show();
      delay(50);
    }
    ```

    Найбільше проміжне значення `1023 * 9 = 9207` ще вміщається в `int` Arduino Uno (до 32 767).

!!! example "Завдання 8–10. Зроби сам"
    8. **Маяк:** піксель 0 спалахує 3 рази поспіль, потім пауза 1 с. Потім зроби 5 спалахів, змінивши одне число.
    9. **Через один:** засвіти пікселі 0, 2, 4, 6; потім змінивши лише старт — 1, 3, 5, 7.
    10. **Заповнення:** смуга заповнюється поступово 1, 2 … 8 пікселів; потім справа наліво.

    ??? tip "Підказки"
        8. У тілі циклу: увімкнути, пауза, вимкнути, пауза; після циклу довга пауза.
        9. Крок `i += 2`.
        10. `show()` і `delay()` всередині циклу, щоб бачити кожен крок. Справа наліво: старт `NUMPIXELS - 1`, умова `i >= 0`, крок `i--`.

??? success "Рішення 8–10"
    Нижче лише `loop()` (і змінні перед `setup()`, якщо є). Верх програми — без змін з `neopixel_base.ino`.

    ```cpp title="beacon.ino"
    #define FLASHES 3   // 5 flashes: change only this number

    void loop() {
      for (int k = 0; k < FLASHES; k++) {
        strip.setPixelColor(0, 30, 30, 30);
        strip.show();
        delay(150);
        strip.clear();
        strip.show();
        delay(150);
      }
      delay(1000);
    }
    ```

    ```cpp title="every_other.ino"
    void loop() {
      strip.clear();
      for (int i = 0; i < NUMPIXELS; i += 2) {   // start 1 -> 1, 3, 5, 7
        strip.setPixelColor(i, 0, 0, 30);
      }
      strip.show();
    }
    ```

    ```cpp title="fill.ino"
    void loop() {
      strip.clear();
      for (int i = 0; i < NUMPIXELS; i++) {      // left to right
        strip.setPixelColor(i, 30, 10, 0);
        strip.show();
        delay(150);
      }
      strip.clear();
      for (int i = NUMPIXELS - 1; i >= 0; i--) { // right to left
        strip.setPixelColor(i, 30, 10, 0);
        strip.show();
        delay(150);
      }
    }
    ```

!!! example "Завдання 11 ★★. Плавне розгоряння"
    Уся смуга плавно розгоряється від 0 до 80 і гасне назад. Тут цикл усередині циклу.

    ??? tip "Підказка"
        Зовнішній цикл змінює яскравість `b` від 0 до 80 з кроком 5, внутрішній малює всі пікселі кольором `(b, 0, 0)`.

??? success "Рішення"
    Нижче лише `loop()` (і змінні перед `setup()`, якщо є). Верх програми — без змін з `neopixel_base.ino`.

    ```cpp title="breathe.ino"
    void loop() {
      for (int b = 0; b <= 80; b += 5) {         // brighter
        for (int i = 0; i < NUMPIXELS; i++) {
          strip.setPixelColor(i, b, 0, 0);
        }
        strip.show();
        delay(30);
      }
      for (int b = 80; b >= 0; b -= 5) {         // dimmer
        for (int i = 0; i < NUMPIXELS; i++) {
          strip.setPixelColor(i, b, 0, 0);
        }
        strip.show();
        delay(30);
      }
    }
    ```

## 5. На справжніх світлодіодах { #real-leds }

Цикл працює і зі звичайними світлодіодами, тільки лічильник тепер — номер піна. Схема: 4 світлодіоди з резисторами 330 Ом на `D4`–`D7`.

<figure markdown="block" id="fig-four-leds">

![Чотири світлодіоди на D4–D7](imgs/circuits/four-leds-real.svg)

<figcaption>Чотири світлодіоди з резисторами на D4–D7 (на схемі 220 Ом; підійде й 330 Ом)</figcaption>

</figure>

```cpp title="four_leds.ino"
void setup() {
  for (int pin = 4; pin <= 7; pin++) {
    pinMode(pin, OUTPUT);
  }
}

void loop() {
  for (int pin = 4; pin <= 7; pin++) {
    digitalWrite(pin, HIGH);
  }
  delay(500);
  for (int pin = 4; pin <= 7; pin++) {
    digitalWrite(pin, LOW);
  }
  delay(500);
}
```

!!! example "Завдання 12–14. Зроби сам"
    12. **Біжучий вогник** `D4 → D7`: у тілі циклу увімкнути, пауза 200 мс, вимкнути.
    13. **Драбинка в часі:** `D4` світить 100 мс, `D5` — 200, `D6` — 300, `D7` — 400. Одна формула в `delay()`.
    14. **Назад:** вогник `D7 → D4`.

    ??? tip "Підказки"
        13. Вираз з `pin`: перевір його для 4, 5, 6, 7. 14. Старт 7, умова `pin >= 4`, крок `pin--`.

??? success "Рішення 12–14"
    `setup()` — як у `four_leds.ino`.

    ```cpp title="runner_leds.ino"
    void loop() {
      for (int pin = 4; pin <= 7; pin++) {
        digitalWrite(pin, HIGH);
        delay(200);
        digitalWrite(pin, LOW);
      }
    }
    ```

    ```cpp title="ladder.ino"
    void loop() {
      for (int pin = 4; pin <= 7; pin++) {
        digitalWrite(pin, HIGH);
        delay((pin - 3) * 100);   // 4 -> 100, 5 -> 200, 6 -> 300, 7 -> 400
        digitalWrite(pin, LOW);
      }
    }
    ```

    ```cpp title="runner_back.ino"
    void loop() {
      for (int pin = 7; pin >= 4; pin--) {
        digitalWrite(pin, HIGH);
        delay(200);
        digitalWrite(pin, LOW);
      }
    }
    ```

## Самоперевірка { #self-check }

!!! question "Самоперевірка"
    1. Чому пікселя з номером 8 немає у смузі з 8 пікселів?
    2. Чим відрізняється `show()` після `for` від `show()` усередині `for`?
    3. Скільки разів спрацює тіло `for (int i = 1; i < 8; i += 2)`?
    4. Скільки буде `30 / 100 * 255` у цілих числах?

    ??? success "Відповіді"
        1. Номери 0…7: восьмий за рахунком має номер 7.
        2. Після циклу показує готову картинку цілком, усередині (з паузою) — кожен крок.
        3. Чотири: `i` = 1, 3, 5, 7.
        4. 0, бо спершу `30 / 100 = 0`.

## Джерела

- Arduino Language Reference: [`for`](https://docs.arduino.cc/language-reference/en/structure/control-structure/for/), [`int`](https://docs.arduino.cc/language-reference/en/variables/data-types/int/), [`float`](https://docs.arduino.cc/language-reference/en/variables/data-types/float/), [`%`](https://docs.arduino.cc/language-reference/en/structure/arithmetic-operators/remainder/), [`++`](https://docs.arduino.cc/language-reference/en/structure/compound-operators/increment/), [`map()`](https://docs.arduino.cc/language-reference/en/functions/math/map/)
- Adafruit: [NeoPixel Überguide — Arduino Library Use](https://learn.adafruit.com/adafruit-neopixel-uberguide/arduino-library-use)

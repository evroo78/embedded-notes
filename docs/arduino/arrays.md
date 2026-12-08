---
icon: material/code-array
---

# Масиви: піни, сигнали й послідовність «Меморі» { #arrays }

__Мета:__ зберігати список чисел під одним іменем, звертатися до кожного за номером і обробляти весь список одним циклом.

Перед цим: [цикл `for`](loops.md), [кнопка і `random`](button.md).

!!! abstract "Коротко"
    - Масив (array) — ряд пронумерованих комірок одного типу під одним іменем: `int ledPins[4] = {7, 6, 5, 4};`.
    - Індекс рахується з 0: у масиві з 4 елементів індекси 0…3. Умова циклу — `i < розмір`, а не `<=`.
    - Масив пінів дозволяє пройти циклом по пінах, які йдуть не підряд.
    - Один індекс може зв'язувати кілька масивів, а масив може зберігати номери для іншого масиву: `ledPins[sequence[k]]`.

## 1. Навіщо масиви { #why }

У [темі про цикли](loops.md#real-leds) світлодіоди стояли на пінах 4, 5, 6, 7, і лічильник циклу був номером піна. А якщо вони на пінах 3, 7, 12 і 9? Формули тут немає. У справжніх пристроях піни часто розкидані, бо так зручніше розвести доріжки. Те саме з тривалостями сигналів, кольорами, порядком спалахів: це просто список чисел.

## 2. Що таке масив { #array }

```cpp
int ledPins[4] = {7, 6, 5, 4};
```

- `int` — тип **кожного** елемента;
- `ledPins` — ім'я масиву;
- `[4]` — скільки комірок;
- `{7, 6, 5, 4}` — що лежить у комірках, по порядку.

```cpp
ledPins[0]        // 7: first element
ledPins[3]        // 4: last element
ledPins[1] = 9;   // now {7, 9, 5, 4}
```

Номер комірки — **індекс** (index), рахується з нуля, як номери пікселів на смузі.

!!! example "Завдання 1. Малюнок з масиву (NeoPixel)"
    Візьми [паспорт смуги](loops.md#neopixel) і масив яскравостей `{5, 15, 30, 60, 60, 30, 15, 5}`. Одним циклом засвіти кожен піксель `i` червоним з яскравістю з комірки `i`. Передбач картинку, потім запусти.

    Зверни увагу: картинка тепер живе в **даних**, а не в коді. Щоб намалювати інше, змінюєш лише числа.

??? success "Рішення"
    Верх програми — з `neopixel_base.ino`, нижче масив і `loop()`.

    ```cpp title="levels.ino"
    int levels[NUMPIXELS] = {5, 15, 30, 60, 60, 30, 15, 5};

    void loop() {
      for (int i = 0; i < NUMPIXELS; i++) {
        strip.setPixelColor(i, levels[i], 0, 0);
      }
      strip.show();
    }
    ```

    Картинка: тьмяні краї, найяскравіший центр (пікселі 3 і 4).

!!! example "Завдання 2. Свій малюнок"
    1. Зміни лише числа в масиві, щоб світився кожен другий піксель.
    2. Покажи масив задом наперед, **не змінюючи** сам масив.

    ??? tip "Підказка"
        Піксель 0 має взяти останній елемент, піксель 7 — перший. Склади вираз з `NUMPIXELS` та `i` і перевір його для `i` = 0 і `i` = 7.

??? success "Рішення"
    1. Наприклад, `int levels[NUMPIXELS] = {30, 0, 30, 0, 30, 0, 30, 0};`. Цикл той самий.
    2. Задом наперед:

    ```cpp title="levels_reversed.ino"
    void loop() {
      for (int i = 0; i < NUMPIXELS; i++) {
        // i = 0 -> levels[7], i = 7 -> levels[0]
        strip.setPixelColor(i, levels[NUMPIXELS - 1 - i], 0, 0);
      }
      strip.show();
    }
    ```

## 3. Масив пінів { #pin-array }

Схема гри «Меморі» без кнопок: 4 світлодіоди з резисторами 330 Ом і активний зумер.

| Пін | Що |
|---|---|
| `D7` | червоний |
| `D6` | зелений |
| `D5` | жовтий |
| `D4` | синій |
| `D2` | зумер, `+` до піна |

<figure markdown="block" id="fig-four-leds">

![Чотири світлодіоди на D4–D7](imgs/circuits/four-leds-real.svg)

<figcaption>Світлодіоди «Меморі» на D7–D4 (зумер на D2 на схемі не показано)</figcaption>

</figure>

```cpp title="leds_any_order.ino"
#define LED_COUNT 4
int ledPins[LED_COUNT] = {7, 5, 6, 4};

void setup() {
  for (int i = 0; i < LED_COUNT; i++) {
    pinMode(ledPins[i], OUTPUT);
  }
}

void loop() {
  for (int i = 0; i < LED_COUNT; i++) {
    digitalWrite(ledPins[i], HIGH);
    delay(200);
    digitalWrite(ledPins[i], LOW);
  }
}
```

Розмір записано через `#define LED_COUNT 4`: в оголошенні масиву й в умові циклу стоїть те саме ім'я, і вони не розійдуться.

!!! example "Завдання 3. Вогник у будь-якому порядку"
    Передбач порядок кольорів для `leds_any_order.ino`. Потім зміни **лише масив**, щоб вогник ішов по пінах 4, 5, 6, 7. Код циклів не чіпай.

??? success "Рішення"
    Піни 7, 5, 6, 4 — це червоний, жовтий, зелений, синій. Новий порядок:

    ```cpp
    int ledPins[LED_COUNT] = {4, 5, 6, 7};
    ```

!!! example "Завдання 4. Туди й назад"
    Вогник іде 7 → 6 → 5 → 4 і назад, без повторів на краях. Заведи окремий масив `path`.

    ??? tip "Підказка"
        Скільки елементів у `path`, якщо крайні не повторюються? Один пін може бути в масиві кілька разів. `pinMode` залишається через `ledPins`.

??? success "Рішення"
    ```cpp title="back_and_forth.ino"
    #define LED_COUNT 4
    #define PATH_LEN 6
    int ledPins[LED_COUNT] = {7, 6, 5, 4};
    int path[PATH_LEN] = {7, 6, 5, 4, 5, 6};   // then loop() starts again from 7

    void setup() {
      for (int i = 0; i < LED_COUNT; i++) {
        pinMode(ledPins[i], OUTPUT);
      }
    }

    void loop() {
      for (int i = 0; i < PATH_LEN; i++) {
        digitalWrite(path[i], HIGH);
        delay(200);
        digitalWrite(path[i], LOW);
      }
    }
    ```

### Межі масиву

!!! danger "Незворотно"
    У масиві з 4 елементів **немає** `ledPins[4]`. Arduino не зупинить програму й не покаже помилку: він прочитає (або, що гірше, запише) пам'ять за масивом, де лежать інші змінні. Такі помилки важко знайти. У C це називається undefined behavior, і на STM32 вона так само небезпечна.

## 4. Масив тривалостей { #durations }

Активний зумер вміє лише пищати (`HIGH`) або мовчати (`LOW`). Щоб кожен світлодіод мав свій сигнал, різнимо **тривалість**: ще один масив тієї самої довжини.

```cpp
int ledPins[LED_COUNT] = {7, 6, 5, 4};
int beepMs[LED_COUNT]  = {80, 120, 160, 240};
```

Один індекс `i` зв'язує обидва: `ledPins[i]` — який світлодіод, `beepMs[i]` — скільки пищати.

!!! example "Завдання 5. Кожному свій сигнал"
    По черзі вмикай світлодіод і зумер разом на `beepMs[i]` мс, потім пауза 300 мс. Передбач, у якого світлодіода сигнал найдовший.

    ??? tip "Підказка"
        Тіло циклу з `leds_any_order.ino`, але `delay(beepMs[i])` і ще дві команди для зумера. Не забудь `pinMode` для зумера.

??? success "Рішення"
    ```cpp title="led_beeps.ino"
    #define LED_COUNT 4
    #define BUZZER 2
    int ledPins[LED_COUNT] = {7, 6, 5, 4};
    int beepMs[LED_COUNT]  = {80, 120, 160, 240};

    void setup() {
      for (int i = 0; i < LED_COUNT; i++) {
        pinMode(ledPins[i], OUTPUT);
      }
      pinMode(BUZZER, OUTPUT);
    }

    void loop() {
      for (int i = 0; i < LED_COUNT; i++) {
        digitalWrite(ledPins[i], HIGH);
        digitalWrite(BUZZER, HIGH);
        delay(beepMs[i]);
        digitalWrite(ledPins[i], LOW);
        digitalWrite(BUZZER, LOW);
        delay(300);
      }
    }
    ```

    Найдовший сигнал (240 мс) у синього на `D4`, бо він останній в обох масивах.

!!! example "Завдання 6 ★. SOS"
    Зумер подає SOS: три коротких (200 мс), три довгих (600 мс), три коротких. Тривалості — у масиві з 9 чисел, пауза між сигналами 200 мс, після всього 1500 мс.

??? success "Рішення"
    ```cpp title="sos.ino"
    #define BUZZER 2
    #define SOS_LEN 9
    int sos[SOS_LEN] = {200, 200, 200, 600, 600, 600, 200, 200, 200};

    void setup() {
      pinMode(BUZZER, OUTPUT);
    }

    void loop() {
      for (int i = 0; i < SOS_LEN; i++) {
        digitalWrite(BUZZER, HIGH);
        delay(sos[i]);
        digitalWrite(BUZZER, LOW);
        delay(200);
      }
      delay(1500);
    }
    ```

## 5. Масив послідовності { #sequence }

Гра «Меморі» показує випадкову послідовність кольорів, а потім гравець повторює її кнопками. Щоб перевірити відповідь, гра має **запам'ятати**, що показала.

Зручно зберігати не пін, а номер світлодіода 0…3. А вже `ledPins` перетворить номер на пін:

```cpp
int pin = ledPins[sequence[k]];
// sequence[k] = 2  ->  ledPins[2] = 5  ->  LED on D5
```

Читаємо зсередини назовні: `sequence[k]` дає номер, `ledPins[номер]` дає пін.

!!! example "Завдання 7. Показ послідовності"
    1. Оголоси `int sequence[LEN];` з `#define LEN 5` (без `{}`: комірки створено, значення запишемо самі).
    2. У `setup()` заповни її випадковими числами 0…3 (не забудь `randomSeed`).
    3. У `loop()` покажи послідовність: кожен світлодіод 400 мс, пауза 200 мс, після всієї послідовності 2 с.
    4. Чи змінюється послідовність, поки програма працює? А після перезапуску?

    ??? tip "Підказка"
        Два цикли з різними лічильниками: один у `setup()` заповнює масив, другий у `loop()` показує. Для заповнення знадобиться [`random(0, 4)`](button.md#random).

??? success "Рішення"
    ```cpp title="show_sequence.ino"
    #define LED_COUNT 4
    #define LEN 5
    int ledPins[LED_COUNT] = {7, 6, 5, 4};
    int sequence[LEN];

    void setup() {
      for (int i = 0; i < LED_COUNT; i++) {
        pinMode(ledPins[i], OUTPUT);
      }
      randomSeed(analogRead(A0));        // A0 is not connected
      for (int k = 0; k < LEN; k++) {
        sequence[k] = random(0, 4);      // LED number 0..3
      }
    }

    void loop() {
      for (int k = 0; k < LEN; k++) {
        int pin = ledPins[sequence[k]];
        digitalWrite(pin, HIGH);
        delay(400);
        digitalWrite(pin, LOW);
        delay(200);
      }
      delay(2000);
    }
    ```

    4. Поки програма працює, послідовність та сама: її заповнює `setup()`, а він виконується один раз. Після перезапуску вона нова завдяки `randomSeed`.

Далі: [функції](seven-segment.md) — як дати шматку коду ім'я, наприклад `showSequence()`.

## Самоперевірка { #self-check }

!!! question "Самоперевірка"
    `int a[4] = {7, 6, 5, 4};`

    1. Що лежить у `a[0]`? А в `a[3]`?
    2. Чому немає `a[4]`?
    3. `sequence = {2, 0, 3}`, `ledPins = {7, 6, 5, 4}`. Які піни засвітяться?

    ??? success "Відповіді"
        1. 7 і 4.
        2. Елементів чотири, індекси лише 0…3.
        3. 5, 7, 4.

## Джерела

- Arduino Language Reference: [`array`](https://docs.arduino.cc/language-reference/en/variables/data-types/array/), [`for`](https://docs.arduino.cc/language-reference/en/structure/control-structure/for/), [`random()`](https://docs.arduino.cc/language-reference/en/functions/random-numbers/random/)
- Arduino: [Arrays (built-in example)](https://docs.arduino.cc/built-in-examples/control-structures/Arrays/)

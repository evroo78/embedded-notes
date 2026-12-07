---
icon: material/traffic-light-outline
---

# Світлофор за циклограмою { #traffic-light }

__Мета:__ навчитися записувати розклад роботи виходів часовою діаграмою (циклограмою) і перекладати її в код і назад.

Перед цим: [два світлодіоди, `#define` і змінні](led-blink.md).

!!! abstract "Коротко"
    - Циклограма (timing diagram): по горизонталі час, по рядку на кожен вихід, заповнений блок = `HIGH`.
    - `delay()` задає **ширину** блока, пара команд `digitalWrite()` — **межу** між блоками.
    - Кожна зміна на межі — окрема команда: що згасає — `LOW`, що додається — `HIGH`.
    - Номери пінів — `#define`, тривалості — змінні вгорі програми.

## 1. Розклад світлофора { #schedule }

| Фаза | Що світить | Тривалість |
|---|---|---|
| 1 | зелений | 5 с |
| 2 | жовтий | 1 с |
| 3 | червоний | 5 с |
| 4 | червоний + жовтий | 1 с |

Таблиця зручна для людини, але з неї важко побачити, що відбувається **одночасно**. Для цього малюють циклограму.

<figure markdown="block" id="fig-traffic-cyclogram">

![Циклограма світлофора](imgs/traffic-light-cyclogram.svg){ width="620" }

<figcaption>Циклограма одного циклу світлофора (12 с). Заповнений блок — світлодіод світиться</figcaption>

</figure>

!!! note "Чому так"
    Циклограми (timing diagrams) — щоденний інструмент embedded-інженера. У datasheet так показують сигнали SPI, I2C, UART, а на осцилографі чи логічному аналізаторі ти побачиш саме таку картинку від своєї програми.

## 2. Від діаграми до коду { #diagram-to-code }

1. Йдемо по діаграмі зліва направо.
2. На кожній вертикальній межі записуємо, **що вмикається** (`HIGH`).
3. І **що вимикається** (`LOW`).
4. Скільки триває фаза до наступної межі — у `delay()`.

`loop()` повторює цикл без кінця, тож окремого «повтори» не треба.

Схема: три світлодіоди з резисторами 220 Ом на пінах 8 (зелений), 9 (жовтий), 10 (червоний).

<figure markdown="block" id="fig-traffic-light">

![Світлофор на D8–D10](imgs/circuits/traffic-light-real.svg)

<figcaption>Світлофор: червоний D10, жовтий D9, зелений D8</figcaption>

</figure>

!!! example "Завдання 1. Світлофор"

    1. Вгорі програми задай піни через `#define`, а тривалості — змінними (`green_ms`, `yellow_ms`, `red_ms`).
    2. Напиши `loop()` строго за циклограмою, межа за межею.
    3. Запусти в Tinkercad і звір із діаграмою.

    ??? tip "Підказка"
        На межі 0 с нічого не вимикається (це початок), але не забудь, що після останньої фази (червоний + жовтий) обидва мають згаснути, перш ніж знову ввімкнеться зелений. Порахуй: у правильній програмі рівно 4 виклики `delay()`.

??? success "Рішення"
    ```cpp title="traffic_light.ino"
    #define GREEN  8
    #define YELLOW 9
    #define RED    10

    int green_ms  = 5000;
    int yellow_ms = 1000;
    int red_ms    = 5000;

    void setup() {
      pinMode(GREEN, OUTPUT);
      pinMode(YELLOW, OUTPUT);
      pinMode(RED, OUTPUT);
    }

    void loop() {
      // 0 s: green on
      digitalWrite(GREEN, HIGH);
      delay(green_ms);
      // 5 s: green off, yellow on
      digitalWrite(GREEN, LOW);
      digitalWrite(YELLOW, HIGH);
      delay(yellow_ms);
      // 6 s: yellow off, red on
      digitalWrite(YELLOW, LOW);
      digitalWrite(RED, HIGH);
      delay(red_ms);
      // 11 s: yellow on, red stays on
      digitalWrite(YELLOW, HIGH);
      delay(yellow_ms);
      // 12 s: red and yellow off, the cycle starts again
      digitalWrite(RED, LOW);
      digitalWrite(YELLOW, LOW);
    }
    ```

## 3. Від коду до діаграми { #code-to-diagram }

!!! example "Завдання 2. Знайди помилку"
    Хтось написав світлофор, але на дорозі видно, що жовтий світить **увесь** час разом із червоним. Намалюй циклограму цього коду на папері й знайди, якої команди бракує.

    ```cpp title="traffic_bug.ino"
    void loop() {
      digitalWrite(GREEN, HIGH);
      delay(green_ms);
      digitalWrite(GREEN, LOW);
      digitalWrite(YELLOW, HIGH);
      delay(yellow_ms);
      digitalWrite(RED, HIGH);
      delay(red_ms);
      digitalWrite(YELLOW, HIGH);
      delay(yellow_ms);
      digitalWrite(RED, LOW);
      digitalWrite(YELLOW, LOW);
    }
    ```

    ??? success "Відповідь"
        Після першого жовтого немає `digitalWrite(YELLOW, LOW);`, тому жовтий не гасне, коли вмикається червоний. Порада: забудь одну команду `LOW` у своїй робочій програмі навмисно й подивись, як це виглядає в симуляторі.

!!! example "Завдання 3 (виклик)"
    1. Зелений перед вимкненням блимає 3 рази (по 0,5 с світить / не світить). Спершу домалюй циклограму, потім код.
    2. Зміни тривалості лише через змінні вгорі. Скільки рядків довелося правити?

    ??? tip "Підказка"
        Три однакові блимання — шість однакових рядків. Наступна тема, [цикли](loops.md), покаже, як це скоротити.

??? success "Рішення"
    ```cpp title="traffic_light_blink.ino"
    #define GREEN  8
    #define YELLOW 9
    #define RED    10

    int green_ms  = 5000;
    int yellow_ms = 1000;
    int red_ms    = 5000;
    int blink_ms  = 500;

    void setup() {
      pinMode(GREEN, OUTPUT);
      pinMode(YELLOW, OUTPUT);
      pinMode(RED, OUTPUT);
    }

    void loop() {
      digitalWrite(GREEN, HIGH);
      delay(green_ms);
      // green blinks 3 times: off 0.5 s, on 0.5 s
      digitalWrite(GREEN, LOW);
      delay(blink_ms);
      digitalWrite(GREEN, HIGH);
      delay(blink_ms);
      digitalWrite(GREEN, LOW);
      delay(blink_ms);
      digitalWrite(GREEN, HIGH);
      delay(blink_ms);
      digitalWrite(GREEN, LOW);
      delay(blink_ms);
      digitalWrite(GREEN, HIGH);
      delay(blink_ms);
      // then as before
      digitalWrite(GREEN, LOW);
      digitalWrite(YELLOW, HIGH);
      delay(yellow_ms);
      digitalWrite(YELLOW, LOW);
      digitalWrite(RED, HIGH);
      delay(red_ms);
      digitalWrite(YELLOW, HIGH);
      delay(yellow_ms);
      digitalWrite(RED, LOW);
      digitalWrite(YELLOW, LOW);
    }
    ```

    Цикл тепер триває 15 с. Щоб змінити тривалості, правимо лише рядки зі змінними вгорі, код у `loop()` не чіпаємо.

## Самоперевірка { #self-check }

!!! question "Самоперевірка"
    1. Скільки триває повний цикл світлофора?
    2. Через скільки секунд від початку циклу вмикається червоний?
    3. У який момент червоний і жовтий горять разом?

    ??? success "Відповіді"
        1. 12 с. 2. Через 6 с. 3. З 11-ї по 12-ту секунду.

## Джерела

- Arduino Language Reference: [`digitalWrite()`](https://docs.arduino.cc/language-reference/en/functions/digital-io/digitalwrite/), [`delay()`](https://docs.arduino.cc/language-reference/en/functions/time/delay/)

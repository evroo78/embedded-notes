---
icon: material/timer-outline
---

# `millis()`: дії без `delay` { #millis }

__Мета:__ робити дію «коли настав час» замість `delay()`, щоб плата встигала кілька справ одночасно й не губила натискань кнопки.

Перед цим: [функції](seven-segment.md#function), [кнопка і фронт](button.md#edge), [смуга NeoPixel](loops.md#neopixel).

!!! abstract "Коротко"
    - `delay(300)` — плата 300 мс стоїть і **нічого не перевіряє**.
    - `millis()` — скільки мілісекунд минуло від увімкнення плати. Годинник іде сам.
    - Час зберігаємо в `unsigned long`: `int` переповнюється вже через 32,8 с.
    - Шаблон: `if (millis() - lastMs >= interval) { lastMs = millis(); /* action */ }`.
    - Кожен незалежний таймер — своя змінна часу і свій `if`.

## 1. Навіщо { #why }

Уяви робота-машинку: він бачить перешкоду і 3 с від'їжджає назад. Якщо написати це як `delay(3000)`, три секунди робот сліпий і глухий: не бачить другої перешкоди, не чує пульта, фари застигли.

Так працює майже вся техніка: є дія, що **триває** (відлік, рух, блимання), і подія, яку **не можна пропустити** (кнопка, датчик). Мікрохвильовка рахує час і чує дверцята, світлофор перемикає кольори і чує кнопку пішохода.

Схема для всієї теми (Tinkercad): смуга NeoPixel 8 пікселів на `D6`, кнопка між `5V` і `D9`, резистор 10 кОм від `D9` до `GND`.

## 2. Що робить `delay` { #delay-problem }

!!! example "Завдання 1. Влуч у 5"
    Вогник біжить по колу кожні 300 мс, піксель 5 зелений — ціль. Натисни 10 разів, коли вогник на цілі. Скільки влучань зарахувала гра?

    ```cpp title="hit5_delay.ino"
    #include <Adafruit_NeoPixel.h>
    #define DATA_PIN 6
    #define NUMPIXELS 8
    #define BTN 9
    #define TARGET 5

    Adafruit_NeoPixel strip(NUMPIXELS, DATA_PIN, NEO_GRB + NEO_KHZ800);

    int pos = 0;
    int score = 0;

    void setup() {
      strip.begin();
      pinMode(BTN, INPUT);
      Serial.begin(9600);
    }

    void loop() {
      strip.clear();
      strip.setPixelColor(TARGET, 0, 30, 0);  // target
      strip.setPixelColor(pos, 30, 0, 0);     // runner
      strip.show();

      if (digitalRead(BTN) == HIGH && pos == TARGET) {
        score++;
        Serial.print("Hit! Score: ");
        Serial.println(score);
      }

      delay(300);
      pos = (pos + 1) % NUMPIXELS;
    }
    ```

Плата малює вогник, **один раз** перевіряє кнопку і засинає на 300 мс. Коротке натискання триває 100–150 мс. Якщо воно потрапило на «сон», плата про нього не дізнається. Тому довгі натискання спрацьовують частіше.

**Макарони.** Варимо 10 хвилин. Якщо стояти над каструлею, не почуємо телефон. Краще запам'ятати, коли поставили, і, проходячи повз, поглядати на годинник: «минуло 10 хвилин?». Між поглядами ми вільні. Платі для цього потрібні годинник і пам'ять, коли була остання дія.

## 3. Годинник плати: `millis()` { #millis-clock }

`millis()` повертає, скільки мілісекунд минуло від увімкнення (або перезапуску) плати. Годинник іде сам, навіть поки плата стоїть у `delay`.

| Тип | Найбільше значення | Скільки це часу |
|---|---|---|
| `int` (Arduino Uno) | 32 767 | ≈ 33 с |
| `unsigned long` | 4 294 967 295 | ≈ 49 днів |

`unsigned` означає «без знака»: лише 0 і додатні числа, зате вдвічі більший діапазон.

!!! warning "Типові помилки"
    Для часу **завжди** `unsigned long`. З `int lastMs` гра працює пів хвилини, а потім умова таймера стає правдивою на кожному проході `loop()`, і вогник «божеволіє». Перевір у Tinkercad: зміни тип і почекай 33 с.

!!! example "Завдання 2. Відчуй 5 секунд"
    Перше натискання — старт, друге — стоп; програма друкує в Serial Monitor, скільки мілісекунд минуло між ними. Зроби 5 спроб і запиши результати: це вже дані вимірювань.

    ??? tip "Підказка"
        Потрібні змінні перед `setup()`: `unsigned long start` і `int running` (0 — чекаємо, 1 — рахуємо), плюс `prev` для фронту. Час між натисканнями — різниця двох показів `millis()`.

??? success "Рішення"
    ```cpp title="feel_5s.ino"
    #define BTN 9

    int prev = LOW;
    int running = 0;            // 0: waiting, 1: counting
    unsigned long start = 0;

    void setup() {
      pinMode(BTN, INPUT);
      Serial.begin(9600);
    }

    void loop() {
      int now = digitalRead(BTN);
      if (now == HIGH && prev == LOW) {
        if (running == 0) {
          start = millis();
          running = 1;
          Serial.println("Start");
        } else {
          unsigned long elapsed = millis() - start;
          running = 0;
          Serial.print("Time, ms: ");
          Serial.println(elapsed);
        }
      }
      prev = now;
      delay(20);   // debounce; 20 ms is small compared with 5 s
    }
    ```

!!! info "Контекст"
    Tinkercad іноді рахує час повільніше за справжній: подивись на лічильник часу симуляції вгорі.

## 4. Чи настав час? { #non-blocking }

`loop()` пробігає тисячі разів за секунду. На кожному проході плата питає: «від останнього кроку минуло 300 мс?». Ні — йде далі й встигає перевірити кнопку. Так — робить крок і запам'ятовує час.

```cpp
unsigned long lastMs = 0;   // declared before setup(): must survive between passes

void loop() {
  if (millis() - lastMs >= 300) {   // is it time?
    lastMs = millis();              // remember when
    // one step of the action
  }
  // other work runs on every pass
}
```

**Приклад.** `lastMs = 1200`. Прохід, коли `millis() = 1350`: минуло 150, ще ні. Прохід, коли `millis() = 1510`: минуло 310, робимо крок, `lastMs = 1510`.

!!! example "Завдання 3. Влуч у 5 — чесно"
    Перепиши `loop()` з завдання 1 без жодного `delay`: крок вогника за шаблоном «чи настав час», а кнопку перевіряй на кожному проході з фронтом `now`/`prev`. Влучання друкує `Hit!`, натискання не на цілі — `Miss`. Тепер зараховуються всі влучання?

    ??? tip "Підказка"
        Малювання смуги переїжджає всередину `if` таймера: перемальовувати треба лише тоді, коли вогник зробив крок.

??? success "Рішення"
    Верх програми (`#include`, `#define`, `strip`) — як у `hit5_delay.ino`.

    ```cpp title="hit5_millis.ino"
    int pos = 0;
    int score = 0;
    int prev = LOW;
    unsigned long lastMs = 0;

    void setup() {
      strip.begin();
      pinMode(BTN, INPUT);
      Serial.begin(9600);
    }

    void loop() {
      if (millis() - lastMs >= 300) {
        lastMs = millis();
        pos = (pos + 1) % NUMPIXELS;
        strip.clear();
        strip.setPixelColor(TARGET, 0, 30, 0);
        strip.setPixelColor(pos, 30, 0, 0);
        strip.show();
      }

      int now = digitalRead(BTN);
      if (now == HIGH && prev == LOW) {
        if (pos == TARGET) {
          score++;
          Serial.print("Hit! Score: ");
          Serial.println(score);
        } else {
          Serial.println("Miss");
        }
      }
      prev = now;
    }
    ```

    Тепер кнопка перевіряється тисячі разів за секунду, і зараховується кожне влучання. У Tinkercad кнопка не брязкотить; на справжній кнопці одне натискання може дати два `Miss`. Захист без `delay`: ще один таймер, який ігнорує натискання, що прийшли раніше ніж через 50 мс після попереднього.

## 5. Дві кульки { #two-timers }

Червона кулька робить крок кожні 150 мс, синя — кожні 400 мс.

!!! example "Завдання 4. Дві кульки з `delay`"
    Напиши функцію `draw()`, що малює обидві кульки, і `loop()`: крок червоної, `draw()`, `delay(150)`, крок синьої, `draw()`, `delay(400)`. Червона швидша за синю?

    ??? info "Що відбувається"
        Один прохід `loop()` триває 150 + 400 = 550 мс, і кожна кулька за цей час робить один крок. Вони ходять «в ногу», і скільки не міняй числа, незалежними не стануть.

??? success "Код"
    ```cpp title="two_balls_delay.ino"
    #include <Adafruit_NeoPixel.h>
    #define DATA_PIN 6
    #define NUMPIXELS 8

    Adafruit_NeoPixel strip(NUMPIXELS, DATA_PIN, NEO_GRB + NEO_KHZ800);

    int redPos = 0;
    int bluePos = 0;

    void draw() {
      strip.clear();
      strip.setPixelColor(bluePos, 0, 0, 30);
      strip.setPixelColor(redPos, 30, 0, 0);
      strip.show();
    }

    void setup() {
      strip.begin();
    }

    void loop() {
      redPos = (redPos + 1) % NUMPIXELS;
      draw();
      delay(150);
      bluePos = (bluePos + 1) % NUMPIXELS;
      draw();
      delay(400);
    }
    ```

!!! example "Завдання 5. Дві кульки з `millis()`"
    Перепиши `loop()` так, щоб кожна кулька мала свій таймер. Передбач, у скільки разів червона обжене синю.

    ??? tip "Підказка"
        Новий таймер = ще одна змінна `unsigned long` + ще один `if`: `redMs` і `blueMs`.

??? success "Рішення"
    Верх програми, `redPos`, `bluePos`, `draw()` і `setup()` — як у завданні 4.

    ```cpp title="two_balls_millis.ino"
    unsigned long redMs = 0;
    unsigned long blueMs = 0;

    void loop() {
      if (millis() - redMs >= 150) {
        redMs = millis();
        redPos = (redPos + 1) % NUMPIXELS;
        draw();
      }
      if (millis() - blueMs >= 400) {
        blueMs = millis();
        bluePos = (bluePos + 1) % NUMPIXELS;
        draw();
      }
    }
    ```

    Червона швидша в 400 / 150 ≈ 2,7 раза: поки синя пройде одне коло, червона пройде майже три.

!!! example "Завдання 6. Третя кулька"
    Додай зелену кульку: крок раз на 1000 мс, і біжить вона у **зворотний** бік.

    ??? tip "Підказка"
        Крок назад по колу: `(greenPos + NUMPIXELS - 1) % NUMPIXELS`. Чому не просто `greenPos - 1`? Що буде після 0?

??? success "Рішення"
    До завдання 5 додаються змінна, таймер і рядок у `draw()`:

    ```cpp title="three_balls.ino"
    int greenPos = 0;
    unsigned long greenMs = 0;

    void draw() {
      strip.clear();
      strip.setPixelColor(greenPos, 0, 30, 0);
      strip.setPixelColor(bluePos, 0, 0, 30);
      strip.setPixelColor(redPos, 30, 0, 0);
      strip.show();
    }

    // in loop(), after the two other timers:
      if (millis() - greenMs >= 1000) {
        greenMs = millis();
        greenPos = (greenPos + NUMPIXELS - 1) % NUMPIXELS;   // 0 -> 7
        draw();
      }
    ```

    `greenPos - 1` після 0 дає `-1`, а пікселя `-1` немає. Додавання `NUMPIXELS` перед `%` тримає число в межах 0…7.

## 6. Гра «Ловець» { #catcher }

Фінальний міні-проєкт, який збирає все разом.

!!! example "Завдання 7. Ловець"
    Правила:

    - вогник бігає туди-назад і відбивається від країв смуги;
    - ціль (зелений піксель) з'являється у випадковому місці;
    - влучив — +1 очко, нова ціль, вогник пришвидшується на 30 мс (але крок не менший за 80 мс);
    - рахунок і крок друкуються в Serial Monitor.

    ??? tip "Підказки"
        - Напрямок — змінна `dir`: `1` праворуч, `-1` ліворуч. Крок: `pos = pos + dir`. На краях (`0` і `NUMPIXELS - 1`) розворот: `dir = -dir`.
        - Інтервал — не число, а змінна `interval`, яку зменшуєш після влучання.
        - `randomSeed(analogRead(A5))` у `setup()`, `random(NUMPIXELS)` дає 0…7.
        - Функція `draw()` з завдання 4, лише з ціллю замість синьої кульки.

??? success "Рішення"
    ```cpp title="catcher.ino"
    #include <Adafruit_NeoPixel.h>
    #define DATA_PIN 6
    #define NUMPIXELS 8
    #define BTN 9
    #define START_MS 300
    #define MIN_MS 80
    #define SPEEDUP_MS 30

    Adafruit_NeoPixel strip(NUMPIXELS, DATA_PIN, NEO_GRB + NEO_KHZ800);

    int pos = 0;
    int dir = 1;          // 1: right, -1: left
    int target = 0;
    int score = 0;
    int prev = LOW;
    unsigned long interval = START_MS;
    unsigned long lastMs = 0;

    void draw() {
      strip.clear();
      strip.setPixelColor(target, 0, 30, 0);   // target
      strip.setPixelColor(pos, 30, 0, 0);      // runner
      strip.show();
    }

    void setup() {
      strip.begin();
      pinMode(BTN, INPUT);
      Serial.begin(9600);
      randomSeed(analogRead(A5));   // A5 is not connected
      target = random(NUMPIXELS);   // 0..7
      draw();
    }

    void loop() {
      // timer: one step of the runner
      if (millis() - lastMs >= interval) {
        lastMs = millis();
        pos = pos + dir;
        if (pos == 0 || pos == NUMPIXELS - 1) {
          dir = -dir;               // bounce from the edge
        }
        draw();
      }

      // button: checked on every pass
      int now = digitalRead(BTN);
      if (now == HIGH && prev == LOW && pos == target) {
        score++;
        if (interval >= MIN_MS + SPEEDUP_MS) {
          interval = interval - SPEEDUP_MS;
        } else {
          interval = MIN_MS;
        }
        target = random(NUMPIXELS);
        draw();
        Serial.print("Score: ");
        Serial.print(score);
        Serial.print("  step, ms: ");
        Serial.println(interval);
      }
      prev = now;
    }
    ```

!!! example "Завдання 8–10 ★. Для тих, хто хоче більше"
    8. **Три життя:** після 3 промахів уся смуга червона, у Serial `Game over` і рахунок; через 2 с нова гра.
    9. **Потенціометр:** у «Двох кульках» ручка на `A0` змінює швидкість обох кульок одразу, без перезапуску.
    10. **Блимавка в темряві:** [фоторезистор](analog-input.md#ldr) на `A1`. Темно — світлодіод на `D12` блимає раз на 0,5 с, світло — гасне одразу. Кульки біжать далі.

    ??? tip "Підказки"
        8. Наприкінці гри `delay(2000)` можна: гра все одно стоїть, перевіряти нічого не треба.
        9. Множник з `map(analogRead(A0), 0, 1023, 1, 4)` для обох інтервалів.
        10. Перемикач стану `ledOn = 1 - ledOn;` всередині свого таймера.

??? success "Рішення 8–10"
    8\. Три життя: у «Ловці» додаються змінна `int lives = 3;`, функція `gameOver()` і гілка `else` для промаху. Обробка кнопки в `loop()` тепер така:

    ```cpp title="catcher_lives.ino"
    int lives = 3;

    void gameOver() {
      for (int i = 0; i < NUMPIXELS; i++) {
        strip.setPixelColor(i, 30, 0, 0);
      }
      strip.show();
      Serial.print("Game over. Score: ");
      Serial.println(score);
      delay(2000);              // the game is stopped anyway
      score = 0;                // new game
      lives = 3;
      interval = START_MS;
      pos = 0;
      dir = 1;
      target = random(NUMPIXELS);
      draw();
      lastMs = millis();
    }

    // in loop():
      int now = digitalRead(BTN);
      if (now == HIGH && prev == LOW) {
        if (pos == target) {
          // hit: same as in catcher.ino
        } else {
          lives--;
          Serial.print("Miss, lives: ");
          Serial.println(lives);
          if (lives == 0) {
            gameOver();
          }
        }
      }
      prev = now;
    ```

    9\. Потенціометр у «Двох кульках» (завдання 5): множник читаємо на кожному проході, тож швидкість змінюється одразу.

    ```cpp title="two_balls_pot.ino"
    void loop() {
      int k = map(analogRead(A0), 0, 1023, 1, 4);   // 1..4
      if (millis() - redMs >= 150 * k) {
        redMs = millis();
        redPos = (redPos + 1) % NUMPIXELS;
        draw();
      }
      if (millis() - blueMs >= 400 * k) {
        blueMs = millis();
        bluePos = (bluePos + 1) % NUMPIXELS;
        draw();
      }
    }
    ```

    10\. Блимавка в темряві: фоторезистор зверху, резистор до `GND`, як у [розумному ліхтарі](analog-input.md#ldr), тож у темряві число менше. У `setup()` додай `pinMode(LED, OUTPUT);`.

    ```cpp title="dark_blinker.ino"
    #define LED 12
    #define DARK_LEVEL 400   // your own threshold

    int ledOn = 0;
    unsigned long ledMs = 0;

    // in loop(), next to the ball timers:
      if (analogRead(A1) < DARK_LEVEL) {         // dark
        if (millis() - ledMs >= 500) {
          ledMs = millis();
          ledOn = 1 - ledOn;                     // 0 -> 1 -> 0
          digitalWrite(LED, ledOn);
        }
      } else {                                   // light: off at once
        ledOn = 0;
        digitalWrite(LED, LOW);
      }
    ```

!!! note "Чому так"
    Шаблон «чи настав час» — основа кооперативної багатозадачності (cooperative multitasking) у bare-metal прошивках. На STM32 той самий підхід з `HAL_GetTick()`, а далі в road-map будуть апаратні таймери, переривання і FreeRTOS, які розв'язують цю задачу інакше.

## Самоперевірка { #self-check }

!!! question "Самоперевірка"
    1. Чим `delay(300)` відрізняється від `if (millis() - lastMs >= 300)`?
    2. Навіщо `lastMs` і чому її оголошують поза `loop()`?
    3. Чому для часу `unsigned long`, а не `int`?
    4. Крок «Ловця» — 300 мс. Як часто плата перевіряє кнопку?

    ??? success "Відповіді"
        1. `delay` зупиняє плату; `if` лише питає «чи настав час?» і одразу йде далі.
        2. Пам'ятає, коли була остання дія. Оголошена в `loop()`, вона створювалася б заново на кожному проході.
        3. `int` вміщує лише ≈ 33 с, `unsigned long` — ≈ 49 днів.
        4. На кожному проході `loop()`, тисячі разів за секунду.

## Джерела

- Arduino: [Blink Without Delay](https://docs.arduino.cc/built-in-examples/digital/BlinkWithoutDelay/)
- Arduino Language Reference: [`millis()`](https://docs.arduino.cc/language-reference/en/functions/time/millis/), [`unsigned long`](https://docs.arduino.cc/language-reference/en/variables/data-types/unsignedLong/)
- Adafruit: [NeoPixel Überguide — Arduino Library Use](https://learn.adafruit.com/adafruit-neopixel-uberguide/arduino-library-use)

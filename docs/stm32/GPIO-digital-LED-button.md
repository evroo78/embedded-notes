---
icon: material/toggle-switch-outline
---

# GPIO Control System (LED + Button) через HAL

<div class="article-meta" markdown="block">

**Створено:** 2026-05-25  
<!-- **Останнє оновлення:** 2026-05-24 -->

</div>

**Мета**: Навчитись базовій взаємодії з мікроконтролером через GPIO: керувати світлодіодом (GPIO Output); зчитувати стан кнопки (GPIO Input);зрозуміти модель polling як базовий спосіб опитування пристроїв

Проста вбудована система керування:

 - кнопка керує світлодіодом
 - система працює в режимі polling
 - поведінка визначається станом кнопки

## Режим роботи GPIO

Кожен пін STM32 можна налаштувати як:
- Output (вихід)
- Input (вхід)
- Analog
- Alternate Function

Для цього уроку використовуємо:

1. Для світлодіода (LED):
    - `Output` 
    - Push-Pull mode
2. Для кнопки (Button):
    - `Input`
    - Pull-Up або Pull-Down (залежить від плати)

### Обрання режиму GPIO в CubeMX { #gpio-cubemx }

Щоб обрати режим роботи треба просто на візуальному зображенні MCU обрати потрібний пін та зі спадаючиго списку обрати бажаний режим.

Зліва в категорії **System Core** оберіть **GPIO**, має відкритися панель **Configutration**, там можна побачити розширені налаштування кожного піна.

#### LED

**Режим:** `GPIO_Output`.

**Configutration:**
- **Output mode**: Push Pull
- **Pull-up/Pull-down**: No pull-up and no pull-down
- **Maximum output speed**: Low
  
#### Button

Тип Pull залежить від схеми підключення кнопки. На більшості Discovery/Nucleo плат USER button вже має готову апаратну схему.

**Режим:** `GPIO_Input`.

**Configutration:**:
- **Pull-up/Pull-down**: Pull-up або Pull-down


## Починаємо з HAL { #hal }

HAL (Hardware Abstraction Layer)
: це бібліотека від STMicroelectronics, яка дозволяє працювати з мікроконтролером без прямої роботи з регістрами.

!!! info "Чому ми стартуємо з HAL?"
    - швидкий старт без складної роботи з регістрами
    - менше шансів зробити критичну помилку
    - інтеграція з STM32CubeMX
    - дозволяє швидко побачити результат (LED, кнопка)

!!! warning "Важливо"
    **HAL** - це не фінальний рівень, а стартовий інструмент для розуміння периферії.

### HAL для Output GPIO

`#!cpp HAL_GPIO_WritePin(PORT, PIN, MODE)`
: встановити на пін `PIN` порта `PORT` режим `MODE`:

    - для встановлення 0 - `GPIO_PIN_RESET`
    - для встановлення 1 - `GPIO_PIN_SET`

`#!cpp HAL_GPIO_TogglePin(PORT, PIN)`
: змінити стан піна `PIN` порта `PORT` на протилежний

### HAL для Input GPIO

`#!cpp HAL_GPIO_ReadPin(PORT, PIN)`
: читання стану піна `PIN` порта `PORT`

## Зміна стану світлодіода при натисканні конпки { #led-button }

Для того щоб подальший код був більш універсальним задамо визначення:

``` c
/* USER CODE BEGIN PD */
    // Вбудований світлодіод Discovery
    #define LED_GPIO_PORT GPIOD
    #define LED_PIN       GPIO_PIN_12
    // Вбудована кнопка Discovery
    #define BTN_GPIO_PORT GPIOA
    #define BTN_PIN       GPIO_PIN_0
/* USER CODE END PD */
```

Тоді з використанням HAL будемо відслідковувати натиснення кнопки та робити вмикання/вимикання світлодіода

``` c
/* USER CODE BEGIN WHILE */
while (1)
{
    if (HAL_GPIO_ReadPin(BTN_GPIO_PORT, BTN_PIN) == GPIO_PIN_SET)
    {
        HAL_GPIO_WritePin(LED_GPIO_PORT, LED_PIN, GPIO_PIN_SET);
    }
    else
    {
        HAL_GPIO_WritePin(LED_GPIO_PORT, LED_PIN, GPIO_PIN_RESET);
    }
/* USER CODE END WHILE */
}
```

!!! info "Polling"
    Безперервне опитування системою стану пристроїв у циклі `while(1)` називається **polling**

!!! info "Firmware"
    Програма, яка працює всередині мікроконтролера або іншого embedded-пристрою називається **firmware**.
    **Firmware** зазвичай працює без операційної системи або з RTOS.

!!! tip "Базовий Embedded-патерн"
    ```mermaid
    flowchart LR
        classDef input fill:#dff5df,stroke:#2e8b57,color:#000,font-size:20px,font-weight:bold
        classDef process fill:#dbeafe,stroke:#2563eb,color:#000,font-size:20px,font-weight:bold
        classDef output fill:#fff0db,stroke:#f59e0b,color:#000,font-size:20px,font-weight:bold
        
        subgraph INPUT["<span title='Введення даних з пеперфірії'>INPUT</span>"]
            direction TB
            
            A1[- Кнопки<br> - Датчики<br> - UART / I2C / SPI]

        end

        subgraph MCU["<span title='Обробка інформації'>PROCESSING</span>"]
            B1[[🧠<br>Мікроконтролер<br>]]
        end

        subgraph OUTPUT["<span title='Виведення інформації у вигляді індикацх'>OUTPUT</span>"]
            C1[- LED / Дисплей <br> - Звук<br>- Вібрація]
        end

        INPUT --> MCU --> OUTPUT

        class INPUT input
        class MCU process
        class OUTPUT output
        click INPUT " " "Введення даних"
        style A1 fill:none,stroke:none,text-align:left
        style B1 font-size:20px
        style C1 fill:none,stroke:none,text-align:left
    ```

## Завдання (спробуй сама)

1. Зробити toggle LED при кожному натисканні 
2. Зроби зміну стану LED при натисканні на кнопку (перевіряй перехід кнопки 0->1 або 1->0)
3. Зроби декілька режимів роботи світлодіоду і перемикання між ними (блимання, швидке блимання, ввімкнення, вимкнення)
4. Додай ще 1 світлодіод і зроби перемикання їх по черзі
5. 

## Що ти тепер знаєш

Після цього уроку ти вмієш:

- [ ] налаштовувати GPIO Input / Output
- [ ] використовувати HAL GPIO функції
- [ ] читати стан кнопки
- [ ] керувати LED
- [ ] працювати з polling моделлю
- [ ] розуміти базову структуру firmware
---
icon: material/rocket-launch-outline
---

# Крок 0.0. Перший проєкт: CubeMX → CubeIDE → прошивка

## Мета

Пройти повний цикл від порожнього проєкту до коду, що працює на платі.

## Покроково за конспектами

Кожне завдання виконується за вказаним розділом конспекту.

- [ ] Встановити STM32CubeMX і STM32CubeIDE → [STM32Cube, крок 1](../../stm32/STM32Cube.md#install)
- [ ] Створити проєкт для STM32F407 Discovery → [STM32Cube, крок 2](../../stm32/STM32Cube.md#create-project) і [крок 3](../../stm32/STM32Cube.md#configure-project)
- [ ] Налаштувати 4 LED як виходи і кнопку B1 як вхід → [Світлодіод та кнопка: режим GPIO в CubeMX](../../stm32/GPIO-digital-LED-button.md#gpio-cubemx)
- [ ] Згенерувати код → [STM32Cube, крок 4](../../stm32/STM32Cube.md#generate-code)
- [ ] Написати код лише в блоках `USER CODE` → [STM32Cube, крок 5](../../stm32/STM32Cube.md#user-code) і [Світлодіод та кнопка: HAL](../../stm32/GPIO-digital-LED-button.md#hal)
- [ ] LED реагують на кнопку → [Світлодіод та кнопка: зміна стану LED](../../stm32/GPIO-digital-LED-button.md#led-button)
- [ ] Зібрати (Build) і прошити через ST-LINK → [STM32Cube, крок 6](../../stm32/STM32Cube.md#flash)

!!! success "Готово, коли"
    Після перегенерації коду в CubeMX твій код у `USER CODE` не зник, а плата працює.

!!! warning "Типові помилки"
    - Брати піни LED і кнопки «з інтернету», а не з UM1472 і схеми саме своєї ревізії плати.
    - Писати код поза `USER CODE`: CubeMX затре його при наступній генерації.

## Додаткові джерела

- [STM32 Wiki: Step1 Tools installation](https://wiki.st.com/stm32mcu/wiki/STM32StepByStep:Step1_Tools_installation) (ST, англійською) — встановлення STM32CubeMX, STM32CubeIDE, STM32CubeProg і перший приклад.
- [STM32 Wiki: Step2 Blink LED](https://wiki.st.com/stm32mcu/wiki/STM32StepByStep:Step2_Blink_LED) — CubeMX + HAL, блимання LED. Зроблено на NUCLEO-L476RG: піни LED на Discovery інші (див. UM1472).
- [STM32 Wiki: Getting started with GPIO](https://wiki.st.com/stm32mcu/wiki/Getting_started_with_GPIO) — режими GPIO і HAL для виходу.
- [STM32CubeIDE basics MOOC](https://www.st.com/content/st_com/en/support/learning/stm32-education/stm32-moocs/STM32CubeIDE_basics_MOOC.html) (ST, відео англійською) — створення проєкту, генерація коду, збірка, прошивка. Курс знято на іншій платі й старішій версії IDE, принцип той самий.
- [UM1472 — user manual плати Discovery](https://www.st.com/resource/ja/user_manual/dm00039084-discovery-kit-with-stm32f407vg-mcu-stmicroelectronics.pdf) (англійською) — які піни у світлодіодів і кнопки.

---

[Модуль M0](index.md) · [Крок 0.1. Робочий процес: CubeIDE + Git](0-1-cubeide-git-workflow.md) →

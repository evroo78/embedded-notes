# Крок 0.0. Перший проєкт: CubeMX → CubeIDE → прошивка

## Мета

Пройти повний цикл від порожнього проєкту до коду, що працює на платі.

## Що вивчити

- [STM32CubeIDE basics MOOC](https://www.st.com/content/st_com/en/support/learning/stm32-education/stm32-moocs/STM32CubeIDE_basics_MOOC.html) (ST, відео англійською) — створення проєкту, генерація коду, збірка, прошивка. Курс знято на іншій платі й старішій версії IDE, принцип той самий.
- [UM1472 — user manual плати Discovery](https://www.st.com/resource/ja/user_manual/dm00039084-discovery-kit-with-stm32f407vg-mcu-stmicroelectronics.pdf) (англійською) — які піни у світлодіодів і кнопки.

## Завдання

- [ ] створити проєкт для STM32F407 Discovery у CubeMX / CubeIDE;
- [ ] налаштувати 4 LED як виходи і кнопку B1 як вхід;
- [ ] свій код писати лише в блоках `USER CODE`;
- [ ] зібрати (Build), прошити через ST-LINK: LED реагують на кнопку.

!!! success "Готово, коли"
    Після перегенерації коду в CubeMX твій код у `USER CODE` не зник, а плата працює.

!!! warning "Типові помилки"
    - Брати піни LED і кнопки «з інтернету», а не з UM1472 і схеми саме своєї ревізії плати.
    - Писати код поза `USER CODE`: CubeMX затре його при наступній генерації.

## Конспекти

[STM32CubeMX + STM32CubeIDE](../../stm32/STM32Cube.md) · [Світлодіод та кнопка](../../stm32/GPIO-digital-LED-button.md)

---

[Модуль M0](index.md) · [Крок 0.1. Робочий процес: CubeIDE + Git](0-1-cubeide-git-workflow.md) →

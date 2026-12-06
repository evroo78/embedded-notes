---
icon: material/chip
---

# GPIO

GPIO (General Purpose Input Output) — це універсальні цифрові піни, кожен можна налаштувати як вхід, або вихід, перевести в аналоговий режим (тобто АЦП) та інше.
## ODR
ODR — Output Data Register.
```c
GPIOD->ODR ^= GPIO_PIN_12;
```
Це toggle LED.

```c
#include <stdio.h>

int main() {
    printf("Hello STM32!\n");
}
```
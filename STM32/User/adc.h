#ifndef ADC_H
#define ADC_H

#include "stm32f10x.h"                  // Device header

void ADC1_Init(void);

uint16_t ADC1_GetValue(void);

#endif
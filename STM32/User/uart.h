#ifndef __UART_H
#define __UART_H

#include "stm32f10x.h"

void USART1_Init(void);

void USART1_SendByte(uint8_t data);

void USART1_SendString(const char *str);

void USART1_SendUInt16(uint16_t num);

#endif
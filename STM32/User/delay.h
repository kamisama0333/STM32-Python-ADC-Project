#ifndef __DELAY_H
#define __DELAY_H

#include <stdint.h>

/* 延时模块初始化 */
void Delay_Init(void);

/* 毫秒级阻塞延时 */
void Delay_ms(uint32_t ms);

#endif

#include "stm32f10x.h"
#include "adc.h"
#include "uart.h"
#include "delay.h"

/* ADC数据 */
volatile uint16_t ADC_Value = 0;

/* 电压，单位：mV */
volatile uint16_t ADC_mV = 0;


int main(void)
{
    /* 1. 初始化SysTick延时模块 */
    Delay_Init();

    /* 2. 初始化USART1 */
    USART1_Init();

    /* 3. 初始化ADC1 */
    ADC1_Init();

    /* 4. 发送启动信息 */
    USART1_SendString("ADC System Start!\r\n");

    while(1)
    {
        /* 5. 获取ADC原始数据 */
        ADC_Value = ADC1_GetValue();

        /* 6. 将ADC数据转换为毫伏 */
        ADC_mV = (uint32_t)ADC_Value * 3300 / 4095;

        /* 7. 发送ADC原始值 */
        USART1_SendString("ADC=");

        USART1_SendUInt16(ADC_Value);

        /* 8. 发送电压 */
        USART1_SendString(",mV=");

        USART1_SendUInt16(ADC_mV);

        /* 9. 换行 */
        USART1_SendString("\r\n");

        /* 10. 延时100ms */
        Delay_ms(100);
    }
}
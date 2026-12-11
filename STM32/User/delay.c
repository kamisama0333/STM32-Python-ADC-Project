#include "delay.h"
#include "stm32f10x.h"

/* 毫秒计数变量 */
static volatile uint32_t g_msTicks = 0;

/*
 * SysTick中断服务函数
 * 每隔约1ms执行一次
 */
void SysTick_Handler(void)
{
    g_msTicks++;
}

/*
 * SysTick初始化
 * 配置为每1ms产生一次中断
 */
void Delay_Init(void)
{
    g_msTicks = 0;

    /* 更新系统时钟频率 */
    SystemCoreClockUpdate();

    /* 配置SysTick，返回非0表示失败 */
    if (SysTick_Config(SystemCoreClock / 1000U) != 0U)
    {
        while (1)
        {
        }
    }
}

/*
 * 毫秒延时函数
 */
void Delay_ms(uint32_t ms)
{
    uint32_t start = g_msTicks;

    while ((uint32_t)(g_msTicks - start) < ms)
    {
    }
}

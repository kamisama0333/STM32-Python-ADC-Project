#include "uart.h"

/* USART1初始化 */
void USART1_Init(void)
{
    GPIO_InitTypeDef GPIO_InitStructure;
    USART_InitTypeDef USART_InitStructure;

    // 1. 开启GPIOA和USART1时钟
    RCC_APB2PeriphClockCmd(
        RCC_APB2Periph_GPIOA |
        RCC_APB2Periph_USART1,
        ENABLE
    );

    // 2. 配置PA9为复用推挽输出
    GPIO_InitStructure.GPIO_Pin = GPIO_Pin_9;
    GPIO_InitStructure.GPIO_Mode = GPIO_Mode_AF_PP;
    GPIO_InitStructure.GPIO_Speed = GPIO_Speed_50MHz;

    GPIO_Init(GPIOA, &GPIO_InitStructure);

    // 3. 配置USART1参数
    USART_InitStructure.USART_BaudRate = 115200;

    USART_InitStructure.USART_WordLength =
        USART_WordLength_8b;

    USART_InitStructure.USART_StopBits =
        USART_StopBits_1;

    USART_InitStructure.USART_Parity =
        USART_Parity_No;

    USART_InitStructure.USART_HardwareFlowControl =
        USART_HardwareFlowControl_None;

    USART_InitStructure.USART_Mode =
        USART_Mode_Tx;

    USART_Init(USART1, &USART_InitStructure);

    // 4. 使能USART1
    USART_Cmd(USART1, ENABLE);
}


/* 发送一个字节 */
void USART1_SendByte(uint8_t data)
{
    // 等待发送数据寄存器为空
    while(USART_GetFlagStatus(
        USART1, USART_FLAG_TXE
    ) == RESET);

    USART_SendData(USART1, data);
}


/* 发送字符串 */
void USART1_SendString(const char *str)
{
    while(*str)
    {
        USART1_SendByte((uint8_t)*str);
        str++;
    }

    // 等待最后一个字节真正发送完成
    while(USART_GetFlagStatus(
        USART1, USART_FLAG_TC
    ) == RESET);
}


void USART1_SendUInt16(uint16_t num)
{
    char buffer[5];
    uint8_t i = 0;

    if(num == 0)
    {
        USART1_SendByte('0');
        return;
    }

    while(num > 0)
    {
        buffer[i++] = num % 10 + '0';
        num /= 10;
    }

    while(i > 0)
    {
        USART1_SendByte(buffer[--i]);
    }
}
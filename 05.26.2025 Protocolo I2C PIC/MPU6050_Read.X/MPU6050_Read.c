#pragma config PLLDIV = 2, CPUDIV = OSC1_PLL2, USBDIV = 2
#pragma config FOSC = INTOSC_EC // Oscillator Selection bits (Internal oscillator, CLKO function on RA6, EC used by USB (INTCKO))
#pragma config PWRT = OFF, BOR = OFF, BORV = 3, VREGEN = OFF
#pragma config WDT = OFF
#pragma config WDTPS = 32768
#pragma config CCP2MX = ON, PBADEN = OFF, LPT1OSC = OFF, MCLRE = ON
#pragma config STVREN = ON, LVP = OFF, ICPRT = OFF, XINST = OFF
#pragma config CP0 = OFF, CP1 = OFF, CP2 = OFF, CP3 = OFF
#pragma config CPB = OFF, CPD = OFF
#pragma config WRT0 = OFF, WRT1 = OFF, WRT2 = OFF, WRT3 = OFF
#pragma config WRTC = OFF, WRTB = OFF, WRTD = OFF
#pragma config EBTR0 = OFF, EBTR1 = OFF, EBTR2 = OFF, EBTR3 = OFF
#pragma config EBTRB = OFF

#define _XTAL_FREQ 8000000
#define BAUD_RATE 9600
#define MAX_LENGTH 100
#define TRUE 1
#define FALSE 0

#include <xc.h>
#include <stdio.h>
#include "lcd.h"                                // Libreria de la pantalla lcd
#include "i2c.h"                                // Libreria del protocolo I2C
#include "mpu6050.h"                            // Libreria del sensor MPU6050

char lecturaUART[MAX_LENGTH];
float ax, ay, az, gx, gy, gz, t;                // Almacena los datos del sensor MPU6050
char* it1[] = {"Ax: \0", "Ay: \0", "Az: \0", "Gx: \0", "Gy: \0", "Gz: \0", "T: \0"};

char* float_a_char(float numero);

void main()
{
    //    Puertos
    TRISC6 = 0; // TX
    TRISC7 = 1; // RX
    TRISA2 = 1; // AN0 
    
    //Configuraciones: 
    //    Oscilador
    OSCCON = 0x72;                                  // OSCCON es el registro de control del oscilador
    //                                                  0b01110010: Oscilador interno a 8Mhz
    //    Comunicacion Serial
    TXSTA = 0X22;                                   //  TXSTA es el registro de control y estado de transmision
    //                                                  0b00100010: Transmision habilitada
    RCSTA = 0x90;                                   //  RCSTA es el registro de control y estado de recepcion
    //                                                  0b10010000: Puerto serial y recepcion habilitados
    BAUDCON = 0x00;                                 //  BAUDCON el es registro de control de la tasa de baudios 
    //                                                  0b01000000: Configuracion estandar. 8-bit Baud Rate Generator ? SPBRG only (Compatible mode), SPBRGH value ignored
    SPBRG = ((_XTAL_FREQ / BAUD_RATE) / 64) - 1;    //  SPBRGH:SP   BRG            = ((FOSC/Desired Baud Rate)/64) ? 1
    //                                                                          = ((8000000/9600)/64) - 1 = [12.021] = 12
    //                                                  Calculated Baud Rate    = 8000000/(64 (12 + 1)) = 9615.385
    //                                                  Error                   = (Calculated Baud Rate ? Desired Baud Rate)/Desired Baud Rate
    //                                                                          = (9615 ? 9600)/9600 = 0.16% 
    
    //ADCON1bits.PCFG = 0x0F;                     // Coloca todos los pines como digitales
    I2C_Init_Master(I2C_100KHZ);                // Inicializa el protocolo I2C
    MPU6050_Init();                             // Inicializa el sensor MPU6050
    
    
    while(1)
    {
        ax = MPU6050_Read_Ax();                 // Lectura del eje x del acelerometro
        ay = MPU6050_Read_Ay();                 // Lectura del eje y del acelerometro
        az = MPU6050_Read_Az();                 // Lectura del eje z del acelerometro
        
        gx = MPU6050_Read_Gx();                 // Lectura del eje x del giroscopio
        gy = MPU6050_Read_Gy();                 // Lectura del eje y del giroscopio
        gz = MPU6050_Read_Gz();                 // Lectura del eje z del giroscopio
        
        t = MPU6050_Read_Temperature();         // Lectura del sensor de temperatura interno
        
        float it2[] = {ax, ay, az, gx, gy, gz, t};
        

        for (int i = 0; i < 7; i++) {
            char* buffer1 = it1[i]; 
            char* buffer2 = float_a_char(it2[i]);
            for (int j = 0; buffer1[j] != '\0'; j++) {
                while (!TXIF);
                TXREG = buffer1[j];                  
            }
            for (int j = 0; buffer2[j] != '\0'; j++) {
                while (!TXIF);
                TXREG = buffer2[j];                  
            }
            while (!TXIF);
                TXREG = '\t';
        }

        while (!TXIF);
        TXREG = '\n';        
        
        /*
        sprintf(buffer, "Ay:%0.2f\0", ay);
        for (int j = 0; buffer[j] != '\0'; j++) {
            while (!TXIF);
            TXREG = buffer[j];                  // Imprime el valor del acelerometro del eje Y
        }
        sprintf(buffer, "Az:%0.2f\0", az);
        for (int j = 0; buffer[j] != '\0'; j++) {
            while (!TXIF);
            TXREG = buffer[j];                  // Imprime el valor del acelerometro del eje Z
        }
        sprintf(buffer, "T:%0.2f\0", t);
        for (int j = 0; buffer[j] != '\0'; j++) {
            while (!TXIF);
            TXREG = buffer[j];                  // Imprime el valor de la temperatura del sensor interno
        }
        sprintf(buffer, "Gx:%0.2f\0", gx);
        for (int j = 0; buffer[j] != '\0'; j++) {
            while (!TXIF);
            TXREG = buffer[j];                  // Imprime el valor del giroscopio del eje X
        }
        sprintf(buffer, "Gy:%0.2f\0", gy);
        for (int j = 0; buffer[j] != '\0'; j++) {
            while (!TXIF);
            TXREG = buffer[j];                  // Imprime el valor del giroscopio del eje Y
        }
        sprintf(buffer, "Gz:%0.2f\0", gz);
        for (int j = 0; buffer[j] != '\0'; j++) {
            while (!TXIF);
            TXREG = buffer[j];                  // Imprime el valor del giroscopio del eje Z
        }*/

    }
}

char* float_a_char(float numero) {
    static char cadena[MAX_LENGTH];
    int parte_entera;
    int parte_decimal;
    int i = 0;

    // Manejo del signo
    if (numero < 0) {
        cadena[i++] = '-';
        numero = -numero;
    }

    // Separar parte entera y parte decimal
    parte_entera = (int)numero;
    parte_decimal = (int)((numero - parte_entera) * 10000); // 4 decimales

    // Convertir parte entera a cadena (de atrás hacia adelante)
    char temp_entero[16];
    int j = 0;
    if (parte_entera == 0) {
        temp_entero[j++] = '0';
    } else {
        while (parte_entera > 0) {
            temp_entero[j++] = (parte_entera % 10) + '0';
            parte_entera /= 10;
        }
    }

    // Invertir y copiar parte entera
    for (int k = j - 1; k >= 0; k--) {
        cadena[i++] = temp_entero[k];
    }

    // Punto decimal
    cadena[i++] = '.';

    // Convertir parte decimal (rellenar ceros a la izquierda si es necesario)
    int divisor = 1000;
    for (int k = 0; k < 4; k++) {
        int digit = parte_decimal / divisor;
        cadena[i++] = digit + '0';
        parte_decimal %= divisor;
        divisor /= 10;
    }

    // Fin de cadena
    cadena[i] = '\0';

    return cadena;
}
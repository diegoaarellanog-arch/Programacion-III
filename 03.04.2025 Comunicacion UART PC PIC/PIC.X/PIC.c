/*
 * File:   PIC.c
 * Author: Diego Arellano
 *
 * Created on March 7, 2025, 9:53 PM    
 */


#include <xc.h>
#include "i2c.h"                                // Libreria del protocolo I2C
#include "mpu6050.h"                            // Libreria del sensor MPU6050

#pragma config FOSC = INTOSC_EC // Oscillator Selection bits (Internal oscillator, CLKO function on RA6, EC used by USB (INTCKO))
#pragma config WDT = OFF
#pragma config LVP = OFF
#pragma config MCLRE = ON
//Constantes
#define _XTAL_FREQ 8000000
#define BAUD_RATE 9600
#define MAX_LENGTH 100
#define TRUE 1
#define FALSE 0

//Variables
char lecturaUART[MAX_LENGTH], tiempo_muestreo[MAX_LENGTH], n_muestreo[MAX_LENGTH], analogo[MAX_LENGTH];
    int tiempo_muestreo_int, n_muestreo_int, bandera_tx = FALSE;
volatile unsigned long contador_millis = 0, prev_timer, timer;         // Contador de milisegundos
float lecturaA = 0, lecturaB = 0;
float ax, ay, az, gx, gy, gz, t;                // Almacena los datos del sensor MPU6050

//Funciones
void __interrupt() TMR(void);

void configuracion(void);
int recibir_instruccion_UART(void);
void transmitir_UART(void);
int encontrar_caracter(char cadena[], char caracter);
int char_a_int(char cadena[]);
char* int_a_char(int numero);
char* float_a_char(float numero);
unsigned long millis(void);
void concatenar(char *destino, const char *fuente);
 
void main(void) {
    configuracion();
    //bucle infinito
    while(TRUE){
        bandera_tx = recibir_instruccion_UART();
        if (bandera_tx == TRUE) {
            TMR0 = 0xFF05;                                  //  preload para 0.5ms 0xFF05 = 65285 // (FE0C 1ms)
            TMR0ON = 1;
            transmitir_UART();
            TMR0ON = 0;
        }
    }
    return;
}

void __interrupt() TMR(void) {
    if (TMR0IF) {
        TMR0 = 0xFF05; // (FE0C 1ms)
        contador_millis++;
        TMR0IF = 0;
    }
} 

void configuracion(void) {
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
    //    Timer
    T0CON = 0x11;                                   //  T0CON configura el timer 0
    //                                                   0b00010001: timer de 16 bits con prescalado 1:4 y reloj interno
    TMR0IF = 0;
    //    Interrupciones
    INTCON = 0xA4;                                  //  INTCON configura las interrupciones    
    //                                                   0b10100100: habilita las interrupciones globles y por desbordamiento del timer 0  
    //    Conversion A/D
    ADCON0 = 0x01;                                  //  ADCON0 controla los registros A/D
    //                                                   0b00000001: habilita la lecturaUART A/D para el canal AN0
    ADCON1 = 0x0D;                                  //  ADCON1 controla los reigstros A/D
    //                                                   0b00001101: habilita los pin AN0, AN1 como analogo
    ADCON2 = 0x8A;                                  //  ADCON2 controla los registros A/D
    //                                                   0b10001010: 4 TAD de 1us cada uno justificados a la derecha.      
    I2C_Init_Master(I2C_100KHZ);                    // Inicializa el protocolo I2C
    MPU6050_Init();                                 // Inicializa el sensor MPU6050
}

int recibir_instruccion_UART(void){
    int i = 0;
    
    do {
        while(!RCIF);                               // espera a recibir datos 

        if(i < MAX_LENGTH - 1) {                    // Verifica el i no exceda el maximo largo del arreglo
            lecturaUART[i] = RCREG;                     // Guarda el dato recibido
            i++;
        }
        else {
            break;                                  // Sale del bucle si el tamaño del arreglo se ha excedido
        }
    } while(lecturaUART[i - 1] != '\n'); 
    lecturaUART[i] = '\0';
    
    if (lecturaUART[0] == 'S') {                        // Verifica que sea una cadena de instruccion valida
 /*       char* str = "Instruccion recibida: ";
        for (int j = 0; str[j] != '\0'; j++) {
            while (!TXIF);
            TXREG = str[j]; 
        }
        for (int j = 0; lecturaUART[j] != '\0'; j++) {
            while (!TXIF);
            TXREG = lecturaUART[j]; 
        }*/
        return TRUE;
    }
    else {
        char* str = "Instruccion Invalida\n";
        for (int j = 0; str[j] != '\0'; j++) {
            while (!TXIF);
            TXREG = str[j]; 
        }
    }
    
    return FALSE;
}

void transmitir_UART(void) {
    int i, j;
    for (i = 1, j = 0; i < encontrar_caracter(lecturaUART, '.'); i++, j++) {
        tiempo_muestreo[j] = lecturaUART[i];            // Almacena solo el tiempo de muestreo en una variable
    }
    tiempo_muestreo[j] = '\0';
    tiempo_muestreo_int = char_a_int(tiempo_muestreo);// Convierte el tiempo de muestreo de texto a numero
            
    for (i = encontrar_caracter(lecturaUART, '.') + 1, j = 0; lecturaUART[i] != '\n'; i++, j++) {
        n_muestreo[j] = lecturaUART[i];                 // Almacena solo la cantidad de datos a muestrear en una variable
    }
    n_muestreo[j] = '\0';
    n_muestreo_int = char_a_int(n_muestreo);// Convierte la cantidad de datos de muestreo de texto a numero
    
    for (i = 0; lecturaUART[i] != '\0'; i++) { //limpia la lecturaUART
        lecturaUART[i] = '\0';
    }
    
    i = 0; 
    
    timer = millis();
    prev_timer = timer;
    
    do{
        timer = millis();
        
        if (timer - prev_timer > tiempo_muestreo_int) {
            ax = MPU6050_Read_Ax();                 // Lectura del eje x del acelerometro
            ay = MPU6050_Read_Ay();                 // Lectura del eje y del acelerometro
            az = MPU6050_Read_Az();                 // Lectura del eje z del acelerometro

            gx = MPU6050_Read_Gx();                 // Lectura del eje x del giroscopio
            gy = MPU6050_Read_Gy();                 // Lectura del eje y del giroscopio
            gz = MPU6050_Read_Gz();                 // Lectura del eje z del giroscopio

            t = MPU6050_Read_Temperature();         // Lectura del sensor de temperatura interno

            float it2[] = {ax, ay, az, gx, gy, gz, t};


            for (int k = 0; k < 6; k++) {
                char* buffer2 = float_a_char(it2[k]);
                for (int j = 0; buffer2[j] != '\0'; j++) {
                    while (!TXIF);
                    TXREG = buffer2[j];                  
                }
                while (!TXIF);
                TXREG = ',';
                while (!TXIF);
            }            
            prev_timer = timer;
            i++;
        }   
    } while (i < n_muestreo_int);
    while (!TXIF);
    TXREG = '\n';
}

int encontrar_caracter(char cadena[], char caracter) {
    for(int i = 0; i < MAX_LENGTH; i++) {
        if(cadena[i] == caracter){
            return i;                           // Devuelve la posicion del caracter encontrado
        }
    }
    return -1;                                  // No se encontro el caracter
}

int char_a_int(char cadena[]) {
    int numero = 0;
    for(int i = 0; cadena[i] != '\0'; i++) {
        numero = numero * 10 + (cadena[i] - '0');
    }
    return numero;
}

unsigned long millis(void) {
    unsigned long tiempo = 0;
    
    GIE = 0;
    tiempo = contador_millis;
    GIE = 1;
    return tiempo;
}

char* int_a_char(int numero) {
    static char cadena[MAX_LENGTH];
    int i = 0;
    
    if (numero == 0) { 
        cadena[0] = '0';
        cadena[1] = '\0';
        return cadena;
    }

    while (numero > 0) {
        cadena[i++] = (numero % 10) + '0';
        numero /= 10;
    }

    cadena[i] = '\0';

    // Invertir la cadena
    for (int j = 0, k = i - 1; j < k; j++, k--) {
        char temp = cadena[j];
        cadena[j] = cadena[k];
        cadena[k] = temp;
    }

    return cadena;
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


void concatenar(char *destino, const char *fuente) {
    // Mover el puntero hasta el final de la cadena destino
    while (*destino != '\0') {
        destino++;
    }

    // Copiar los caracteres de la fuente a continuación del destino
    while (*fuente != '\0') {
        *destino = *fuente;
        destino++;
        fuente++;
    }

    // Agregar el caracter nulo al final
    *destino = '\0';
}
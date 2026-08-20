;
; AssemblerApplication5.asm
;
; Created: 7/26/2026 16:11:17
; Author : gabri
;acest cod trimite datele audio de la atmega, freq adc = 16000000/128/13 = 9615Hz, iar cum uart setat la 115200b/s => 

.include "m328Pdef.inc"

usart_setup:
	lds r17, UCSR0C
	andi r17, ~((1<<UMSEL01) | (1<<UMSEL00))
	sts UCSR0C, r17

	lds r17, UCSR0A
	ori r17, ((1<<U2X0))
	sts UCSR0A, r17

	ldi r17, 0
	sts UBRR0H, r17
	ldi r17, 16
	sts UBRR0L, r17

	lds r17, UCSR0B
	ori r17, (1<<RXEN0) | (1<<TXEN0)
	sts UCSR0B, r17

adc_setup:
	lds r17, PRR
	andi r17, ~(1<<PRADC)
	sts PRR, r17

	lds r17, DIDR0
    ori r17, (1<<ADC0D)
    sts DIDR0, r17

	lds r17, ADMUX
	ori r17, (1<<ADLAR); primi MSB sunt in ADCH si restul de 2 in ADCL
	andi r17, ~((1<<REFS1) | (1<<REFS0) | (1<<MUX3) | (1<<MUX2) | (1<<MUX1) | (1<<MUX0))
	sts ADMUX, r17

	lds r17, ADCSRA
    ori r17, (1<<ADEN) | (1<<ADATE) | (1<<ADPS2) | (1<<ADPS1) | (1<<ADPS0)
    sts ADCSRA, r17

	lds r17, ADCSRA
	ori r17, (1<<ADSC)
	sts ADCSRA, r17

setup_pin3:
	sbi DDRD, 6

	in r17, TCCR0A
	ori r17, (1<<COM0A1) | (1<<WGM01) | (1<<WGM00)
	out TCCR0A, r17

	in r17, TCCR0B
	ori r17, (1<<CS00)
	out TCCR0B, r17


rezultat_adc:
	lds r17, ADCSRA
	sbrs r17, ADIF
	jmp rezultat_adc

	lds r16, ADCH
	
	out OCR0A, r16

	bucla:
		lds r17, UCSR0A
		sbrs r17, UDRE0
		rjmp bucla
	
	sts UDR0, r16

	lds r17, ADCSRA
	ori r17, (1<<ADIF)
	sts ADCSRA, r17

rjmp rezultat_adc


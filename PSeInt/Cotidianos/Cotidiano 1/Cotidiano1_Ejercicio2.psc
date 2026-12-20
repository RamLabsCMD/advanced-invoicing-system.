Algoritmo Cotidiano1_Ejercicio2
	Definir A,B,C Como Entero
	Escribir"******************************"
	Escribir "Comparador de numeros enteros"
	Escribir"******************************"
	Escribir ""
	Escribir "Digite el primer numero"
	Leer A
	Escribir ""
	Escribir "Digite el segundo numero"
	Leer B
	Escribir ""
	Escribir "Digite el tercer numero"
	Leer C
	
	Si A>B y A>C Entonces
		Escribir"Este es el numero mayor: ", A
	SiNo 
		Si B>C Entonces
			Escribir "El numero mayor es: ",B
		SiNo
			Escribir "El numero mayor es: " C
		Fin Si
	FinSi
FinAlgoritmo

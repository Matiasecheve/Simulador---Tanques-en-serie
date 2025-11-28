# 🧪 Simulador Interactivo de Sistema de Tanques en Serie con Interacción

## Descripción del Proyecto

Este repositorio contiene un simulador de dinámica de fluidos para un **Sistema de Doble Tanque de Nivel Interactivo (en Serie)**. El modelo se basa en la **linealización** del balance de masa, asumiendo flujo laminar (resistencia R constante), lo que permite analizar el sistema mediante Ecuaciones Diferenciales Ordinarias (EDOs) acopladas.

El simulador permite:
* Visualizar la respuesta transitoria ($h_1(t)$ y $h_2(t)$) de un sistema de segundo orden.
* Ajustar las **Resistencias (R)** y **Áreas (A)** para ver el impacto en la estabilidad y el tiempo de establecimiento.
* Introducir valores numéricos exactos para simular los parámetros obtenidos en la calibración experimental.

## Fundamento Teórico del Modelo

El sistema acoplado se rige por las siguientes Ecuaciones Diferenciales Ordinarias (EDOs), que se resuelven utilizando la función `odeint` de SciPy:

* **Tanque 1 (Entrada):** $A_1 \dfrac{dh_1}{dt} = q_i - \dfrac{\rho g}{R_1} (h_1 - h_2)$
* **Tanque 2 (Salida):** $A_2 \dfrac{dh_2}{dt} = \dfrac{\rho g}{R_1} (h_1 - h_2) - \dfrac{\rho g}{R_2} h_2$

## 🛠️ Instalación y Requisitos

Para ejecutar el simulador, necesitas tener instalado **Python 3** y las siguientes librerías científicas.

### Instalación de Librerías

Abre tu terminal y ejecuta el siguiente comando para instalar las dependencias:

```bash
pip install numpy matplotlib scipy
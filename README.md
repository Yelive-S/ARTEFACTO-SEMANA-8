# Artefacto Semana 8 - Mini sistema de produccion rural

## 1. Proposito del proyecto

Este proyecto es un artefacto practico para la Semana 8 del modulo **Utilizar el entorno de programacion**. Su objetivo es que los estudiantes abran una carpeta en Visual Studio Code, naveguen por los archivos, ejecuten un programa, revisen resultados y propongan mejoras.

El proyecto trabaja el tema:

**Ejercicios practicos de logica y resolucion de problemas; ejecucion de programas.**

## 2. Problema contextual

En una finca rural se necesita registrar la produccion diaria de leche y maiz durante varios dias. El responsable de la finca desea conocer:

- Total de litros de leche producidos.
- Promedio diario de leche.
- Total de kilos de maiz cosechados.
- Promedio diario de maiz.
- Alertas cuando la produccion este por debajo de un valor minimo.

El programa permite practicar logica, ciclos, condicionales, entrada de datos, salida de resultados y ejecucion de programas desde el entorno.

## 3. Estructura del proyecto

```text
artefacto_semana_8_vscode/
|
|-- README.md
|-- src/
|   |-- produccion_rural.py
|
|-- docs/
|   |-- guia_paso_a_paso.md
|   |-- explicacion_del_codigo.md
|   |-- bitacora_estudiante.md
|   |-- mejoras_propuestas.md
|   |-- glosario_comandos_menus.md
|
|-- pruebas/
|   |-- casos_de_prueba.md
|
|-- evidencias/
|   |-- capturas/
|
|-- .vscode/
|   |-- tasks.json
```

## 4. Requisitos

Para ejecutar este proyecto necesitas:

- Visual Studio Code instalado.
- Python instalado.
- Extension de Python en Visual Studio Code.

## 5. Como abrir el proyecto en Visual Studio Code

1. Descarga y descomprime el archivo ZIP.
2. Abre Visual Studio Code.
3. Selecciona **Archivo > Abrir carpeta**.
4. Busca la carpeta `artefacto_semana_8_vscode`.
5. Abrela.
6. Revisa el panel izquierdo llamado **Explorador**.
7. Abre el archivo `src/produccion_rural.py`.

## 6. Como ejecutar el programa

Desde la terminal de Visual Studio Code:

```bash
python src/produccion_rural.py
```

En algunos computadores puede funcionar con:

```bash
python3 src/produccion_rural.py
```

Tambien puedes ejecutar la tarea configurada en VS Code:

1. Abre el menu **Terminal**.
2. Selecciona **Ejecutar tarea**.
3. Elige **Ejecutar mini sistema rural**.

## 7. Que debe entregar el estudiante

El estudiante debe entregar:

1. El proyecto organizado.
2. El programa funcionando.
3. Capturas de pantalla dentro de `evidencias/capturas/`.
4. La bitacora completada en `docs/bitacora_estudiante.md`.
5. Los casos de prueba completados en `pruebas/casos_de_prueba.md`.
6. Una mejora realizada al programa o una propuesta clara de mejora.

## 8. Ideas de mejora para los estudiantes

Los estudiantes pueden mejorar el proyecto agregando:

- Registro de mas productos agricolas.
- Validacion para evitar numeros negativos.
- Guardado de resultados en un archivo `.txt`.
- Menu de opciones.
- Reporte semanal.
- Alertas mas completas.
- Uso de funciones.
- Interfaz grafica sencilla.

## 9. Criterios de evaluacion

| Criterio | Descripcion |
|---|---|
| Producto ejecutable | El programa se puede ejecutar sin errores. |
| Organizacion de archivos | El proyecto tiene carpetas y nombres claros. |
| Evidencia de pruebas | Se muestran entradas, salidas y resultados esperados. |
| Coherencia contextual | El programa responde a un problema rural realista. |
| Documentacion | El README, la guia y la bitacora explican el proceso. |
| Mejora del estudiante | El estudiante propone o implementa una mejora. |

implemente la mejora de que tenga mas productos para calcular el promedio lo realice directamente en el archivo de produccion_rural.py se actualizo el texto para mencionar los nuevos productos se agrego tres variables nuevas,dentro del for se sgregaron tres preguntas nuevas y tambien se actualizo el mensaje de bienvenida para mencinar los 5 productos 

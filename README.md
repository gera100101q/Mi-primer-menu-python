# Mi-primer-menu-python
# Proyecto: Asistente de Aventura RPG

## Descripcion

Este es mi primer programa escrito en **Python**. Consiste en un menu interactivo ambientado en un mundo de fantasia RPG, donde podes gestionar a tu heroe, explorar dungeons y calcular el danio de tus ataques. El objetivo de este proyecto fue aprender sobre bucles, condicionales y como organizar codigo en funciones.

---

## Tecnologias Usadas

* **Lenguaje:** Python 3
* **Editor:** Visual Studio Code / Google Colab
* **Control de Versiones:** Git & GitHub

---

## Funcionalidades del Menu

| Opcion | Accion | Descripcion |
| :--- | :--- | :--- |
| 1 | Verificar estado | Muestra vida, mana y nivel actual del personaje. |
| 2 | Distancia al dungeon | Indica cuantos km faltan para la proxima mazmorra. |
| 3 | Cambiar nombre | Permite personalizar el nombre de tu heroe. |
| 4 | Ver inventario | Lista las armas y objetos disponibles. |
| 5 | Calcular danio | Calcula el danio final segun ataque, defensa y multiplicador. |
| 6 | Salir | Cierra el programa de forma segura. |

---

## Formula de Danio

El calculo de la opcion 5 usa esta logica:

```
Danio base  = Ataque x Multiplicador de habilidad
Danio final = Danio base - Defensa del enemigo
```

Si el resultado es negativo, el danio final es 0 (el ataque no penetra la defensa).

---

## Como ejecutarlo

1. Asegurate de tener instalado [Python](https://www.python.org/).
2. Descarga el archivo `asistente.py` de este repositorio.
3. Abri una terminal en la carpeta del archivo.
4. Escribe el comando:

```bash
python asistente.py
```

---

## Aprendizajes (Pensamiento Computacional)

En este desafio logre aplicar:

* **Abstraccion:** Al separar el menu de la logica principal en funciones distintas.
* **Algoritmos:** Al disenar el orden de pasos para que el programa no falle.
* **Depuracion:** Al corregir errores de indentacion y tipos de datos.

> Nota del autor: "Este es mi primer paso en el mundo de la programacion. La logica es el superpoder del siglo XXI!"

---

Realizado por:Gerardo Benjamin Quiroga - 2026

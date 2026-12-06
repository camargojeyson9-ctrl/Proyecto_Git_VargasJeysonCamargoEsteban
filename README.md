# Proyecto - MiBolsillo

Aplicación de consola en Python desarrollada para el Fondo de Empleados Unidos con el fin de registrar gastos, listarlos y consultar el total gastado.

## Integrantes y roles

* **Integrador:**  Jeyson Esteban Vargas Camargo — Configuración inicial del repositorio, estructura base, rama `feature/registrar-gasto` y apoyo en documentación/correcciones.
* **Colaborador:** [Nombre] - Clonacion del repositorio, rama `feature/listar-total` y apoyo en documentacion/correcciones.

## Enlace del repositorio
[https://github.com/camargojeyson9-ctrl/Proyecto_Git_VargasJeysonCamargoEsteban]

## Paso a paso de actividades realizadas por **Integrador**
1. **Configuracion inicial de git**
    *  `git config --global user.name ""` / `git config --global user.email ""` - Configura la identidad del autor de los commits.

2. **Iniciacion del repositorio local**
    * `mkdir MiBolsillo` / `cd MiBolsillo` — Crea y entra al directorio del proyecto.
    * `git init` — Inicializa el repositorio local de Git.

![Configuración inicial de Git](Capturas/inicio-repositorio-local.png)


3. **Creacion de main.py**
    * `main.py` - Creo main.py con codigo, dos funciones mostrar_menu y main, que muestra el menu en consola y pide el numero.

![Creacion de main.py y commit](Capturas/Creacion-de-main.py-commit.png)

4. **Enlace repositorio local con el repositorio remoto en Github**
    * Vincule mi repositorio local con el repositorio remoto en Github usando git remote add origin y subi la rama main con git push -u origin main con los archivos del proyecto

![Enlace repositorio local con repositorio remoto](Capturas/Enlace-repositorio_local.png)

5. **Creacion rama para crear registrar gasto**
    *Cree y me cambie a la rama `features/registrar-gasto` en donde trabajare la funcionalidad de registrar gasto en main.py sin tocar directamente a main con el fin de que en main se encuentre la version estable.

6. **Creacion funcion registrar gasto en main**
Creé y me cambié a feature/registrar-gasto para desarrollar la opción de registrar gastos sin tocar directamente la rama estable main; agregué la función registrar_gasto que solicita descripción, categoría y valor, almacena el gasto en la lista gastos y registra el avance con un commit feat:
# Proyecto - MiBolsillo

Aplicación de consola en Python desarrollada para el Fondo de Empleados Unidos con el fin de registrar gastos, listarlos y consultar el total gastado.

## Integrantes y roles

* **Integrador:**  Jeyson Esteban Vargas Camargo — Configuración inicial del repositorio, estructura base, rama `feature/registrar-gasto` y apoyo en documentación/correcciones.
* **Colaborador:** Santiago Cifuentes - Clonacion del repositorio, rama `feature/listar-total` (funciones listar gastos y ver total), git revert del error simulado, merge a main con resolucion del conflicto y apoyo en documentacion/correcciones.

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
    *Cree y me cambie a la rama `feature/registrar-gasto` en donde trabajare la funcionalidad de registrar gasto en main.py sin tocar directamente a main con el fin de que en main se encuentre la version estable.

6. **Creacion funcion registrar gasto en main**
Creé y me cambié a feature/registrar-gasto para desarrollar la opción de registrar gastos sin tocar directamente la rama estable main; agregué la función registrar_gasto que solicita descripción, categoría y valor, almacena el gasto en la lista gastos y registra el avance con un commit feat:

7. **Modificacion Titulo para conflicto**

    * `git checkout main` - Me cambio a la rama main.
    * `git pull` - Traigo main actualizado con las ramas trabajas por mi compañero.
    * `git checkout fix/validar-valor` - Con la rama validar-valor cambio el titulo en main.py (linea 5) y guardo.
    * `git add` `git commit -m` - Subo el commit como style debido a que solo cambie titulo.
    * `git checkout main` `git merge fix/validar-valor` Me posiciono en rama main y uno el commit realizado a rama main.
    * `git push origin main` Subo cambios a repositorio remoto para que mi compañero realice Pull y proceda a generar el conflicto. 

    ![Modificacion de titulo para conflicto](Capturas/Flujo-conflicto.png)


8. **Mejora funcion registrar gasto**
    * `git checkout main` - Me cambio a la rama main.
    * `git pull` - Traigo main actualizado con las ramas unidas feature/listar-total.
    * `git checkout fix/validar-valor` Trabajo en main.py y blindo la funcion registrar gasto para que si el usuario registra informacion en letras o numeros negativos no tenga error el codigo.
    * `git add` `git commit -m` Subo el commit de los cambios realizados en main.py.
    * `git merge fix/validar-valor` Uno mi rama a main para dejar el cambio hecho en produccion. 
    * `git push origin main` Sincronizo los cambios para publicarlos en la rama main actualizado en Github.

    ![Flujo de Pull y Push](Capturas/Pull-actualizacion-repo.png)
    ![Flujo de Pull y Push](Capturas/Flujo.png)

## Paso a paso de actividades realizadas por **Colaborador**

1. **Configuración inicial de git**
    * `git config --global user.name "SCC405"` / `git config --global user.email "..."` - Configura mi nombre y correo para que los commits salgan a mi nombre y GitHub los asocie a mi usuario.

![Configuración de git del colaborador](Capturas/configuracion-git-estudiante-b.png)

2. **Clonación del repositorio remoto**
    * `git clone https://github.com/camargojeyson9-ctrl/Proyecto_Git_VargasJeysonCamargoEsteban.git MiBolsillo` - Descarga el repositorio completo de GitHub (archivos e historial) en una carpeta llamada MiBolsillo. El integrador me agregó como colaborador en GitHub para poder hacer push.

![Clonación del repositorio](Capturas/Clonacion-repositorio.png)

3. **Sincronización con git pull**
    * `git pull` - Trae los commits nuevos de main que subió mi compañero (en este caso la función registrar gasto y el .gitignore actualizado) y los une con mi copia local.

![Pull del colaborador](Capturas/pull-estudiante-b.png)

4. **Creación de la rama feature/listar-total**
    * `git checkout -b feature/listar-total` - Crea la rama y me cambia a ella, para trabajar sin tocar main.
    * `git branch` - Muestra las ramas locales; la que tiene `*` es en la que estoy.

![Creación de la rama feature/listar-total](Capturas/creacion-rama-feature-listar-total.png)

5. **Primer commit y primer push de la rama**
    * `git add Capturas` - Agrega los archivos al área de preparación (staging).
    * `git commit -m "docs: ..."` - Guarda los cambios con un mensaje siguiendo Conventional Commits.
    * `git push -u origin feature/listar-total` - Sube la rama a GitHub; `-u` la deja enlazada para que después baste con `git push`.

![Commit y push de la rama](Capturas/commit-push-feature-listar-total.png)

6. **Función listar gastos**
    * Creé la función `listar_gastos(gastos)`, que recorre la lista de gastos con un `for` y muestra cada uno numerado con su descripción, categoría y valor. Si no hay gastos muestra "No hay gastos registrados". La conecté a la opción 2 del menú.
    * Commit: `feat: agregar funcion listar gastos`

![Prueba de listar gastos](Capturas/prueba-listar-gastos.png)

![Add, commit y push](Capturas/commit-push-capturas-listar.png)

7. **Función ver total gastado**
    * Creé la función `ver_total(gastos)`, que convierte cada valor a número con `float()`, los suma en un acumulador y muestra cuántos gastos hay y el total con separador de miles. La conecté a la opción 3 del menú.
    * Commit: `feat: agregar funcion ver total gastado`

![Prueba de ver total](Capturas/prueba-ver-total.png)

![Commit y push de ver total](Capturas/commit-push-ver-total.png)

8. **Revertir un cambio con git revert**
    * Simulamos un error: cambié la suma del total por una resta y lo subí con el commit `fix: ajustar calculo del total gastado`. Al probar, el total salía negativo.
    * `git revert --no-commit HEAD` - Crea los cambios contrarios al último commit (vuelve a poner la suma) sin guardarlos todavía.
    * `git commit -m "revert: deshacer resta en el calculo del total"` - Guarda el revert con su mensaje.
    * `git push` - Sube el revert. En el historial quedan el commit con el error y el commit que lo deshace.
    * Usamos `git revert` y no `git reset` porque el error ya estaba en GitHub: revert agrega un commit nuevo que corrige sin borrar la historia, mientras que reset la reescribe y dañaría la copia de mi compañero.

![Error: el total sale negativo](Capturas/error-total-negativo.png)

![Revert, push y git log](Capturas/revert-push-log.png)

9. **Cambio del título del menú (para el conflicto)**
    * En mi rama cambié la línea del título del menú a `MIBOLSILLO - CONTROL DE GASTOS` con el commit `style: cambiar titulo del menu principal`. Mi compañero cambió esa misma línea con otro texto (`MIBOLSILLO - FINANZAS PERSONALES`) y lo subió a main.

10. **Merge de feature/listar-total a main y resolución del conflicto**
    * `git checkout main` - Me cambio a la rama main.
    * `git pull` - Traigo main actualizado con el cambio del título que subió mi compañero.
    * `git merge feature/listar-total` - Uno mi rama a main. Como los dos cambiamos la misma línea del título, Git unió todo lo demás (listar y total) pero marcó un conflicto en main.py.

![Pull y conflicto al hacer merge](Capturas/merge-conflicto-terminal.png)

![Conflicto en VS Code](Capturas/conflicto-vscode.png)


* **Opciones que da VS Code:**
    * Current Change: la versión que ya estaba en main (`MIBOLSILLO - FINANZAS PERSONALES`, la de mi compañero).
    * Incoming Change: la versión que venía de mi rama (`MIBOLSILLO - CONTROL DE GASTOS`).
    * Both Changes: deja las dos líneas, una debajo de la otra.
* **Opción elegida: Incoming Change.**
* **Por qué la elegimos:** el programa solo registra, lista y suma gastos, así que "Control de gastos" describe exactamente lo que hace.
* **Por qué no Current Change:** "Finanzas personales" es más amplio (ingresos, ahorro, presupuestos) y el programa no maneja nada de eso.
* **Por qué no Both Changes:** el menú quedaría con dos títulos seguidos, uno debajo del otro, y se vería duplicado.
* `git add main.py` - Le indica a Git que el conflicto de ese archivo ya está resuelto.
* `git commit -m "fix: resolver conflicto del titulo al unir feature/listar-total"` - Guarda el commit del merge.
* `git push` - Sube main con el merge.

![Conflicto resuelto](Capturas/conflicto-resuelto-vscode.png)

11. **Eliminación de la rama**
    * `git branch -d feature/listar-total` - Borra la rama de mi PC (ya está unida a main).
    * `git push origin --delete feature/listar-total` - Borra la rama de GitHub.

![Commit del merge, push y eliminación de la rama](Capturas/merge-push-borrar-rama.png)

## Comandos de Git utilizados

| Comando | Para qué sirve |
|---|---|
| `git config --global` | Configurar nombre y correo del autor de los commits |
| `git init` | Crear un repositorio local |
| `git remote add origin <url>` | Vincular el repositorio local con GitHub |
| `git clone <url>` | Descargar un repositorio remoto completo |
| `git status` | Ver la rama actual y los archivos modificados |
| `git add` | Pasar cambios al área de preparación |
| `git commit -m` | Guardar los cambios con un mensaje |
| `git push` | Subir los commits a GitHub |
| `git pull` | Traer y unir los cambios de GitHub |
| `git checkout -b <rama>` | Crear una rama y cambiarse a ella |
| `git checkout <rama>` | Cambiarse de rama |
| `git branch` | Listar las ramas |
| `git merge <rama>` | Unir una rama con la rama actual |
| `git revert` | Deshacer un commit creando uno nuevo |
| `git log --oneline` | Ver el historial resumido |
| `git branch -d` / `git push origin --delete` | Borrar una rama local / remota |

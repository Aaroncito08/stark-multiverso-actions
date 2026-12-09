# Operación Multiverso — STARK-CI

## 1. Introducción

Esta práctica consistió en desarrollar un sistema de gestión de héroes utilizando Python, Git y GitHub Actions.

El objetivo fue automatizar las comprobaciones del código, detectar errores antes de fusionar ramas y generar informes de forma automática.

**Entorno:** Windows 11, Visual Studio Code, Python 3 y Git.

**Repositorio:** [STARK Multiverso en GitHub](https://github.com/Aaroncito08/stark-multiverso-actions)

## 2. Estructura del proyecto

| Archivo o carpeta | Función |
|---|---|
| `multiverso.py` | Gestiona los universos y sus héroes. |
| `tests/test_multiverso.py` | Contiene las 13 pruebas unitarias. |
| `.github/workflows/stark-ci.yml` | Configura la automatización. |
| `generar_informe.py` | Genera el informe del multiverso. |
| `.gitignore` | Excluye archivos temporales. |
| `img/` | Almacena las evidencias. |

El programa terminó con **7 universos y 17 héroes registrados**.

## 3. Configuración de GitHub Actions

Se creó el workflow `STARK - Control del Multiverso` utilizando un archivo YAML.

Un workflow es una automatización que se ejecuta en GitHub cuando ocurre un evento determinado.

Se configuraron tres eventos:

- `push`: ejecuta el workflow al publicar cambios en `main`.
- `pull_request`: comprueba los cambios propuestos antes de fusionarlos.
- `workflow_dispatch`: permite iniciar la automatización manualmente.

### Trabajos configurados

El workflow se amplió con tres trabajos:

1. **Validar sintaxis Python:** comprueba que los archivos no contienen errores de sintaxis.
2. **Ejecutar pruebas unitarias:** verifica el funcionamiento mediante `unittest`.
3. **Generar informe:** crea un archivo de texto descargable.

Los dos primeros trabajos pueden ejecutarse en paralelo. El último utiliza `needs`, por lo que depende de que ambos terminen correctamente.

![Tres trabajos de STARK-CI](img/stark-ci-tres-jobs.png)

## 4. Pruebas automáticas

Se utilizó `unittest` para comprobar las funciones del programa.

El comando empleado fue:

`python -m unittest discover -s tests -v`

Inicialmente se comprobaron las funciones para consultar, contar y añadir héroes, además de detectar duplicados y universos inexistentes.

Posteriormente se añadieron pruebas para los nuevos universos y el reto individual.

**Resultado final: 13 pruebas superadas y ningún error.**

![Primera ejecución correcta](img/github-actions-ok.png)

## 5. Sabotaje de Ultrón

Para comprobar la detección de errores, se creó la rama `feature/ultron`.

Se modificó intencionadamente la función `existe_heroe()` para que devolviera siempre `False`, incluso cuando el héroe existiera.

Al ejecutar las pruebas, `test_existe_heroe` falló. GitHub Actions detectó el mismo problema al abrir una Pull Request.

![Fallo detectado](img/github-actions-fallo.png)

El registro mostró `AssertionError: False is not true` y `Process completed with exit code 1`, indicando que una comprobación terminó con error.

![Detalle del error](img/github-actions-error-detalle.png)

Se corrigió la función para comprobar si el héroe pertenecía al universo indicado y se publicó un nuevo commit.

GitHub Actions repitió las comprobaciones y la Pull Request pasó de rojo a verde.

![Error corregido](img/github-actions-corregido.png)

## 6. Ramas y Pull Requests

Los nuevos cambios se desarrollaron en ramas independientes y se incorporaron a `main` después de superar las pruebas.

| Rama | Trabajo realizado |
|---|---|
| `feature/ultron` | Detección y corrección de un error. |
| `feature/universo-spiderman` | Incorporación de Tierra-120703. |
| `feature/thor` | Incorporación de Tierra-Asgard. |
| `feature/spiderman` | Incorporación de Tierra-Arácnida. |
| `feature/strange` | Incorporación de Tierra-Mística. |
| `feature/reto-individual` | Nueva función y tres pruebas. |

La parte colaborativa se simuló mediante distintas ramas del repositorio individual. No se realizó una revisión por parte de otros compañeros.

### Protección de `main`

Se creó la regla `Proteccion-main-STARK-CI`, con las comprobaciones obligatorias:

- `Validar sintaxis Python`.
- `Ejecutar pruebas unitarias`.

Además, se configuró la utilización de Pull Requests antes de incorporar cambios.

![Protección de main](img/proteccion-main.png)

La Pull Request de Thor permitió comprobar que GitHub mostraba las verificaciones obligatorias como `Required`.

![Pull Request de Thor](img/pull-request-thor.png)

No se encontraron conflictos de fusión en las ramas documentadas.

Las Pull Requests pueden consultarse en [el historial de solicitudes del repositorio](https://github.com/Aaroncito08/stark-multiverso-actions/pulls?q=is%3Apr).

## 7. Generación de informes

Se creó `generar_informe.py` para producir el archivo `informe_multiverso.txt`.

El informe incluye la fecha de ejecución, los universos, sus héroes y el total registrado.

GitHub Actions publica este archivo como artefacto descargable bajo el nombre `informe-stark-multiverso`.

La primera descarga documentada contenía **3 universos y 7 héroes**. Posteriormente, el proyecto se amplió hasta alcanzar 7 universos y 17 héroes.

![Informe automático descargado](img/informe-automatico.png)

El informe se genera durante el workflow y no se incorpora automáticamente al repositorio mediante un commit.

## 8. Reto individual

Se desarrolló la función `calcular_poder_total()`, que suma las puntuaciones ficticias asignadas a los héroes de un universo.

Se crearon tres pruebas adicionales:

| Prueba | Resultado esperado |
|---|---|
| Funcionamiento normal | Tierra-616 devuelve `285`. |
| Caso límite | Un universo desconocido devuelve `0`. |
| Entrada incorrecta | Un número provoca `TypeError`. |

Las tres pruebas funcionaron correctamente, junto con las diez anteriores.

Se publicó la rama `feature/reto-individual` y GitHub Actions completó las tres comprobaciones antes de fusionarla.

![Pull Request del reto individual](img/pull-request-reto-individual.png)

## 9. Problemas encontrados

Durante la actividad se detectaron y resolvieron los siguientes problemas:

- **Error provocado por Ultrón:** una prueba detectó un resultado incorrecto y permitió localizar la función afectada.
- **Capturas con extensión duplicada:** los archivos `.png.png` se renombraron para que las imágenes aparecieran correctamente en el README.
- **Protección de ramas:** se configuraron las verificaciones obligatorias antes de continuar con las nuevas Pull Requests.

## 10. Conclusión

La práctica permitió comprender cómo automatizar pruebas con GitHub Actions y cómo utilizar sus resultados para revisar cambios antes de incorporarlos al proyecto.

También se practicó el trabajo con ramas, Pull Requests, protección de `main` y generación de artefactos descargables.

El resultado fue un sistema funcional con **13 pruebas automáticas**, tres trabajos de integración continua y un informe generado desde GitHub.

## 11. Referencias

- [Enunciado de la actividad](https://laaventuradeaprender.com/github-actions-automatizando-el-multiverso-de-los-vengadores/)
- [Documentación oficial de GitHub Actions](https://docs.github.com/es/actions)
- [Repositorio del proyecto](https://github.com/Aaroncito08/stark-multiverso-actions)
# Análisis de autenticación del repositorio mi_app_flask

**Asignatura:** Actividad de análisis de repositorio en GitHub  
**Repositorio:** https://github.com/JuanLuvecce/mi_app_flask  
**Tecnología:** Python, Flask, HTML y Jinja2  
**Rama analizada:** main

---

## 1. Introducción

El objetivo de este documento es explicar cómo funciona la autenticación implementada en el repositorio mi_app_flask. Para realizar el análisis se revisaron los archivos app.py, main.py, las plantillas HTML y los archivos README.txt y requirements.txt.

La autenticación se encuentra principalmente en la ruta /ejercicio2 del archivo app.py. Esta funcionalidad permite que una persona ingrese un nombre de usuario y una contraseña mediante un formulario web. El servidor recibe los datos y los compara con credenciales definidas directamente en el código.

Es importante señalar que se trata de un mecanismo de validación básico. El proyecto no implementa un sistema completo de administración de sesiones, tokens de acceso ni persistencia de usuarios.

## 2. Componentes de autenticación

### 2.1. Aplicación Flask

En app.py se importa Flask y se crea la aplicación:

```python
from flask import Flask, render_template, request

app = Flask(__name__)
```

Flask es el framework que recibe las solicitudes HTTP y permite definir las rutas de la aplicación. El objeto request permite acceder a los datos que envía el formulario, mientras que render_template permite mostrar las páginas HTML.

### 2.2. Formulario de inicio de sesión

El formulario se encuentra en templates/ejercicio2.html:

```html
<form method="POST">
    <input type="text" name="usuario"
           placeholder="Usuario" required>
    <input type="password" name="contrasena"
           placeholder="Contraseña" required>
    <button type="submit">Ingresar</button>
</form>
```

Sus componentes son:

- Campo usuario: recibe el nombre de usuario.
- Campo contraseña: recibe la contraseña y utiliza el tipo password para ocultar visualmente lo escrito.
- Método POST: envía los datos al servidor.
- Atributo required: solicita completar los campos antes de enviar el formulario.

El atributo password no cifra la contraseña. Solo evita que se muestre directamente en pantalla.

### 2.3. Ruta de autenticación

En app.py se encuentra la ruta:

```python
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = ''
    if request.method == 'POST':
        usuario = request.form['usuario']
        contrasena = request.form['contrasena']

        if usuario == 'juan' and contrasena == 'admin':
            mensaje = 'Bienvenido administrador juan'
        elif usuario == 'pepe' and contrasena == 'user':
            mensaje = 'Bienvenido usuario pepe'
        else:
            mensaje = 'Usuario o contraseña incorrectos'

    return render_template('ejercicio2.html', mensaje=mensaje)
```

Esta función controla el proceso de validación. Cuando recibe una solicitud POST, obtiene ambos campos y compara sus valores con las credenciales establecidas.

Las combinaciones que acepta el código son:

| Usuario | Contraseña | Resultado |
|---|---|---|
| juan | admin | Bienvenido administrador juan |
| pepe | user | Bienvenido usuario pepe |
| Otros valores | Cualquier otro valor | Usuario o contraseña incorrectos |

El código identifica dos mensajes de bienvenida, pero no implementa permisos ni restricciones reales para separar las funciones de administrador y usuario.

## 3. Flujo de solicitudes de autenticación

El funcionamiento se puede dividir en las siguientes etapas:

1. El usuario ingresa a la página principal.
2. Selecciona el enlace del Ejercicio 2.
3. Flask recibe una solicitud GET a /ejercicio2.
4. El servidor entrega el formulario HTML.
5. El usuario escribe su nombre de usuario y contraseña.
6. El navegador envía una solicitud POST con los datos del formulario.
7. Flask recupera los valores mediante request.form.
8. La aplicación compara las credenciales con los valores definidos en app.py.
9. Si coinciden, muestra el mensaje de bienvenida correspondiente.
10. Si no coinciden, muestra un mensaje de error.

### Diagrama del flujo

```mermaid
flowchart TD
    A[Usuario ingresa al sitio] --> B[Abre Ejercicio 2]
    B --> C[GET /ejercicio2]
    C --> D[Flask muestra formulario]
    D --> E[Usuario ingresa credenciales]
    E --> F[POST /ejercicio2]
    F --> G[Flask recibe request.form]
    G --> H{Comparación de credenciales}
    H -->|juan / admin| I[Mensaje administrador]
    H -->|pepe / user| J[Mensaje usuario]
    H -->|No coinciden| K[Mensaje de error]
    I --> L[Renderiza plantilla]
    J --> L
    K --> L
```

## 4. Manejo de credenciales

En el repositorio, las credenciales se encuentran escritas directamente dentro de la función ejercicio2().

Por ejemplo:

```python
if usuario == 'juan' and contrasena == 'admin':
```

Esto significa que el servidor compara los valores recibidos con cadenas de texto fijas.

Características observadas:

- No existe una base de datos de usuarios.
- No se observa almacenamiento de contraseñas mediante hashes.
- Las credenciales están escritas directamente en el código fuente.
- No existe un procedimiento de recuperación o cambio de contraseña.
- No se observa una política de bloqueo por intentos fallidos.

Esta implementación permite demostrar el concepto básico de autenticación, pero no es apropiada para proteger una aplicación real.

## 5. Manejo de sesiones y tokens

Al revisar el código disponible no se encontraron implementaciones de:

- Flask session o almacenamiento de sesiones.
- Flask-Login.
- JWT (JSON Web Tokens).
- OAuth 2.0.
- Tokens de acceso o de actualización (refresh tokens).
- Cookies de autenticación configuradas por la aplicación.

Por lo tanto, después de validar las credenciales, el programa solamente genera un mensaje y vuelve a mostrar la plantilla HTML.

**Conclusión de esta sección:** el proyecto valida las credenciales, pero no mantiene una sesión autenticada ni genera tokens. Mostrar un mensaje de bienvenida no significa que exista una sesión de usuario activa.

## 6. Componentes y responsabilidades

| Componente | Responsabilidad |
|---|---|
| Flask | Gestiona las rutas y solicitudes HTTP. |
| request.form | Recupera los datos enviados por el formulario. |
| HTML | Presenta los campos de usuario y contraseña. |
| Jinja2 | Inserta el mensaje de respuesta en la plantilla. |
| app.py | Contiene la lógica de comparación de credenciales. |
| Navegador | Envía el formulario y muestra el resultado. |

## 7. Evaluación de seguridad y mejoras propuestas

A partir del código revisado, se identifican oportunidades de mejora:

**1. Proteger las contraseñas.** En vez de mantener contraseñas en texto plano, se recomienda almacenarlas mediante funciones de hash diseñadas para contraseñas, como Werkzeug generate_password_hash y check_password_hash.

**2. Incorporar sesiones.** Flask permite mantener el estado de autenticación mediante sesiones firmadas. Se debe configurar una SECRET_KEY segura y proteger las cookies con opciones como HttpOnly, Secure cuando se utiliza HTTPS y SameSite.

**3. Utilizar una base de datos.** Los usuarios y sus hashes de contraseñas deberían almacenarse en una base de datos, evitando incluir credenciales reales en el código fuente.

**4. Aplicar control de acceso.** No basta con mostrar un mensaje de administrador. Cada ruta protegida debe verificar que el usuario esté autenticado y tenga el rol necesario.

**5. Incorporar HTTPS.** La comunicación debe protegerse mediante HTTPS para evitar la exposición de credenciales durante el transporte.

**6. Validar entradas y limitar intentos.** Se recomienda manejar errores, validar los datos y limitar intentos de inicio de sesión para reducir ataques de fuerza bruta.

**7. Considerar tokens cuando exista una API.** Si la aplicación evoluciona hacia una arquitectura con clientes separados o servicios API, podría incorporarse un mecanismo de tokens. Estos tendrían que verificarse, expirar y protegerse adecuadamente. No es necesario introducir JWT si una sesión tradicional satisface las necesidades de la aplicación.

## 8. Conclusión

El repositorio mi_app_flask implementa un ejemplo sencillo de autenticación mediante Flask. Su funcionamiento se basa en un formulario HTML que envía el nombre de usuario y la contraseña mediante POST. Posteriormente, el servidor compara los valores recibidos con dos combinaciones definidas directamente en el archivo app.py.

El análisis permite identificar los componentes principales, el recorrido de las solicitudes y el tratamiento actual de las credenciales. También permite concluir que el proyecto no utiliza sesiones persistentes ni tokens de autenticación.

Aunque esta solución es útil para comprender la lógica inicial de un inicio de sesión, necesita mejoras para ser considerada segura en un entorno real. La incorporación de hashes de contraseñas, sesiones protegidas, almacenamiento persistente y control de acceso permitiría construir una autenticación más robusta.

## 9. Archivos revisados

- app.py: https://github.com/JuanLuvecce/mi_app_flask/blob/main/app.py
- templates/ejercicio2.html: https://github.com/JuanLuvecce/mi_app_flask/blob/main/templates/ejercicio2.html
- templates/index.html: https://github.com/JuanLuvecce/mi_app_flask/blob/main/templates/index.html
- main.py: https://github.com/JuanLuvecce/mi_app_flask/blob/main/main.py
- README.txt: https://github.com/JuanLuvecce/mi_app_flask/blob/main/README.txt
- requirements.txt: https://github.com/JuanLuvecce/mi_app_flask/blob/main/requirements.txt

## 10. Referencias técnicas

- Documentación oficial de Flask: https://flask.palletsprojects.com/
- Documentación de sesiones de Flask: https://flask.palletsprojects.com/en/stable/quickstart/#sessions
- Documentación de seguridad de contraseñas de Werkzeug: https://werkzeug.palletsprojects.com/en/stable/utils/#werkzeug.security.generate_password_hash
- Repositorio analizado: https://github.com/JuanLuvecce/mi_app_flask


## 11. Observaciones adicionales del código fuente

Durante la revisión también se detectaron detalles estructurales que conviene considerar al interpretar el comportamiento real:

- El archivo `app.py` contiene dos bloques completos de implementación Flask. El primero ejecuta `app.run(debug=True)` antes de que aparezca el segundo bloque. En una ejecución normal, el servidor se inicia desde la primera implementación y no llega a ejecutar las definiciones posteriores.
- La plantilla `templates/ejercicio2.html` también contiene dos estructuras HTML completas. En el primer formulario el campo se llama `contrasena`; en el segundo, `contraseña` (con ñ). La primera implementación de la ruta del servidor lee `request.form['contrasena']`. Por eso, el segundo formulario no coincide con el nombre de campo esperado y podría producir un error al procesar el POST.
- La aplicación inicia con `debug=True`. Esta opción sirve para desarrollo, pero no debe utilizarse en un despliegue de producción.

Estas observaciones refuerzan que el ejercicio es una demostración inicial y que, antes de utilizarlo como sistema real, se debería mantener una sola implementación, un solo formulario coherente y una configuración de ejecución segura.

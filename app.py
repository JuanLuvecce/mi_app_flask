from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])

        precio_tarros = 9000
        total_sin_descuento = cantidad * precio_tarros

        if edad < 18:
            descuento = 0
        elif 18 <= edad <= 30:
            descuento = 0.15
        else:
            descuento = 0.25

        monto_descuento = total_sin_descuento * descuento
        total_a_pagar = total_sin_descuento - monto_descuento

        return render_template(
            'ejercicio1_resultado.html',
            nombre=nombre,
            total=total_sin_descuento,
            descuento=monto_descuento,
            total_final=total_a_pagar
        )

    return render_template('ejercicio1.html')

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

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])

        precio_unitario = 9000
        total_sin_descuento = precio_unitario * cantidad

        if edad < 18:
            descuento = 0
        elif 18 <= edad <= 30:
            descuento = 0.15
        else:
            descuento = 0.25

        monto_descuento = total_sin_descuento * descuento
        total_pagar = total_sin_descuento - monto_descuento

        return render_template('ejercicio1_resultado.html',
                               nombre=nombre,
                               total_sin_descuento=total_sin_descuento,
                               monto_descuento=monto_descuento,
                               total_pagar=total_pagar)
    return render_template('ejercicio1.html')

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = ""
    if request.method == 'POST':
        usuario = request.form['usuario']
        contraseña = request.form['contraseña']

        if usuario == 'juan' and contraseña == 'admin':
            mensaje = f'Bienvenido administrador {usuario}'
        elif usuario == 'pepe' and contraseña == 'user':
            mensaje = f'Bienvenido usuario {usuario}'
        else:
            mensaje = 'Usuario o contraseña incorrectos'

        return render_template('ejercicio2.html', mensaje=mensaje)

    return render_template('ejercicio2.html')

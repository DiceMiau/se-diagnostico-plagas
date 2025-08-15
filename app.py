from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
print("Hola desde flask")
app = Flask(__name__)


# Configuración de la base de datos MySQL
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Contraseña@localhost/ejemplo_maiz'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo de la tabla "usuarios"
class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    temp = db.Column(db.String(50), nullable=False)
    fase = db.Column(db.String(50), nullable=False)
    org_afe = db.Column(db.String(50), nullable=False)
    hume = db.Column(db.String(50), nullable=False)
    sintoma_1 = db.Column(db.String(50), nullable=False)
    sintoma_2 = db.Column(db.String(50), nullable=False)
    sintoma_3 = db.Column(db.String(50), nullable=False)
    sintoma_4 = db.Column(db.String(50), nullable=False)
    sintoma_5 = db.Column(db.String(50), nullable=False)
    sintoma_6 = db.Column(db.String(50), nullable=False)
    sintoma_7 = db.Column(db.String(50), nullable=False)
    sintoma_8 = db.Column(db.String(50), nullable=False)
    sintoma_9 = db.Column(db.String(50), nullable=False)
    sintoma_10 = db.Column(db.String(50), nullable=False)
    sintoma_11 = db.Column(db.String(50), nullable=False)
    sintoma_12 = db.Column(db.String(50), nullable=False)
    sintoma_13 = db.Column(db.String(50), nullable=False)
    sintoma_14 = db.Column(db.String(50), nullable=False)
    car_1 = db.Column(db.String(50), nullable=False)
    car_2 = db.Column(db.String(50), nullable=False)
    car_3 = db.Column(db.String(50), nullable=False)
    car_4 = db.Column(db.String(50), nullable=False)
    car_5 = db.Column(db.String(50), nullable=False)
    car_6 = db.Column(db.String(50), nullable=False)
    car_7 = db.Column(db.String(50), nullable=False)
    car_8 = db.Column(db.String(50), nullable=False)
    car_9 = db.Column(db.String(50), nullable=False)
    car_10 = db.Column(db.String(50), nullable=False)
    car_11 = db.Column(db.String(50), nullable=False)
    car_12 = db.Column(db.String(50), nullable=False)
    car_13 = db.Column(db.String(50), nullable=False)
    car_14 = db.Column(db.String(50), nullable=False)
    car_15 = db.Column(db.String(50), nullable=False)
    car_16 = db.Column(db.String(50), nullable=False)
    car_17 = db.Column(db.String(50), nullable=False)
    diagnostico=db.Column(db.String(50), nullable=False)
    

# Crear la tabla en MySQL si no existe
with app.app_context():
    db.create_all()
    
# Ruta principal con el formulario
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/SE2')
def SE2():
    return render_template('SE2.html')


# Ruta para recibir y guardar los datos en MySQL
@app.route('/guardar', methods=['POST'])
def guardar():
    print("Imprime dentro de guardar")
    try:
        temp=request.form['temp1']
        fase=request.form['fase1']
        org_afe=request.form['org_afe1']
        hume=request.form['hume1']
        sintoma_1 = request.form['sintomas_1']  
        sintoma_2 = request.form['sintomas_2']
        sintoma_3 = request.form['sintomas_3']
        sintoma_4 = request.form['sintomas_4']  
        sintoma_5 = request.form['sintomas_5']
        sintoma_6 = request.form['sintomas_6']
        sintoma_7 = request.form['sintomas_7']  
        sintoma_8 = request.form['sintomas_8']
        sintoma_9 = request.form['sintomas_9']
        sintoma_10 = request.form['sintomas_10']
        sintoma_11 = request.form['sintomas_11']  
        sintoma_12 = request.form['sintomas_12']
        sintoma_13 = request.form['sintomas_13']
        sintoma_14 = request.form['sintomas_14']
        car_1 = request.form['car_1']
        car_2 = request.form['car_2']
        car_3 = request.form['car_3']
        car_4 = request.form['car_4']
        car_5 = request.form['car_5']
        car_6 = request.form['car_6']
        car_7 = request.form['car_7']
        car_8 = request.form['car_8']
        car_9 = request.form['car_9']
        car_10 = request.form['car_10']
        car_11 = request.form['car_11']
        car_12 = request.form['car_12']
        car_13 = request.form['car_13']
        car_14 = request.form['car_14']
        car_15 = request.form['car_15']
        car_16 = request.form['car_16']
        car_17 = request.form['car_17']
        diagnostico = request.form['diagnostico']  

        #print(f"sintoma_1: {sintoma_1}, sintoma_2: {sintoma_2}, sintoma_3: {sintoma_3}")
    
        if not temp or not fase or not org_afe or not hume or not sintoma_1 or not sintoma_2 or not sintoma_3 or not sintoma_4 or not sintoma_5 or not sintoma_6 or not sintoma_7 or not sintoma_8 or not sintoma_9 or not sintoma_10 or not sintoma_11 or not sintoma_12 or not sintoma_13 or not sintoma_14 or not car_1 or not car_2 or not car_3 or not car_4 or not car_5 or not car_6 or not car_7 or not car_8 or not car_9 or not car_10 or not car_11 or not car_12 or not car_13 or not car_14 or not car_15 or not car_16 or not car_17:
            return "Error: Campos vacíos", 400
    
        # Guardar los valores seleccionados en la base de datos
        nuevo_usuario = Usuario(temp=temp, fase=fase, org_afe=org_afe, hume=hume, sintoma_1=sintoma_1, sintoma_2=sintoma_2, sintoma_3=sintoma_3,sintoma_4=sintoma_4, sintoma_5=sintoma_5, sintoma_6=sintoma_6, sintoma_7=sintoma_7, sintoma_8=sintoma_8, sintoma_9=sintoma_9, sintoma_10=sintoma_10 , sintoma_11=sintoma_11, sintoma_12=sintoma_12, sintoma_13=sintoma_13, sintoma_14=sintoma_14,car_1=car_1, car_2=car_2, car_3=car_3, car_4=car_4, car_5=car_5, car_6=car_6, car_7=car_7, car_8=car_8, car_9=car_9, car_10=car_10,car_11=car_11, car_12=car_12, car_13=car_13, car_14=car_14, car_15=car_15, car_16=car_16, car_17=car_17,diagnostico=diagnostico)
        db.session.add(nuevo_usuario)
        db.session.commit()
    
        
    except Exception as e:
            db.session.rollback()
            return f"Error al guardar en la base de datos: {str(e)}", 500
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)


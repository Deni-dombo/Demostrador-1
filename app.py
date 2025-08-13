
✅ 3. `app.py`
```python
from flask import Flask, render_template, request, redirect
from models import db, Sensor

app = Flask(_name_)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sensores.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('cadastrar-sensor.html')
    
    
    
    
    
    
    @app.route('/cadastrar', methods=['POST'])
def cadastrar():
    sensor = Sensor(
        tipo=request.form['tipoSensor'],
        local=request.form['localSensor'],
        protocolo=request.form['protocolo'],
        limite_alerta=request.form['limiteAlerta'],
        status=request.form['status']
    )
    db.session.add(sensor)
    db.session.commit()
    return "Sensor cadastrado com sucesso!"

if _name_ == '_main_':
    app.run(debug=True)
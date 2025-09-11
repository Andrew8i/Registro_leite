from flask import Flask, request, render_template, redirect,url_for
from db import db
from models import Usuario, Registro_leite
from datetime import datetime, timedelta, date
from sqlalchemy import extract
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db.init_app(app)
 
@app.route('/',methods=['GET','POST'])
def home():
    leite = db.session.query(Registro_leite).order_by(Registro_leite.data).limit(8).all() 
    hoje = datetime.now()
    dia_semana = hoje.weekday() 
  
    inicio_semana = hoje - timedelta(days=(dia_semana -3) % 7)
    fim_semana = inicio_semana + timedelta(days=6)

    registros = (
        Registro_leite.query
        .filter(Registro_leite.data >= inicio_semana.date())
        .filter(Registro_leite.data <= fim_semana.date())
        .order_by(Registro_leite.data.asc())
        .all()
    )

    
    total_semana_entregue= sum(i.leite_entregue for i in registros)
    total_semana = sum(i.leite_total for i in registros)
    if request.method == 'POST':
        data = datetime.strptime(request.form["data"], "%Y-%m-%d").date()
        leite_manha = float(request.form.get('leite_manha') or 0)
        leite_tarde = float(request.form.get('leite_tarde') or 0)
        leite_entregue = float(request.form.get('leite_entregue') or 0)

        leite_total = leite_manha + leite_tarde
       
        data_leite = db.session.query(Registro_leite).filter_by(data=data).first()

      
        if data_leite:
            data_leite.leite_manha = leite_manha
            data_leite.leite_tarde = leite_tarde
            data_leite.leite_entregue = leite_entregue
            data_leite.leite_total = leite_total

        else:
            leite_dia = Registro_leite(data=data,leite_total=leite_total,leite_manha=leite_manha,leite_tarde=leite_tarde,leite_entregue=leite_entregue)
            db.session.add(leite_dia)  
        db.session.commit()
        return redirect(url_for("home"))
    
    return render_template('home.html',leite=leite,registros=registros,inicio=inicio_semana.date(),fim=fim_semana.date(),total_semana_entregue=total_semana_entregue,total_semana=total_semana)

@app.route("/admin/excluir_registro/<int:id>", methods=['POST'])
def excluir(id):
        registro = db.session.query(Registro_leite).filter_by(id=id).first()
        db.session.delete(registro)
        db.session.commit()
        return redirect(url_for('home'))

@app.route("/registros", methods=['POST','GET'])
def registro():
    if request.method == 'POST':
        data= request.form['data']
        ano_str, mes_str = data.split('/')  
        ano = int(ano_str)
        mes = int(mes_str)
        registros = db.session.query(Registro_leite).filter(
        extract('year', Registro_leite.data) == ano,
        extract('month', Registro_leite.data) == mes).all()



    else:
        hoje = datetime.now()
        mes = hoje.month
        ano = hoje.year

        registros = db.session.query(Registro_leite).filter(
        extract('year', Registro_leite.data) == ano,
        extract('month', Registro_leite.data) == mes).all()


    return render_template('registros.html',registros=registros)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0')

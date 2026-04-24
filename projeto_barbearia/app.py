from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)


app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:@localhost/barbearia_chaves'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Agendamento(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    cliente = db.Column(db.String(100), nullable=False)
    servico = db.Column(db.String(50), nullable=False)
    data = db.Column(db.String(20), nullable=False)
    hora = db.Column(db.String(10), nullable=False)

    def __repr__(self):
        return f'<Agendamento {self.cliente}>'


with app.app_context():
    db.create_all()



@app.route('/')
def index(): 
     return render_template("index.html")
     




@app.route('/agendar', methods=['POST'])

def agendar():

    if request.method == 'POST':
        novo_agendamento = Agendamento(


            cliente=request.form['cliente'],
            servico=request.form['servico'],
            data=request.form['data'],
            hora=request.form['hora']
        )

        try:

            db.session.add(novo_agendamento)
            db.session.commit()


            return render_template("sucesso.html", nome=novo_agendamento.cliente)
        except Exception as e:
            return f"Erro ao salvar no MySQL: {e}"
        


if __name__ == "__main__":
    app.run(debug=True)
from database import db

class Convenente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    convenente = db.Column(db.String(255))
    tipo = db.Column(db.String(100))
    cnpj = db.Column(db.String(20), unique=True, index=True)
    processos_com_pendencia = db.Column(db.Text)
    observacao = db.Column(db.Text)


class Cadastro(db.Model):
    __tablename__ = "cadastro"

    id = db.Column(db.Integer, primary_key=True)
    cnpj = db.Column(db.String(20))
    requerente = db.Column(db.String(255))
    status = db.Column(db.String(20), default="Pendente")

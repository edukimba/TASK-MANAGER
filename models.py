from database import db

#CLASSES:

class Tarefa(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(20), nullable=False)
    descricao = db.Column(db.String(200))
    concluida = db.Column(db.Boolean, default=False)

    def to_dict(self):
        return {
            "id" : self.id,
            "descricao" : self.descricao,
            "concluida" : self.concluida
        }

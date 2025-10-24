from flask import Blueprint, request, jsonify
from database import db
from models import Tarefa

app_routes = Blueprint('app_routes', __name__)

#CRIAR TAREFA:

@app_routes.route('/tarefas', methods=['POST'])
def criar_tarefa():
    dados = request.get_json()

    if not dados or 'titulo' not in dados:
        return jsonify({"erro": "O campo 'titulo' é obrigatório e o formato deve ser JSON"}), 400

    nova = Tarefa(titulo=dados['titulo'], descricao=dados.get('descricao', ''))
    db.session.add(nova)
    db.session.commit()
    return jsonify({"mensagem": "Tarefa criada com sucesso!"}), 201

#ATUALIZAR TAREFA:

@app_routes.route('/tarefas/<int:id>', methods=['PUT'])
def atualizar_tarefa(id):
    tarefa = Tarefa.query.get(id)   
    dados = request.get_json()
    tarefa.titulo = dados.get('titulo', tarefa.titulo)
    tarefa.descricao = dados.get('descricao', tarefa.descricao)
    tarefa.concluida = dados.get('concluida', tarefa.concluida)
    db.session.commit()

    return jsonify({"mensagem": "Tarafeta atualizda com sucesso"}), 201

#DELETAR TAREFA:

@app_routes.route('/tarefas/<int:id>', methods=['DELETE'])
def deletar_tarefa(id):
    tarefa = Tarefa.query.get(id)
    if not tarefa:
        return jsonify({"erro": "Tarefa não encontrada!"}), 404

    db.session.delete(tarefa)
    db.session.commit()

    return jsonify({"mensagem": "Tarefa deletada com sucesso!"}), 201


#LISTAR TARFEAS:

@app_routes.route('/tarefas', methods=['GET'])
def listar_tarefas():
    tarefas = Tarefa.query.all()
    if tarefas:
        return jsonify([t.to_dict() for t in tarefas]) 
    else:
        return jsonify({"mensagem": "Não há tarefas!"})

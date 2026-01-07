from flask import Flask, request, jsonify
from uuid import uuid4

from db import condominios

app = Flask(__name__)


@app.get("/")
def home():
    return jsonify({"status": "ok", "mensagem": "API de Gestão de Condomínios rodando"}), 200


# CREATE - cadastrar condomínio
@app.post("/condominios")
def criar_condominio():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"erro": "Envie um JSON no body"}), 400

    campos_obrigatorios = ["nome", "endereco", "quantidade_unidades"]
    faltando = [c for c in campos_obrigatorios if c not in data]
    if faltando:
        return jsonify({"erro": f"Campos obrigatórios faltando: {', '.join(faltando)}"}), 400

    cond_id = str(uuid4())

    novo = {
        "id": cond_id,
        "nome": data["nome"],
        "endereco": data["endereco"],
        "quantidade_unidades": data["quantidade_unidades"],
    }

    condominios[cond_id] = novo
    return jsonify(novo), 201


# READ - listar todos
@app.get("/condominios")
def listar_condominios():
    return jsonify(list(condominios.values())), 200


# READ - buscar por id
@app.get("/condominios/<cond_id>")
def buscar_condominio(cond_id):
    cond = condominios.get(cond_id)
    if not cond:
        return jsonify({"erro": "Condomínio não encontrado"}), 404
    return jsonify(cond), 200


# UPDATE - atualizar por id (parcial ou total)
@app.put("/condominios/<cond_id>")
def atualizar_condominio(cond_id):
    cond = condominios.get(cond_id)
    if not cond:
        return jsonify({"erro": "Condomínio não encontrado"}), 404

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"erro": "Envie um JSON no body"}), 400

    # Atualização parcial (mantém o que não vier)
    if "nome" in data:
        cond["nome"] = data["nome"]
    if "endereco" in data:
        cond["endereco"] = data["endereco"]
    if "quantidade_unidades" in data:
        cond["quantidade_unidades"] = data["quantidade_unidades"]

    condominios[cond_id] = cond
    return jsonify(cond), 200


# DELETE - remover por id
@app.delete("/condominios/<cond_id>")
def remover_condominio(cond_id):
    cond = condominios.pop(cond_id, None)
    if not cond:
        return jsonify({"erro": "Condomínio não encontrado"}), 404
    return jsonify({"mensagem": "Condomínio removido com sucesso", "id": cond_id}), 200


if __name__ == "__main__":
    # debug=True facilita o desenvolvimento (recarrega ao salvar)
    app.run(debug=True)

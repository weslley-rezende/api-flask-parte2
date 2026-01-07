# db.py
# "Banco" em memória (reinicia quando o servidor reinicia)
# dict[uuid_str] = { "id": "...", "nome": "...", "endereco": "...", "quantidade_unidades": int }
condominios = {}

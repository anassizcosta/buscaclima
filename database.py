import sqlite3

def conectar():
    return sqlite3.connect('clima.db')

def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS historico_clima (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cidade TEXT NOT NULL,
            data TEXT NOT NULL,
            umidade REAL,
            vento REAL,
            precipitacao REAL,
            temp_min REAL,
            temp_max REAL
        )
    ''')
    conn.commit()
    conn.close()

def salvar_historico(dados):
    print("\n--- [DEBUG] Iniciando processo de salvamento ---")
    try:
        conn = conectar()
        cursor = conn.cursor()
        print(f"--- [DEBUG] Tentando salvar cidade: {dados['cidade']} na data: {dados['data']} ---")

        cursor.execute(
            "SELECT id FROM historico_clima WHERE cidade = ? AND data = ?",
            (dados['cidade'], dados['data'])
        )

        if cursor.fetchone():
            print("--- [DEBUG] AVISO: O registro já existe no banco. Não vou duplicar! ---")
            conn.close()
            return False

        cursor.execute('''
            INSERT INTO historico_clima (cidade, data, umidade, vento, precipitacao, temp_min, temp_max)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            dados['cidade'], dados['data'], dados['umidade'],
            dados['vento'], dados['precipitacao'],
            dados['temp_min'], dados['temp_max']
        ))

        conn.commit()
        print("--- [DEBUG] SUCESSO: Dados gravados com sucesso! ---")
        conn.close()
        return True

    except Exception as e:
        print(f"--- [DEBUG] ERRO CRÍTICO AO SALVAR: {e} ---")
        return False
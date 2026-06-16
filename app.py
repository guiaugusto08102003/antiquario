import os
import sqlite3
import datetime
import csv
import io
import sys
from functools import wraps
from flask import Flask, request, jsonify, send_from_directory, Response

# Configura codificação do console para evitar UnicodeEncodeError no Windows
if sys.platform.startswith('win'):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Configurações de Caminho Absoluto (Offline-First)
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, 'antiquario.db')
STATIC_DIR = os.path.join(BASE_DIR, 'static')

app = Flask(__name__)

# ==========================================
# UTILITÁRIOS E BANCO DE DADOS
# ==========================================

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    # Tabela: pecas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pecas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            descricao TEXT,
            preco REAL NOT NULL,
            imagem TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'DISPONIVEL',
            created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
    ''')

    # Tabela: leads
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            peca_id INTEGER NOT NULL,
            nome TEXT NOT NULL,
            whatsapp TEXT NOT NULL,
            mensagem TEXT,
            created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
            FOREIGN KEY(peca_id) REFERENCES pecas(id)
        )
    ''')

    # Tabela: visitas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS visitas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            whatsapp TEXT NOT NULL,
            data_visita TEXT NOT NULL,
            hora_visita TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
    ''')

    # Seed de dados (Mock Phase 4 -> Phase 5)
    cursor.execute("SELECT COUNT(*) FROM pecas")
    if cursor.fetchone()[0] == 0:
        pecas_mock = [
            ("Relógio de Bolso em Ouro 18k (1889)", "Peça rara do final do século XIX com mecanismo suíço original e gravações artesanais na caixa. Um tesouro para colecionadores.", 4500.00, "static/images/relogio.png", "DISPONIVEL"),
            ("Vitrola Victor Talking Machine (1915)", "Fonógrafo acústico de manivela. Gabinete em mogno maciço impecável. Acompanha conjunto de discos originais de época.", 12000.00, "static/images/vitrola.png", "DISPONIVEL"),
            ("Luneta Astronômica em Latão", "Telescópio refrator do início do século XX montado em tripé de madeira nobre. Lentes limpas e foco suave, ideal para decoração ou uso básico.", 3200.00, "static/images/luneta.png", "DISPONIVEL")
        ]
        cursor.executemany('''
            INSERT INTO pecas (nome, descricao, preco, imagem, status)
            VALUES (?, ?, ?, ?, ?)
        ''', pecas_mock)
        print("🌱 Banco de dados populado com 3 peças mock.")

    conn.commit()
    conn.close()

# Inicializa o banco no carregamento
init_db()

# Decorator de Segurança Admin
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = request.headers.get('X-Admin-Token')
        if not token or token != 'helena2026':
            return jsonify({'sucesso': False, 'mensagem': 'Acesso negado.'}), 401
        return f(*args, **kwargs)
    return decorated_function

# ==========================================
# ROTAS DE FRONTEND
# ==========================================

@app.route('/')
def index():
    return send_from_directory(BASE_DIR, 'index.html')

@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory(STATIC_DIR, filename)

# ==========================================
# ROTAS PÚBLICAS
# ==========================================

@app.route('/api/pecas', methods=['GET'])
def get_pecas():
    conn = get_db_connection()
    pecas = conn.execute('SELECT * FROM pecas ORDER BY id ASC').fetchall()
    conn.close()
    
    return jsonify([dict(ix) for ix in pecas])

@app.route('/api/interessar', methods=['POST'])
def interessar():
    data = request.json
    peca_id = data.get('peca_id')
    nome = data.get('nome')
    whatsapp = data.get('whatsapp')
    mensagem = data.get('mensagem', '')

    if not all([peca_id, nome, whatsapp]):
        return jsonify({'sucesso': False, 'mensagem': 'Dados incompletos.'}), 400

    conn = get_db_connection()
    peca = conn.execute('SELECT status FROM pecas WHERE id = ?', (peca_id,)).fetchone()
    
    if not peca:
        conn.close()
        return jsonify({'sucesso': False, 'mensagem': 'Peça não encontrada.'}), 404

    # Regra de Negócio: Estoque Único (RN01)
    if peca['status'] == 'VENDIDO':
        conn.close()
        return jsonify({'sucesso': False, 'mensagem': 'Esta peça já foi vendida.'}), 400

    conn.execute('''
        INSERT INTO leads (peca_id, nome, whatsapp, mensagem)
        VALUES (?, ?, ?, ?)
    ''', (peca_id, nome, whatsapp, mensagem))
    conn.commit()
    conn.close()

    print(f"📥 Recebendo interesse de {nome} na peça ID #{peca_id}...")
    return jsonify({'sucesso': True, 'mensagem': 'Seu interesse foi registrado. Entraremos em contato via WhatsApp em breve.'}), 201

@app.route('/api/agendar', methods=['POST'])
def agendar():
    data = request.json
    nome = data.get('nome')
    whatsapp = data.get('whatsapp')
    data_visita = data.get('data_visita')
    hora_visita = data.get('hora_visita')

    if not all([nome, whatsapp, data_visita, hora_visita]):
        return jsonify({'sucesso': False, 'mensagem': 'Dados incompletos.'}), 400

    # Validação RN03: Seg-Sab, 08:00 - 18:00
    try:
        data_obj = datetime.datetime.strptime(data_visita, "%Y-%m-%d").date()
        if data_obj.weekday() == 6:  # 6 é Domingo
            return jsonify({'sucesso': False, 'mensagem': 'Horário inválido. Funcionamos de Seg-Sab, das 08:00 às 18:00.'}), 400
        
        hora_obj = datetime.datetime.strptime(hora_visita, "%H:%M").time()
        if hora_obj.hour < 8 or hora_obj.hour >= 18:
            return jsonify({'sucesso': False, 'mensagem': 'Horário inválido. Funcionamos de Seg-Sab, das 08:00 às 18:00.'}), 400
    except ValueError:
        return jsonify({'sucesso': False, 'mensagem': 'Formato de data ou hora inválido.'}), 400

    conn = get_db_connection()
    conn.execute('''
        INSERT INTO visitas (nome, whatsapp, data_visita, hora_visita)
        VALUES (?, ?, ?, ?)
    ''', (nome, whatsapp, data_visita, hora_visita))
    conn.commit()
    conn.close()

    print(f"📅 Nova visita agendada: {nome} para {data_visita} às {hora_visita}.")
    return jsonify({'sucesso': True, 'mensagem': 'Visita agendada com sucesso. Te esperamos!'}), 201

# ==========================================
# ROTAS ADMINISTRATIVAS
# ==========================================

@app.route('/api/admin/pecas', methods=['GET'])
@admin_required
def admin_get_pecas():
    conn = get_db_connection()
    pecas = conn.execute('SELECT * FROM pecas ORDER BY id ASC').fetchall()
    
    resultado = []
    for peca in pecas:
        p_dict = dict(peca)
        leads = conn.execute('SELECT id, nome, whatsapp, mensagem, created_at FROM leads WHERE peca_id = ? ORDER BY id DESC', (peca['id'],)).fetchall()
        p_dict['leads'] = [dict(l) for l in leads]
        resultado.append(p_dict)
        
    conn.close()
    return jsonify(resultado)

@app.route('/api/admin/visitas', methods=['GET'])
@admin_required
def admin_get_visitas():
    conn = get_db_connection()
    visitas = conn.execute('SELECT * FROM visitas ORDER BY data_visita ASC, hora_visita ASC').fetchall()
    conn.close()
    return jsonify([dict(v) for v in visitas])

@app.route('/api/admin/pecas/<int:peca_id>', methods=['PUT'])
@admin_required
def admin_toggle_status(peca_id):
    data = request.json
    novo_status = data.get('status')
    
    if novo_status not in ['DISPONIVEL', 'VENDIDO']:
        return jsonify({'sucesso': False, 'mensagem': 'Status inválido.'}), 400
        
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('UPDATE pecas SET status = ? WHERE id = ?', (novo_status, peca_id))
    
    if cursor.rowcount == 0:
        conn.close()
        return jsonify({'sucesso': False, 'mensagem': 'Peça não encontrada.'}), 404
        
    conn.commit()
    conn.close()
    
    log_msg = "✅" if novo_status == "VENDIDO" else "🔄"
    print(f"{log_msg} Peça ID #{peca_id} marcada como {novo_status} por Dona Helena")
    
    return jsonify({'sucesso': True, 'mensagem': f'Peça ID #{peca_id} marcada como {novo_status}.'})

@app.route('/api/admin/export/csv', methods=['GET'])
@admin_required
def export_csv():
    conn = get_db_connection()
    leads = conn.execute('''
        SELECT l.id, p.nome as peca_nome, l.nome, l.whatsapp, l.mensagem, l.created_at 
        FROM leads l
        JOIN pecas p ON l.peca_id = p.id
        ORDER BY l.created_at DESC
    ''').fetchall()
    conn.close()
    
    # Criar string CSV
    si = io.StringIO()
    cw = csv.writer(si, delimiter=';', quoting=csv.QUOTE_MINIMAL)
    cw.writerow(['ID', 'Peça', 'Nome do Cliente', 'WhatsApp', 'Mensagem', 'Data'])
    for lead in leads:
        cw.writerow([lead['id'], lead['peca_nome'], lead['nome'], lead['whatsapp'], lead['mensagem'] or '', lead['created_at']])
        
    # BOM para Excel
    output = '\ufeff' + si.getvalue()
    
    return Response(
        output,
        mimetype="text/csv",
        headers={"Content-disposition": "attachment; filename=leads_antiquario.csv"}
    )

if __name__ == '__main__':
    print("🚀 Iniciando Motor do Antiquário (Flask + SQLite)...")
    app.run(host='0.0.0.0', port=5000, debug=True)

from flask import jsonify, request, send_file, Response
from flask_cors import CORS
from database import app, db
from models import Convenente
from models import Cadastro
from sqlalchemy import func
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import io
# Habilita CORS para o frontend Vue
CORS(app)

def gerar_certidao_pdf(requerente, cnpj):
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)

    # -------- Cabeçalho --------
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawCentredString(300, 800, "SECRETARIA DE ESTADO DA ADMINISTRAÇÃO")

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawCentredString(300, 780, "GERÊNCIA DE CONVÊNIOS E GOVERNANÇA CORPORATIVA")

    # -------- Número da certidão --------
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawCentredString(300, 740, "CERTIDÃO DE REGULARIDADE")

    # -------- Dados --------
    pdf.setFont("Helvetica", 12)
    pdf.drawString(40, 700, f"Requerente: {requerente}")
    pdf.drawString(40, 680, f"CNPJ/ME nº: {cnpj}")

    texto = [
        "Certifico, para os devidos fins, que até a presente data,",
        "NÃO CONSTA registro de irregularidades nos processos financeiros",
        "repassados pela Administração Pública Estadual em nome do requerente.",
        "",
        "Esta certidão foi emitida com base nos registros oficiais da Secretaria",
        "do Estado da Administração.",
        "",
        "Certidão válida por 30 (trinta) dias."
    ]

    y = 640
    for linha in texto:
        pdf.drawString(40, y, linha)
        y -= 20

    pdf.setFont("Helvetica", 10)
    pdf.drawString(40, 100, "Governo do Estado de Goiás")

    pdf.showPage()
    pdf.save()

    buffer.seek(0)
    return buffer

def format_cnpj_mask(cnpj):
    cnpj = ''.join(filter(str.isdigit, cnpj))
    return f"{cnpj[:2]}.{cnpj[2:5]}.{cnpj[5:8]}/{cnpj[8:12]}-{cnpj[12:]}"


# ----------------------------
# ROTAS PRINCIPAIS
# ----------------------------

@app.get("/api/convenentes")
def listar_convenentes():
    convenentes = Convenente.query.all()
    return jsonify([
        {
            "id": c.id,
            "convenente": c.convenente,
            "tipo": c.tipo,
            "cnpj": c.cnpj,
            "processos_com_pendencia": c.processos_com_pendencia,
            "observacao": c.observacao
        } for c in convenentes
    ])


@app.get("/api/cnpj/<cnpj>")
def buscar_por_cnpj(cnpj):
    item = Convenente.query.filter_by(cnpj=cnpj).first()
    if not item:
        return jsonify({
            "status": "nao_encontrado",
            "mensagem": "CNPJ não cadastrado. Envie para aprovação."
        }), 404

    if item.processos_com_pendencia and str(item.processos_com_pendencia).strip().lower() != "nan":
        return jsonify({
            "status": "com_debito",
            "mensagem": f"CNPJ {cnpj} possui pendências: {item.processos_com_pendencia}",
            "observacao": item.observacao
        })
    else:
        return jsonify({
            "status": "sem_debito",
            "mensagem": f"CNPJ {cnpj} está regularizado.",
            "observacao": item.observacao
        })


@app.put("/api/convenentes/<int:id>")
def atualizar_convenente(id):
    data = request.get_json()
    item = Convenente.query.get_or_404(id)

    item.convenente = data.get("convenente", item.convenente)
    item.tipo = data.get("tipo", item.tipo)
    item.cnpj = data.get("cnpj", item.cnpj)
    item.processos_com_pendencia = data.get("processos_com_pendencia", item.processos_com_pendencia)
    item.observacao = data.get("observacao", item.observacao)

    db.session.commit()
    return jsonify({"mensagem": "Registro atualizado com sucesso."})



@app.get("/api/verificar_cnpj")
def verificar_cnpj():
    cnpj_raw = request.args.get("cnpj")

    if not cnpj_raw:
        return jsonify({"error": "CNPJ não informado"}), 400

    # Formatar máscara
    cnpj_mask = format_cnpj_mask(cnpj_raw)

    # 1) Buscar no CONVENENTES
    convenente = Convenente.query.filter_by(cnpj=cnpj_mask).first()

    if convenente:
        if convenente.processos_com_pendencia and str(convenente.processos_com_pendencia).strip() not in ["", "0", "0.0", "nan"]:
            return jsonify({
                "status": "pendencia",
                "convenente": convenente.convenente,
                "processos_com_pendencia": convenente.processos_com_pendencia
            })

        return jsonify({
            "status": "ok",
            "convenente": convenente.convenente,
            "processos_com_pendencia": None
        })

    # 2) Buscar no CADASTRO
    cadastro = (
        Cadastro.query.filter((Cadastro.cnpj == cnpj_mask) | (Cadastro.cnpj == cnpj_raw)).first()
    )

    if cadastro:

        if cadastro.status.lower() == "pendente":
            return jsonify({
                "status": "analise",
                "message": "Seu cadastro está em análise.",
                "requerente": cadastro.requerente,
                "cnpj": cadastro.cnpj,
            })

        if cadastro.status.lower() == "rejeitado":
            return jsonify({
                "status": "rejeitado",
                "message": "Seu cadastro foi rejeitado. Contate suporte@goias.gov.br.",
                "requerente": cadastro.requerente,
                "cnpj": cadastro.cnpj
            })

        if cadastro.status.lower() == "aprovado":
            # Retorna link para gerar o PDF
            pdf_url = f"{request.host_url}api/certidao/{cadastro.cnpj}"

            return jsonify({
                "status": "aprovado",
                "message": "Cadastro aprovado. Certidão disponível.",
                "requerente": cadastro.requerente,
                "cnpj": cadastro.cnpj,
                "pdf_url": pdf_url
            })

    return jsonify({
        "status": "nao_encontrado",
        "message": "CNPJ não encontrado."
    }), 404

@app.get("/api/certidao/<cnpj>")
def baixar_certidao(cnpj):
    registro = Cadastro.query.filter_by(cnpj=cnpj, status="aprovado").first()

    if not registro:
        return jsonify({"error": "Não existe certidão para este CNPJ"}), 404

    pdf_file = gerar_certidao_pdf(registro.requerente, registro.cnpj)

    return send_file(
        pdf_file,
        mimetype="application/pdf",
        as_attachment=True,
        download_name=f"certidao_{registro.cnpj}.pdf"
    )


@app.post("/api/register")
def registrar():
    data = request.get_json()

    cnpj = format_cnpj_mask(data.get("cnpj"))
    requerente = data.get("razao_social")

    novo = Cadastro(
        cnpj = cnpj,
        requerente = requerente,
        status = "Pendente"
    )

    db.session.add(novo)
    db.session.commit()

    return jsonify({"message": "Cadastro enviado para análise."})


@app.get("/api/admin/pending")
def listar_pendentes():
    pendentes = Cadastro.query.filter_by(status="Pendente").all()

    return jsonify([
        {
            "id": p.id,
            "cnpj": p.cnpj,
            "requerente": p.requerente,
            "status": p.status
        } for p in pendentes
    ])



@app.post("/api/admin/approve/<int:id>")
def aprovar(id):
    item = Cadastro.query.get_or_404(id)
    item.status = "aprovado"
    db.session.commit()
    return jsonify({"message": "aprovado"})


@app.post("/api/admin/reject/<int:id>")
def rejeitar(id):
    item = Cadastro.query.get_or_404(id)
    item.status = "rejeitado"
    db.session.commit()
    return jsonify({"message": "rejeitado"})

# ----------------------------
# EXECUÇÃO
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)

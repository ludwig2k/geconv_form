import pandas as pd
from database import db, app
from models import Convenente

def importar_planilha(caminho_excel):
    df = pd.read_excel(caminho_excel)

    # Normaliza os nomes das colunas
    df.columns = [col.lower().strip().replace(' ', '_') for col in df.columns]

    with app.app_context():
        db.drop_all()
        db.create_all()

        for _, row in df.iterrows():
            item = Convenente(
                convenente=str(row.get('convenente')) if not pd.isna(row.get('convenente')) else None,
                tipo=str(row.get('tipo')) if not pd.isna(row.get('tipo')) else None,
                cnpj=str(row.get('cnpj')).strip() if not pd.isna(row.get('cnpj')) else None,
                processos_com_pendencia=str(row.get('processos_com_pendência') or row.get('processos_com_pendencia')),
                observacao=str(row.get('observação') or row.get('observacao'))
            )
            db.session.add(item)

        db.session.commit()

if __name__ == "__main__":
    importar_planilha("data/planilha_municipios.xlsx")
    print("✅ Planilha importada com sucesso!")

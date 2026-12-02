from datetime import datetime, timedelta

class ProcessoDefensoria:
    def __init__(self, numero: str, materia: str, data_intimacao: str):
        self.numero = numero
        self.materia = materia
        self.data_intimacao = datetime.strptime(data_intimacao, "%d/%m/%Y")
        self.prazo_simples = 15  # Prazo padrão CPC

    def calcular_prazo_dobrado(self) -> str:
        # Regra institucional: Art. 186 do CPC (Prazo em dobro para Defensoria)
        prazo_total = self.prazo_simples * 2
        data_final = self.data_intimacao + timedelta(days=prazo_total)
        return (
            f"Processo: {self.numero} ({self.materia})\n"
            f"Intimação: {self.data_intimacao.strftime('%d/%m/%Y')}\n"
            f"Prazo Legal (Dobrado - Art. 186 CPC): {prazo_total} dias corridos\n"
            f"Vencimento estimado: {data_final.strftime('%d/%m/%Y')}"
        )

# Testando na prática
caso_teste = ProcessoDefensoria("0701234-55.2026.8.07.0001", "Direito à Saúde", "02/12/2026")
print(caso_teste.calcular_prazo_dobrado())

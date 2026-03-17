from datetime import datetime, timedelta
import locale

try:
    locale.setlocale(locale.LC_TIME, 'pt_BR.UTF-8')
except:
    pass

def get_trip_calendar(start_date_str: str, days: int) -> str:
    """
    Gera o calendário exato com dias da semana para o roteiro.
    OBRIGATÓRIO usar antes de criar qualquer itinerário.
    
    Args:
        start_date_str: A data de início (formatos aceitos: 'DD/MM/YYYY' ou 'YYYY-MM-DD'). Ex: '30/01/2026'.
        days: Duração total da viagem em dias.
        
    Returns:
        Uma lista formatada contendo Data e Dia da Semana corretos para cada dia da viagem.
    """
    print(f"[calendar_tool] Calculando dias para: {start_date_str} ({days} dias)...")

    dt_start = None
    for fmt in ('%d/%m/%Y', '%Y-%m-%d', '%d-%m-%Y'):
        try:
            dt_start = datetime.strptime(start_date_str, fmt)
            break
        except ValueError:
            continue

    if not dt_start:
        return f"Erro: formato de data inválido. Use DD/MM/AAAA. Enviado: {start_date_str}"
    
    calendar_output = []
    calendar_output.append(f"----- CALENDÁRIO OFICIAL (USE ESTE) ------")

    for i in range(days):
        current_date = dt_start + timedelta(days=i)
        day_str = current_date.strftime("%d/%m/%Y")
        week_day = current_date.strftime("%A").capitalize()
        calendar_output.append(f"Dia: {i+1}: {day_str} - {week_day}")
    
    return "\n".join(calendar_output)

if __name__ == "__main__":
    print(get_trip_calendar("30/01/2026", 7))
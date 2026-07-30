from pathlib import Path
from agent import agent

VACANTE_PATH = Path(__file__).parent / "vacante.txt"

def leer_vacante(ruta: Path) -> str:
    """Lee la vacante desde un archivo de texto."""
    if not ruta.exists():
        raise FileNotFoundError(
            f"No se encontró '{ruta}'.\n"
            "Crea el archivo 'vacante.txt' y pega ahí el texto completo de la vacante."
        )
    with open(ruta, "r", encoding="utf-8") as f:
        return f.read().strip()

def main():
    print("=== Job Hunter Copilot ===")
    print(f"Leyendo vacante desde '{VACANTE_PATH}'...\n")

    vacante = leer_vacante(VACANTE_PATH)

    if not vacante:
        print("ERROR: El archivo 'vacante.txt' está vacío.")
        return

    print(f"Vacante cargada ({len(vacante)} caracteres). Analizando...\n")
    print("-" * 60)

    resultado = agent.invoke({"messages": [{"role": "user", "content": vacante}]})
    
    # Extraer el texto del último mensaje del agente
    mensajes = resultado.get("messages", [])
    if mensajes:
        print(mensajes[-1].content)
    else:
        print(resultado)

if __name__ == "__main__":
    main()
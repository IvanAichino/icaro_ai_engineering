from pathlib import Path
# Generamos un corpus enriquecido que incluya CÓDIGOS, RESOLUCIONES, IDs
# (justamente los casos donde la búsqueda densa falla y BM25 brilla)
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PDF_PATH = PROJECT_ROOT / "manual_avanzado.pdf"

paginas = [
    ("Manual Interno — Synapse SA (v2026)", [
        "Bienvenido/a a Synapse. Este manual reúne las resoluciones internas",
        "vigentes en 2026, codificadas con el formato AAAA-X-NN.",
        "Última actualización: enero 2026.",
    ]),
    ("Resolución 2024-A-17: Política de Licencias", [
        "Los empleados de planta tienen derecho a 15 días hábiles",
        "de licencia anual remunerada. Las licencias deben solicitarse",
        "con al menos 72 horas de anticipación al supervisor directo.",
        "La licencia por enfermedad requiere certificado médico desde el día 1.",
    ]),
    ("Resolución 2024-A-22: Trabajo Remoto", [
        "La jornada estándar es de 9 a 18 hs, de lunes a viernes.",
        "Se permiten hasta 2 días de trabajo remoto por semana.",
        "Los días presenciales obligatorios son martes y jueves.",
        "El código de acceso a la VPN se solicita a soporte@synapse.com.",
    ]),
    ("Resolución 2025-B-04: Política de Faltas", [
        "Las ausencias no justificadas se descuentan del sueldo mensual.",
        "Tres faltas injustificadas en un mes habilitan sanción disciplinaria.",
        "Las faltas por motivos de salud requieren certificado en 48 hs.",
    ]),
    ("Resolución 2025-B-09: Beneficios y Bonos", [
        "Synapse ofrece obra social OSDE 310 y bono anual por performance",
        "equivalente a 1 a 3 sueldos según evaluación. El gimnasio corporativo",
        "es de uso libre. Los descuentos en cursos están sujetos al código BENEF-2025.",
    ]),
    ("Resolución 2026-C-01: Errores Comunes en el Sistema", [
        "El error 0x80070005 al iniciar sesión indica permisos de Active Directory.",
        "Para resolverlo, escalá el ticket a soporte@synapse.com con el código del error.",
        "El error 0x8007007E corresponde a una DLL faltante: requiere reinstalación.",
    ]),
    ("Resolución 2026-C-04: Código de Conducta", [
        "Se espera respeto mutuo entre empleados, clientes y proveedores.",
        "Cualquier forma de acoso o discriminación se considera falta grave.",
        "El canal de denuncias es rrhh@synapse.com (confidencial).",
    ]),
]

def crear_pdf(destino: Path = PDF_PATH) -> Path:
    c = canvas.Canvas(str(destino), pagesize=A4)
    _, height = A4
    for titulo, lineas in paginas:
        c.setFont("Helvetica-Bold", 14)
        c.drawString(2 * cm, height - 2 * cm, titulo)
        c.setFont("Helvetica", 11)
        y = height - 3 * cm
        for linea in lineas:
            c.drawString(2 * cm, y, linea)
            y -= 0.7 * cm
        c.showPage()
    c.save()
    return destino


if __name__ == "__main__":
    route = crear_pdf()
    print(f"PDF generado: {route} ({len(paginas)} páginas)")
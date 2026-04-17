# 🎯 Cómo Usar Terraform Agentic Cost Analysis

## Resumen Ejecutivo

Esta herramienta es un **agente inteligente basado en IA** que:
- ✅ Valida tu código Terraform
- ✅ Estima costos mensuales/anuales
- ✅ Proporciona recomendaciones de optimización
- ✅ Se integra automáticamente en tus pipelines

## Inicio Rápido (5 minutos)

### 1. Instalación

```bash
# Clonar repositorio
git clone https://github.com/yourusername/terraform-agentic-cost-analysis.git
cd terraform-agentic-cost-analysis

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Configurar API Key

Elige un proveedor de IA:

**Opción 1: Claude (Recomendado)**
```bash
export CLAUDE_API_KEY="sk-ant-your-key-here"
# Obtener key en: https://console.anthropic.com
```

**Opción 2: GPT**
```bash
export GPT_API_KEY="sk-your-key-here"
# Obtener key en: https://platform.openai.com
```

**Opción 3: Gemini**
```bash
export GEMINI_API_KEY="AIza-your-key-here"
# Obtener key en: https://aistudio.google.com
```

### 3. Ejecutar Análisis

```bash
# Analizar directorio
terraform-analyzer analyze ./terraform

# O un archivo específico
terraform-analyzer analyze main.tf

# Ver el reporte
cat terraform_analysis_report.json | python -m json.tool
```

### 4. Interpretar Resultados

El reporte incluye:

```json
{
  "validation": {
    "errors": 2,           // Problemas críticos
    "warnings": 5          // Avisos
  },
  "cost_analysis": {
    "estimated_monthly_cost": 1250.50,   // Costo estimado
    "estimated_annual_cost": 15006.00
  },
  "ai_recommendations": {
    "cost_optimization_suggestions": [
      "Usar Reserved Instances para ahorrar 30%",
      "Implementar políticas de ciclo de vida en S3"
    ],
    "security_review": "..."
  }
}
```

---

## Uso Avanzado

### Opción de Cloud Provider

```bash
# AWS
terraform-analyzer analyze . --cloud aws

# Azure
terraform-analyzer analyze . --cloud azure

# GCP
terraform-analyzer analyze . --cloud gcp

# OCI
terraform-analyzer analyze . --cloud oci
```

### Cambiar Proveedor de IA

```bash
# GPT
terraform-analyzer analyze . --provider gpt

# Gemini
terraform-analyzer analyze . --provider gemini
```

### Guardar en Ubicación Específica

```bash
terraform-analyzer analyze . --output reports/analysis.json
```

### Formato Pretty

```bash
terraform-analyzer analyze . --format pretty
```

---

## API en Python

```python
from terraform_analyzer import TerraformAnalyzer

# Inicializar
analyzer = TerraformAnalyzer(llm_provider="claude")

# Analizar
results = analyzer.analyze_directory(
    tf_directory="./terraform",
    cloud_provider="aws"
)

# Usar resultados
print(f"Costo mensual: ${results['cost_analysis']['estimated_monthly_cost']}")
print(f"Errores: {len(results['validation']['errors'])}")
print(f"Recomendaciones: {results['ai_recommendations']}")

# Guardar
import json
with open("report.json", "w") as f:
    json.dump(results, f, indent=2)
```

---

## Integración en Pipelines

### GitHub Actions

#### Paso 1: Agregar Secret
- Settings → Secrets and variables → Actions
- New secret: `CLAUDE_API_KEY`

#### Paso 2: Workflow Ya Está Configurado
- Automáticamente ejecuta en cada push/PR
- Comenta en PRs con el análisis

#### Paso 3: Ver Resultados
- Actions → Selecciona el workflow
- Artifacts → `terraform-analysis-report`

### Azure DevOps

#### Paso 1: Crear Variable Group
- Pipelines → Library → New variable group
- Nombre: `terraform-analyzer-secrets`
- Variable: `CLAUDE_API_KEY`

#### Paso 2: Crear Pipeline
- New pipeline → Existing YAML
- Selecciona `.azure-pipelines/terraform-analysis.yml`

#### Paso 3: Ver Resultados
- Published → `terraform-analysis-report`

---

## Características

### 🔍 Validación

Detecta:
- ❌ Secretos hardcodeados
- ❌ Acceso público no intencionado
- ❌ Encriptación deshabilitada
- ❌ Permisos IAM demasiado permisivos

### 💰 Estimación de Costos

- Calcula costos mensuales/anuales
- Desglose por recurso
- Incluye múltiples proveedores cloud

### 🤖 Recomendaciones IA

- Análisis de seguridad
- Sugerencias de optimización de costos
- Recomendaciones de rendimiento

---

## Recursos Soportados

### AWS
- EC2 (t3, m5, c5)
- RDS
- S3
- EBS
- Lambda
- DynamoDB

### Azure
- Virtual Machines
- App Service
- MySQL/PostgreSQL
- SQL Server
- Storage

### GCP
- Compute Engine
- Cloud SQL
- Cloud Storage
- Cloud Run

### OCI
- Compute Instances
- Databases
- Object Storage

---

## Ejemplos de Casos de Uso

### 1. Revisar PR Antes de Desplegar

```bash
# El workflow automáticamente:
# - Valida el código
# - Estima costos
# - Comenta en el PR
```

### 2. Optimizar Costos Existentes

```bash
terraform-analyzer analyze ./prod-terraform --format pretty
# Leer recomendaciones de IA
# Implementar cambios
# Medir ahorro
```

### 3. Comparar Alternativas

```bash
# Analizar opción A
terraform-analyzer analyze ./option-a --output report-a.json

# Analizar opción B
terraform-analyzer analyze ./option-b --output report-b.json

# Comparar costos
cat report-a.json | jq .cost_analysis
cat report-b.json | jq .cost_analysis
```

### 4. Auditoría de Seguridad

```bash
terraform-analyzer analyze . --format pretty | grep -A 10 "security"
```

---

## Preguntas Frecuentes

### ¿Qué provider de IA recomiendan?

**Claude (Recomendado)** - Mejor balance de precio/calidad
- Buenas recomendaciones
- Rápido
- Económico

GPT - Más canija pero más caro
Gemini - Gratis pero con limitaciones

### ¿Mi código será enviado a la IA?

Sí, pero:
- Se envía solo a la IA elegida (Claude, GPT o Gemini)
- No se guarda data
- Es análisis temporal

**Nota:** Si tienes datos sensibles NO hardcodeados, es seguro.

### ¿Qué tan precisas son las estimaciones?

- **±10-20%** en la mayoría de casos
- Basadas en precios promedio
- No incluyen: data transfer, discounts por volumen

**Usa para:** Planificación y comparación
**No uses para:** Presupuestos finales (usa cloud calculators)

### ¿Funciona sin internet?

No, necesita:
- Conexión a la IA (Claude/GPT/Gemini)
- Conexión a internet para descargar modelos

### ¿Puedo ejecutarlo en Docker?

Sí:

```bash
docker build -t terraform-analyzer .
docker run -e CLAUDE_API_KEY=sk-ant-... \
  -v ./terraform:/tf \
  terraform-analyzer analyze /tf
```

---

## Troubleshooting

### Error: API Key Not Found

```bash
# Verificar que está set
echo $CLAUDE_API_KEY

# Si está vacío, configurar
export CLAUDE_API_KEY="tu-key"
```

### Error: No Terraform Files Found

```bash
# Verificar archivos .tf existen
find . -name "*.tf"

# Verificar ruta es correcta
ls -la ./terraform
```

### Import Error: anthropic

```bash
pip install anthropic
```

### Pipeline Tarda Mucho

- Proyectos grandes toman más tiempo
- Analiza módulos separadamente

---

## Mejores Prácticas

### ✅ Hacer

- Usar en PRs antes de desplegar
- Revisar recomendaciones de IA
- Monitorear costos regularmente
- Implementar sugerencias de seguridad
- Rotar API keys regularmente

### ❌ No Hacer

- Commitear API keys (usar secrets)
- Ignorar errores de seguridad
- Asumir exactitud 100% (revisar siempre)
- Compartir API keys en email
- Usar en datos muy sensibles sin review

---

## Comandos Útiles

```bash
# Instalación completa en Linux/Mac
bash setup.sh

# Instalación completa en Windows
setup.bat

# Ver ayuda
terraform-analyzer analyze --help

# Ejecutar análisis simple
terraform-analyzer analyze ./terraform

# Con todas las opciones
terraform-analyzer analyze . \
  --provider claude \
  --cloud aws \
  --output report.json \
  --format pretty

# Analizar y guardar como HTML (requiere json2html)
python -c "import json; data = json.load(open('terraform_analysis_report.json')); print(json.dumps(data, indent=2))"
```

---

## Contacto y Soporte

- 📖 Documentación: `/docs`
- 🐛 Issues: GitHub Issues
- 💬 Preguntas: GitHub Discussions
- 📧 Email: support@example.com

---

**¡Comienza a optimizar hoy! 🚀**

Para más detalles, ver:
- [Documentación Completa](docs/DOCUMENTATION.md)
- [Guía de Integración](docs/INTEGRACION_PIPELINES_GUIA_COMPLETA.md)
- [Quick Start](QUICKSTART.md)

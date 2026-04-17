# Guía Completa de Integración con Pipelines

## 📋 Tabla de Contenidos

1. [Integración con GitHub Actions](#github-actions)
2. [Integración con Azure DevOps](#azure-devops)
3. [Integración Local](#local)
4. [Troubleshooting](#troubleshooting)

---

## GitHub Actions

### Paso 1: Agregar API Key como Secret

1. Ve a tu repositorio en GitHub
2. Click en **Settings** → **Secrets and variables** → **Actions**
3. Click en **New repository secret**
4. Nombre: `CLAUDE_API_KEY`
5. Valor: Tu API key de Anthropic
6. Click en **Add secret**

### Paso 2: El workflow ya está configurado

El archivo `.github/workflows/terraform-analysis.yml` ya existe y se ejecutará automáticamente cuando:
- Hagas push a la rama `main` o `develop`
- Los archivos `.tf` cambien
- Abras un Pull Request

### Paso 3: Resultados

El workflow:
- ✅ Valida formato Terraform
- ✅ Analiza el código
- ✅ Estima costos
- ✅ Comenta en PRs con el análisis
- ✅ Guarda el reporte como artifact

### Ejemplo de Comentario en PR

```
## 📊 Terraform Analysis Report

### Validation
- ❌ Errors: 2
- ⚠️ Warnings: 5

### Cost Estimation
- 💰 Estimated Monthly: $1,250.50
- 📅 Estimated Annual: $15,006.00

### AI Recommendations
**Cost Optimization Suggestions:**
- Consider using AWS Reserved Instances for 30% savings
- Implement S3 lifecycle policies for cost optimization
- Right-size RDS instance allocation
```

---

## Azure DevOps

### Paso 1: Crear Grupo de Variables

1. Ve a **Pipelines** → **Library**
2. Click en **+ Variable group**
3. Nombre: `terraform-analyzer-secrets`
4. Agregar variable:
   - Name: `CLAUDE_API_KEY`
   - Value: Tu API key
   - ✅ Marcar "Keep this value secret"
5. Click en **Save**

### Paso 2: Crear el Pipeline

1. Ve a **Pipelines** → **New pipeline**
2. Selecciona **Azure Repos Git**
3. Selecciona tu repositorio
4. En "Configure", escoge **Existing Azure Pipelines YAML**
5. Selecciona `.azure-pipelines/terraform-analysis.yml`
6. Click en **Save and run**

### Paso 3: Configurar Permisos

Para que el pipeline acceda al grupo de variables:

1. Ve a **Pipelines** → **Library** → Grupo de variables
2. Ve a la pestaña **Pipeline permissions**
3. Click en **+**
4. Selecciona tu pipeline
5. Click en **Authorize**

---

## Integración Local

### Para Desarrollo Local

```bash
# 1. Instalar
pip install -r requirements.txt

# 2. Configurar API key
export CLAUDE_API_KEY="tu-clave"

# 3. Ejecutar análisis
terraform-analyzer analyze ./terraform

# 4. Ver reporte
cat terraform_analysis_report.json | python -m json.tool
```

### Pre-commit Hook (Git)

Para ejecutar análisis antes de cada commit:

Crear archivo `.git/hooks/pre-commit`:

```bash
#!/bin/bash
# Pre-commit hook para Terraform analysis

echo "Running Terraform analysis..."
python -m terraform_analyzer.cli analyze . --output .terraform-report.json

if [ $? -ne 0 ]; then
    echo "❌ Analysis failed"
    exit 1
fi

echo "✅ Analysis passed"
exit 0
```

Hacer ejecutable:
```bash
chmod +x .git/hooks/pre-commit
```

---

## Configuración Avanzada

### Cambiar Provider LLM

En GitHub Actions (`.github/workflows/terraform-analysis.yml`):

```yaml
- name: Run Terraform Analyzer
  env:
    GPT_API_KEY: ${{ secrets.GPT_API_KEY }}  # Cambiar a GPT_API_KEY
  run: |
    python -m terraform_analyzer.cli analyze . --provider gpt
```

Opciones: `claude`, `gpt`, `gemini`

### Especificar Proveedor Cloud

```bash
terraform-analyzer analyze . --cloud aws
# Opciones: aws, azure, gcp, oci
```

### Generar Reporte HTML

```bash
# Instalar herramienta de conversión
pip install json2html

# Generar HTML
python -c "
import json
from json2html import json2html

with open('terraform_analysis_report.json', 'r') as f:
    data = json.load(f)
    
html = json2html.convert(json=data)
with open('report.html', 'w') as f:
    f.write(html)
"
```

---

## Notificaciones

### Slack

Agregar notificación a Slack en GitHub Actions:

```yaml
- name: Send Slack Notification
  uses: slackapi/slack-github-action@v1
  with:
    webhook-url: ${{ secrets.SLACK_WEBHOOK_URL }}
    payload: |
      {
        "text": "Terraform Analysis: ${{ job.status }}",
        "blocks": [
          {
            "type": "section",
            "text": {
              "type": "mrkdwn",
              "text": "*Terraform Analysis Report*\nStatus: ${{ job.status }}"
            }
          }
        ]
      }
```

### Email en Azure DevOps

```yaml
- task: SendEmail@0
  inputs:
    smtpConnection: 'EmailConnection'
    To: 'team@company.com'
    From: 'terraform-agent@company.com'
    Subject: 'Terraform Analysis Report'
    Body: |
      Terraform analysis complete.
      Review the full report in the build artifacts.
```

---

## Troubleshooting

### Problema: Pipeline Falla - API Key No Encontrada

**Error:** `Error: API key not found. Set CLAUDE_API_KEY environment variable`

**Solución:**
1. Verifica que el secret existe en GitHub/Azure DevOps
2. Verifica que la variable está correcta en el workflow
3. Verifica que es "Keep this value secret" ✓

```bash
# Para verificar localmente
echo $CLAUDE_API_KEY
```

### Problema: No Encuentra Archivos Terraform

**Solución:**
1. Verifica que los archivos acaben en `.tf`
2. Verifica la ruta especificada
3. Verifica que los archivos estén en git

### Problema: Pipeline Tarda Mucho

**Solución:**
- Los proyectos grandes toman más tiempo
- Considera analizar módulos separadamente
- Aumenta el timeout en el pipeline

### Problema: Error de Módulo "anthropic"

**Solución:**
```bash
pip install anthropic
pip install -r requirements.txt
```

---

## Mejores Prácticas

### ✅ Hacer

- ✅ Usar secretos para API keys
- ✅ Ejecutar en PRs para revisar cambios
- ✅ Guardar reports como artifacts
- ✅ Monitorear costos regularmente
- ✅ Actualizar dependencias regularmente

### ❌ Evitar

- ❌ Commitear API keys
- ❌ Usar API keys en plain text
- ❌ Ejecutar sin validación previa
- ❌ Ignorar warnings de seguridad
- ❌ Olvidar rotar credenciales

---

## Monitoreo y Reportes

### Ver Reportes en GitHub

1. Ve a **Actions** en tu repositorio
2. Selecciona el workflow run
3. Click en **Artifacts**
4. Descarga `terraform-analysis-report`

### Ver Reportes en Azure DevOps

1. Ve a **Pipelines** → Selecciona tu pipeline
2. Click en **Published**
3. Descarga `terraform-analysis-report`

### Automatizar Reportes

```python
# script para procesar múltiples reports
import json
import glob

total_cost = 0
all_errors = []

for report_file in glob.glob('reports/*.json'):
    with open(report_file) as f:
        report = json.load(f)
        total_cost += report['cost_analysis']['estimated_monthly_cost']
        all_errors.extend(report['validation']['errors'])

print(f"Total Cost: ${total_cost:.2f}")
print(f"Total Errors: {len(all_errors)}")
```

---

## Resumen Rápido

| Plataforma | Secret | Archivo | Trigger |
|-----------|--------|---------|---------|
| GitHub | `CLAUDE_API_KEY` | `.github/workflows/terraform-analysis.yml` | Push/PR |
| Azure DevOps | Variable Group | `.azure-pipelines/terraform-analysis.yml` | Push/PR |
| Local | Variable ENV | Línea de comando | Manual |

---

## Recursos Adicionales

- 📖 [Documentación Completa](DOCUMENTATION.md)
- 🔗 [GitHub Actions Docs](https://docs.github.com/en/actions)
- 🔗 [Azure Pipelines Docs](https://docs.microsoft.com/en-us/azure/devops/pipelines)
- 🔗 [Terraform Docs](https://www.terraform.io/docs)

---

**¡Listo para integrar! 🚀**

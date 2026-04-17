# Quick Start Guide - Guía Rápida de Inicio

## English

### 5-Minute Setup (Configuración en 5 Minutos)

#### Step 1: Clone Repository
```bash
git clone https://github.com/yourusername/terraform-agentic-cost-analysis.git
cd terraform-agentic-cost-analysis
```

#### Step 2: Install
```bash
pip install -r requirements.txt
pip install -e .
```

#### Step 3: Configure API Key
```bash
export CLAUDE_API_KEY="your-api-key-here"
```

Get API key from: https://console.anthropic.com

#### Step 4: Run Analysis
```bash
# Analyze your Terraform
terraform-analyzer analyze ./your-terraform-directory

# View report
cat terraform_analysis_report.json | python -m json.tool
```

#### Step 5: Integrate with CI/CD
- **GitHub**: Add secret `CLAUDE_API_KEY` and enable `.github/workflows/terraform-analysis.yml`
- **Azure DevOps**: Create variable group and pipeline from `.azure-pipelines/terraform-analysis.yml`

### Advanced Usage

```python
from terraform_analyzer import TerraformAnalyzer

analyzer = TerraformAnalyzer(llm_provider="claude")
results = analyzer.analyze_directory("./terraform")

print(f"Monthly Cost: ${results['cost_analysis']['estimated_monthly_cost']}")
print(f"Issues: {len(results['validation']['errors'])}")
```

---

## Spanish / Español

### Configuración en 5 Minutos

#### Paso 1: Clonar Repositorio
```bash
git clone https://github.com/yourusername/terraform-agentic-cost-analysis.git
cd terraform-agentic-cost-analysis
```

#### Paso 2: Instalar
```bash
pip install -r requirements.txt
pip install -e .
```

#### Paso 3: Configurar Clave API
```bash
export CLAUDE_API_KEY="tu-clave-api-aqui"
```

Obtener clave API en: https://console.anthropic.com

#### Paso 4: Ejecutar Análisis
```bash
# Analizar tu Terraform
terraform-analyzer analyze ./tu-directorio-terraform

# Ver reporte
cat terraform_analysis_report.json | python -m json.tool
```

#### Paso 5: Integrar con CI/CD
- **GitHub**: Agregar secreto `CLAUDE_API_KEY` y habilitar `.github/workflows/terraform-analysis.yml`
- **Azure DevOps**: Crear grupo de variables y pipeline desde `.azure-pipelines/terraform-analysis.yml`

### Uso Avanzado

```python
from terraform_analyzer import TerraformAnalyzer

analyzer = TerraformAnalyzer(llm_provider="claude")
results = analyzer.analyze_directory("./terraform")

print(f"Costo Mensual: ${results['cost_analysis']['estimated_monthly_cost']}")
print(f"Problemas: {len(results['validation']['errors'])}")
```

### Características Principales (Main Features)

✅ **Validación de Código Terraform**
- Detecta secretos hardcodeados
- Verifica acceso público
- Valida mejores prácticas
- Soporta AWS, Azure, GCP, OCI

✅ **Estimación de Costos**
- Predice costos mensuales/anuales
- Desglose por recurso
- Integración con IA para optimización

✅ **Recomendaciones con IA**
- Análisis de seguridad
- Sugerencias de optimización
- Recomendaciones de rendimiento

## Troubleshooting / Solución de Problemas

### Problem: API Key Not Found
```bash
# Check if key is set
echo $CLAUDE_API_KEY

# Set it
export CLAUDE_API_KEY="your-key"
```

### Problem: Module Not Found
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Problem: No Terraform Files Found
- Ensure files end with `.tf`
- Check path is correct
- Verify file permissions

## Documents / Documentos

- 📖 [Full Documentation](docs/DOCUMENTATION.md)
- 🔗 [GitHub Actions Setup](docs/GITHUB_ACTIONS_INTEGRATION.md)
- 🔗 [Azure DevOps Setup](docs/AZURE_DEVOPS_INTEGRATION.md)
- 📦 [Installation Guide](docs/INSTALLATION.md)

## Support

- 📧 Email: support@example.com
- 🐛 Issues: GitHub Issues
- 💬 Discussions: GitHub Discussions

---

**¡Comienza a optimizar tus costos en la nube hoy! 🚀**

**Start optimizing your cloud costs today! 🚀**

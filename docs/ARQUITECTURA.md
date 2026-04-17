# Arquitectura del Proyecto

## 📐 Diagrama General

```
Terraform Files
    ↓
┌─────────────────────────────────┐
│  Terraform Parser               │
│  (terraform_parser.py)          │
│  - Parse HCL                    │
│  - Extract resources            │
│  - Extract variables/modules    │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│  Validators                     │
│  (validators.py)                │
│  - Security checks              │
│  - Best practices               │
│  - Cloud-specific rules         │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│  Cost Estimator                 │
│  (cost_estimator.py)            │
│  - Calculate resource costs     │
│  - Generate breakdown           │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│  LLM Handler                    │
│  (llm_handler.py)               │
│  - Call Claude/GPT/Gemini       │
│  - Generate recommendations     │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│  Main Analyzer                  │
│  (analyzer.py)                  │
│  - Orchestrate all components   │
│  - Generate report              │
└─────────────────────────────────┘
    ↓
JSON Report
```

## 📁 Estructura de Directorios

```
terraform-agentic-cost-analysis/
│
├── terraform_analyzer/              # Paquete principal
│   ├── __init__.py                 # Exporta clases públicas
│   ├── __main__.py                 # Entry point del módulo
│   ├── analyzer.py                 # Clase principal
│   ├── terraform_parser.py         # Parser HCL
│   ├── validators.py               # Validaciones
│   ├── cost_estimator.py          # Estimador de costos
│   ├── llm_handler.py             # Integración LLM
│   └── cli.py                     # Interfaz CLI
│
├── .github/workflows/
│   └── terraform-analysis.yml     # GitHub Actions workflow
│
├── .azure-pipelines/
│   └── terraform-analysis.yml     # Azure DevOps pipeline
│
├── docs/
│   ├── DOCUMENTATION.md           # Full documentation
│   ├── INSTALLATION.md            # Setup guide
│   ├── GITHUB_ACTIONS_INTEGRATION.md
│   ├── AZURE_DEVOPS_INTEGRATION.md
│   └── INTEGRACION_PIPELINES_GUIA_COMPLETA.md
│
├── examples/
│   ├── aws_example.tf             # AWS example
│   ├── azure_example.tf           # Azure example
│   ├── gcp_example.tf             # GCP example
│   └── usage_examples.py          # Python API examples
│
├── tests/
│   └── test_analyzer.py           # Unit tests
│
├── .gitignore                      # Git ignore rules
├── Dockerfile                      # Docker configuration
├── docker-compose.yml              # Docker compose
├── setup.sh                        # Linux/Mac setup
├── setup.bat                       # Windows setup
├── LICENSE                         # MIT License
├── CONTRIBUTING.md                # Contributing guide
├── QUICKSTART.md                  # Quick start guide
├── COMO_USAR.md                   # Usage guide (Spanish)
├── pyproject.toml                 # Package config
├── requirements.txt               # Dependencies
├── requirements-dev.txt           # Dev dependencies
└── README.md                      # Main README
```

## 🔄 Flujo de Ejecución

```
User executes:
terraform-analyzer analyze ./terraform

    ↓

CLI Entry (cli.py)
  - Parse arguments
  - Validate paths
  - Initialize Analyzer

    ↓

TerraformAnalyzer.analyze_directory()
  - Find all .tf files
  - Read file contents
  - Auto-detect cloud provider

    ↓

TerraformParser.parse()
  - Extract resources
  - Extract variables
  - Extract modules
  - Extract providers

    ↓

TerraformValidator.validate()
  - Security checks
  - Best practices
  - Cloud-specific rules
  - Syntax validation

    ↓

CostEstimator.estimate_costs()
  - Calculate hourly rates
  - Multiply by 730 hours/month
  - Generate breakdown

    ↓

LLMHandler.analyze_and_recommend()
  - Build prompt
  - Call CloudAI provider
  - Parse response

    ↓

Generate Report
  - Combine all results
  - Create summary
  - Return to user

    ↓

Output Report
  - Print to console
  - Save to JSON
  - Upload as artifact (CI/CD)
```

## 🔌 Componentes Principales

### 1. TerraformParser (terraform_parser.py)

**Responsabilidad:** Extraer información del código HCL

**Métodos principales:**
- `parse()` - Parse complete Terraform code
- `_extract_resources()` - Find resource blocks
- `_extract_variables()` - Find variable declarations
- `_extract_modules()` - Find module usage
- `_extract_providers()` - Find provider config

**Limitaciones:**
- Parser basado en regex (no completamente preciso)
- No valida sintaxis HCL
- Funciona mejor con Terraform bien formateado

### 2. TerraformValidator (validators.py)

**Responsabilidad:** Validar seguridad y mejores prácticas

**Validaciones:**
- Security: secretos hardcodeados, acceso público
- Best practices: IPs hardcodeadas, falta de tags
- Syntax: braces desbalanceadas
- Cloud-specific: reglas específicas de cada cloud

**Reglas personalizables:** Fácil agregar nuevas en `SECURITY_RULES` y `BEST_PRACTICES`

### 3. CostEstimator (cost_estimator.py)

**Responsabilidad:** Estimar costos de infraestructura

**Datos:**
- Precios por hora para cada tipo de recurso
- Factors: 730 horas/mes, region (simplificado)

**Precios por Cloud:**
- AWS_COSTS - EC2, RDS, S3, EBS, Lambda, DynamoDB, ElastiCache
- AZURE_COSTS - VMs, App Service, Databases, Storage
- GCP_COSTS - Compute, SQL, Storage, Cloud Run
- OCI_COSTS - Instances, Databases, Storage

**Limitaciones:**
- Precios aproximados
- No incluye data transfer
- No incluye discounts por volumen
- No considera reserved instances

### 4. LLMHandler (llm_handler.py)

**Responsabilidad:** Integración con LLMs

**Soportados:**
- Claude (Anthropic)
- GPT (OpenAI)
- Gemini (Google)

**Flujo:**
1. Build system prompt con contexto
2. Call LLM API
3. Parse response
4. Extract structured recommendations

**Providers:**
```python
if provider == "claude":
    client = anthropic.Anthropic(api_key=api_key)
elif provider == "gpt":
    client = openai.OpenAI(api_key=api_key)
elif provider == "gemini":
    genai.configure(api_key=api_key)
    client = genai.GenerativeModel("gemini-pro")
```

### 5. TerraformAnalyzer (analyzer.py)

**Responsabilidad:** Orquestar todos los componentes

**Métodos:**
- `analyze_directory()` - Analyze all TF files
- `analyze_file()` - Analyze single file
- `_detect_cloud_provider()` - Auto-detect cloud
- `_generate_summary()` - Create readable summary

## 📊 Estructura de Datos

### Input: Terraform Code

```hcl
resource "aws_instance" "web" {
  ami           = "ami-123456"
  instance_type = "t3.micro"
  tags = {
    Name = "web-server"
  }
}
```

### Internal: Parsed Resources

```json
{
  "resources": [
    {
      "type": "aws_instance",
      "name": "web",
      "properties": {
        "ami": "ami-123456",
        "instance_type": "t3.micro"
      },
      "full_id": "aws_instance.web"
    }
  ]
}
```

### Output: Analysis Report

```json
{
  "status": "success",
  "cloud_provider": "aws",
  "validation": {
    "valid": true,
    "errors": [],
    "warnings": []
  },
  "cost_analysis": {
    "estimated_monthly_cost": 150.00,
    "breakdown": [...]
  },
  "ai_recommendations": {
    "cost_optimization_suggestions": [...],
    "security_review": "...",
    "summary": "..."
  }
}
```

## 🔐 Seguridad

### Manejo de Secrets

- API Keys: Se leen de variables de entorno
- Terraform Secrets: No se procesan (análisis sintáctico)
- Reports: Contienen estructura de recursos, NO valores secretos

### Validaciones de Seguridad

```python
# Detecta
password = "hardcoded"           # ❌ Error
aws_key = "hardcoded"            # ❌ Error
publicly_accessible = true       # ⚠️ Warning

# No detecta
password = var.db_password       # ✅ OK (usar variables)
password = aws_secretsmanager.id # ✅ OK (usar secrets manager)
```

## 🔄 Extensibilidad

### Agregar Nueva Regla de Validación

```python
# En validators.py
def _check_custom_rule(self, code: str) -> List[Dict]:
    issues = []
    if "bad_pattern" in code:
        issues.append({
            "type": "custom",
            "severity": "warning",
            "message": "Custom rule violated"
        })
    return issues
```

### Agregar Nuevo Proveedor Cloud

```python
# En cost_estimator.py
NEW_CLOUD_COSTS = {
    "custom_instance": 0.50,  # per hour
    "custom_storage": 0.01,   # per GB
}

# En analyzer.py
elif cloud_provider == "new_cloud":
    "custom" in cost_map
```

### Agregar Nuevo LLM Provider

```python
# En llm_handler.py
elif self.provider == "new_llm":
    self._init_new_llm()

def _init_new_llm(self):
    import new_llm_sdk
    self.client = new_llm_sdk.Client(api_key=self.api_key)

def _call_new_llm(self, prompt: str) -> str:
    response = self.client.generate(prompt)
    return response.text
```

## 📈 Performance

### Complejidad

- **Parser**: O(n) - una pasada por el código
- **Validators**: O(n) - regex matching
- **Cost Estimator**: O(m) donde m = número de recursos
- **LLM Call**: O(1) - tiempo fijo más overhead network

### Benchmarks

- Parse 10 resources: ~100ms
- Validate: ~200ms
- Cost estimation: ~50ms
- LLM analysis: 5-30s (depende de LLM)
- **Total**: 5-35 segundos

### Optimización

- Cache LLM responses (no implementado)
- Parallel resource parsing (no implementado)
- Incremental analysis (no implementado)

## 🧪 Testing

### Test Structure

```
tests/
├── test_analyzer.py
│   ├── TestTerraformParser
│   │   ├── test_parse_resources()
│   │   ├── test_parse_variables()
│   │   └── test_parse_modules()
│   │
│   ├── TestTerraformValidator
│   │   ├── test_security_check_hardcoded_secret()
│   │   ├── test_security_check_public_access()
│   │   └── test_best_practices_hardcoded_ips()
│   │
│   └── TestCostEstimator
│       ├── test_estimate_aws_instance()
│       ├── test_estimate_multiple_resources()
│       └── test_cost_confidence()
```

### Ejecutar Tests

```bash
pytest tests/ -v
pytest tests/ --cov=terraform_analyzer
pytest tests/test_analyzer.py::TestTerraformParser -v
```

## 🚀 Deployment

### Docker

```bash
docker build -t terraform-analyzer .
docker run -e CLAUDE_API_KEY=sk-ant-... terraform-analyzer analyze /tf
```

### CI/CD

- GitHub Actions: `.github/workflows/terraform-analysis.yml`
- Azure DevOps: `.azure-pipelines/terraform-analysis.yml`

### PyPI (Future)

```bash
python -m build
twine upload dist/*
```

---

## 📚 Referencias

- [Terraform HCL Syntax](https://www.terraform.io/docs/configuration/syntax.html)
- [AWS Pricing](https://aws.amazon.com/pricing/)
- [Azure Pricing](https://azure.microsoft.com/en-us/pricing/)
- [GCP Pricing](https://cloud.google.com/pricing)
- [Claude API](https://docs.anthropic.com)
- [OpenAI API](https://platform.openai.com/docs)
- [Google Gemini API](https://ai.google.dev/docs)

# Linux Auth Log Analyzer & Brute-Force Detector

[Português](#português) | [English](#english)

---

## Português

Ferramenta desenvolvida em **Python** para extração, limpeza e análise automatizada de logs de autenticação do Linux (`auth.log`). O projeto identifica padrões de ataque de força bruta via SSH, classifica IPs suspeitos por severidade e gera relatórios exportáveis e visualizações para apoio à tomada de decisão em **SOC (N1)** e **Análise de Dados**.

### Funcionalidades

- **Parsing de logs semiestruturados:** Extração de timestamp, status de autenticação (`Accepted` / `Failed`), usuário alvo e endereço IP de origem via expressões regulares (`re`).
- **Detecção de força bruta:** Identificação de IPs com múltiplas tentativas falhas em janelas curtas de tempo (ex.: 5 ou mais falhas em menos de 2 minutos), com classificação de severidade.
- **Métricas de segurança e dados:** Contagem de usuários mais visados (como `root` e `admin`), taxa de falhas e distribuição temporal dos eventos.
- **Relatórios automatizados:** Exportação de tabela de alertas em `.csv` e gráfico com o Top 10 IPs ofensores em `.png`.

### Estrutura do Projeto

```text
linux-auth-log-analyzer/
├── data/
│   └── sample_auth.log        # Logs simulados/anonimizados para testes
├── src/
│   ├── parser.py              # Limpeza e estruturação dos logs em DataFrame
│   └── detector.py            # Regras de detecção, métricas e geração de gráficos
├── output/
│   ├── alerts_report.csv      # Relatório de IPs suspeitos e severidade
│   └── top_ips_chart.png      # Gráfico dos IPs com maior volume de falhas
├── README.md
└── requirements.txt           # Dependências (pandas, matplotlib)
```

### Tecnologias Utilizadas

- **Python 3**
- **Pandas** (manipulação e agregação de dados)
- **Matplotlib** (visualização de dados)
- **Expressões Regulares (`re`)**
- **Linux (`auth.log`)**

### Como Executar

1. Clone o repositório e acesse a pasta do projeto:

```bash
git clone [https://github.com/ana-victoria140/linux-auth-log-analyzer.git](https://github.com/ana-victoria140/linux-auth-log-analyzer.git)
cd linux-auth-log-analyzer
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Execute o analisador:

```bash
python src/detector.py
```

4. Confira os resultados gerados automaticamente na pasta `output/`:
   - : lista de IPs sinalizados, contagem de falhas e nível de severidade.
   - : gráfico de barras com os 10 IPs com mais tentativas falhas.
   - ![Top Offending IPs](output/top_ips_chart.png)

### Próximos Passos

- [ ] Suporte à leitura em tempo real (`tail -f`) para monitoramento contínuo.
- [ ] Integração com API pública de geolocalização de IPs para enriquecimento de alertas.

---

## English

A **Python**-based tool for automated extraction, cleaning, and analysis of Linux authentication logs (`auth.log`). The project detects SSH brute-force patterns, classifies suspicious IPs by severity, and outputs actionable CSV reports and visualizations for **SOC (Tier 1)** and **Data Analysis** workflows.

### Key Features

- **Semi-structured log parsing:** Extracts timestamps, authentication status (`Accepted` / `Failed`), target username, and source IP using regular expressions (`re`).
- **Brute-force detection:** Flags IPs generating multiple failed attempts within short time windows (e.g., 5+ failures in under 2 minutes) with severity classification.
- **Security & data metrics:** Tracks top targeted usernames (such as `root` and `admin`), overall failure rates, and event distribution over time.
- **Automated outputs:** Exports an alert summary in `.csv` and a bar chart of the Top 10 offending IPs in `.png`.

### Project Structure

```text
linux-auth-log-analyzer/
├── data/
│   └── sample_auth.log        # Sample/anonymized logs for testing
├── src/
│   ├── parser.py              # Log cleaning and DataFrame structuring
│   └── detector.py            # Detection rules, metrics, and chart generation
├── output/
│   ├── alerts_report.csv      # Flagged IPs and severity report
│   └── top_ips_chart.png      # Bar chart of top offending IPs
├── README.md
└── requirements.txt           # Dependencies (pandas, matplotlib)
```

### Tech Stack

- **Python 3**
- **Pandas** (data manipulation and aggregation)
- **Matplotlib** (data visualization)
- **Regular Expressions (`re`)**
- **Linux (`auth.log`)**

### How to Run

1. Clone the repository and navigate to the project folder:

```bash
git clone [https://github.com/ana-victoria140/linux-auth-log-analyzer.git](https://github.com/ana-victoria140/linux-auth-log-analyzer.git)
cd linux-auth-log-analyzer
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the analyzer:

```bash
python src/detector.py
```

4. Check the generated outputs inside `output/`:
   - `output/alerts_report.csv`: flagged IPs, failure counts, and severity levels.
   - `output/top_ips_chart.png`: bar chart of the top 10 IPs with failed login attempts.
   - 
![Top Offending IPs](output/top_ips_chart.png)
### Roadmap

- [ ] Real-time log tailing (`tail -f`) for continuous monitoring.
- [ ] Integration with a public IP geolocation API for alert enrichment.

---

## Autora / Author

**Ana Victoria Fossa**  
Engenharia Física (UNILA) | Python • Linux • Redes • Análise de Dados & Segurança  
[LinkedIn](https://www.linkedin.com/in/victoriaf1999/) • [Credly](https://www.credly.com/users/ana-victoria-fossa)

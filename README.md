# Claude Customer Analysis

Analysis of 200 companies using Claude, demonstrating that **SMEs and startups are the primary beneficiaries** and that **Claude adoption extends well beyond the software industry**.

## Key Findings

### 1. SMEs and Startups Dominate Claude's Customer Base

**64% of Claude customers are SMEs or startups** (128 out of 200 companies), compared to just 36% mid-size and enterprise. Small companies alone account for 60.5% of the customer base.

| Size | Count | Share |
|------|-------|-------|
| Small | 121 | 60.5% |
| Large | 40 | 20.0% |
| Medium | 32 | 16.0% |
| Startup | 7 | 3.5% |

![Size Distribution](chart_size_distribution.png)
![Size Breakdown](chart_size_breakdown.png)

### 2. Claude Adoption Spans 16 Industries

While software companies represent 51% of the customer base, **49% of customers come from 15 non-software industries** including Financial Services, Education, Healthcare, Legal, Life Sciences, and more. This demonstrates Claude's versatility as a general-purpose AI tool, not limited to tech.

| Industry | Count | Industry | Count |
|----------|-------|----------|-------|
| Software | 102 | Legal | 6 |
| Financial Services | 18 | Beneficial Deployments | 6 |
| Education | 13 | Life Sciences | 5 |
| Professional Services | 11 | Recruiting | 4 |
| Entertainment | 8 | Transportation | 1 |
| Healthcare | 8 | Insurance | 1 |
| Cybersecurity | 8 | Government | 1 |
| Ecommerce | 7 | Energy | 1 |

![Industry Distribution](chart_industry_distribution.png)

### 3. SMEs Lead Across All Industries

The cross-analysis of industry and company size shows that SMEs dominate not just in software, but across virtually every industry adopting Claude.

![Industry x Size](chart_industry_size_cross.png)

## Data

- **Source**: `claude_customer_companies.csv` (200 companies)
- **Columns**: Company Name, Geography, Size, Industry

## Usage

```bash
python analyze_customers.py
```

Generates 4 PNG charts in the current directory.

## Dependencies

- pandas
- matplotlib
- seaborn

## References
Original data is fetched from [Claude Customer Stories](https://claude.com/customers?f80ce999_sort_date=desc) (Claude by Anthropic, 2026)

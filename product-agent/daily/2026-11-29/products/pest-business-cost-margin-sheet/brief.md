# Brief: Pest Business Cost and Margin Sheet (d20261129-03)
- Niche: pest control. Type: xlsx. Price USD 24 / PKR 6,720 (1 USD = 280 PKR).
- Unique concept: totals chemicals, vehicles, licences, insurance and labour into cost per service and profit per technician-day, with break-even customers per route. Evidence P2 (research-pest-control.md): business counts conflict between sources (about 31,000-34,000 US businesses, average 4.5 employees per business per IBISWorld; Med-Low), so the product targets very small operators; P3: pest software from ~$39 to ~$350/month (Low-Med).
- Persona: small pest company owner. Pain: unknown profit per tech-day.
- Build: tools/sheets framework (xl.py) via qa/build_xlsx.py; verified with LibreOffice recalculation.
- Deviations from plan: profit per tech-day uses a "typical day" mix of services with counts; break-even customers use a recurring plan on the Inputs sheet and compare against route capacity; added price needed per service.

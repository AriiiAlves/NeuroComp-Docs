<!-- ARQUIVO GERADO AUTOMATICAMENTE por scripts/gerar_tabelas.py — não edite à mão. -->

*Gerado do schema oficial BIDS 1.11.2 (schema 2.0.1).*

| Coluna | Nível | Tipo | Descrição oficial (BIDS, em inglês) |
|---|---|---|---|
| `name` | <span class="badge req">OBRIGATÓRIO</span> | string | Name of the electrode contact point. |
| `x` | <span class="badge req">OBRIGATÓRIO</span> | number | Recorded position along the x-axis. |
| `y` | <span class="badge req">OBRIGATÓRIO</span> | number | Recorded position along the y-axis. |
| `z` | <span class="badge req">OBRIGATÓRIO</span> | number | Recorded position along the z-axis. |
| `type` | <span class="badge rec">RECOMENDADO</span> | string | Type of the electrode (for example, cup, ring, clip-on, wire, needle). |
| `material` | <span class="badge rec">RECOMENDADO</span> | string | Material of the electrode (for example, `Tin`, `Ag/AgCl`, `Gold`). |
| `impedance` | <span class="badge rec">RECOMENDADO</span> | number | Impedance of the electrode, units MUST be in `kOhm`. |

# The-Cost-of-Scottish-Wind
# Why Britain pays to turn wind off

An analysis of GB wind curtailment and constraint costs: what drives them,
who pays, and which fixes look most promising.

## The problem

Wind in the north of Britain is often generated faster than the transmission
network can move it south. The system operator (NESO) then pays wind farms
to reduce output and pays other generators, often gas, closer to demand to
increase theirs. These are called constraint costs, and they end up in
consumer bills.

## Questions this project tries to answer

1. How have curtailment volumes and constraint costs moved over time?
2. How much of the cost is explained by wind output vs the gas price?
3. Which proposed fix (network build, reformed national pricing,
   pre-day-ahead curtailment, storage) looks most effective, and by how much?

## Data sources

- Elexon Insights Solution API (BMRS): https://data.elexon.co.uk/bmrs/api/v1
  (no API key needed)
- NESO monthly balancing cost reports: https://www.neso.energy
- Gas price series: TBC (need a free daily source)

Contains BMRS data © Elexon Limited copyright and database right.

## Background reading

- NESO, "The balancing act": https://www.neso.energy/news/balancing-act
- Octopus Energy Wasted Wind tracker (an interested party in the pricing
  debate, so treat its framing as a claim to test):
  https://octopus.energy/britain-hits-pound1-5bn-wasted-wind-bill-three-months-earlier-than-in-2025/
- Modo Energy on curtailment and day-ahead reform:
  https://modoenergy.com/research/gb-wind-curtailment-day-ahead-market-reform-constraint-costs-cfd-bess-2026

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/fetch_elexon.py 2026-12-01
```

## Roadmap

- [ ] Part 1: fetch and store Elexon data (generation by fuel, system prices)
- [ ] Part 2: add curtailment / bid-offer data and a gas price series
- [ ] Part 3: analysis, constraint cost vs wind vs gas
- [ ] Part 4: compare solutions and write up conclusions

## Status

Early stages. Work in progress.

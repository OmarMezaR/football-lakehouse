# Football Lakehouse

> **Status:** In progress. This README describes the planned design.

An end-to-end data pipeline that collects football matches from several leagues and turns them into analytics-ready tables.

## Questions it answers
- Which league has the most goals per match?
- How strong is home advantage in each league?
- Which teams are in the best recent form?

## Architecture
```mermaid
flowchart LR
  A[football-data.org API] --> B[Bronze: raw JSON]
  B --> C[Silver: clean Delta tables]
  C --> D[Gold: star schema]
  D --> E[Power BI]
```

## Stack
Python, PySpark, Delta Lake, Databricks, Lakeflow Jobs, Power BI, GitHub Actions

## Data model (Gold)
| Table | Grain |
|---|---|
| `fact_match` | One row per match |
| `dim_team` | One row per team |
| `dim_competition` | One row per competition |
| `dim_date` | One row per calendar date |

## Data quality
- Unique match ID
- Home and away teams must be different
- Finished matches must have a non-negative score
- Invalid records go to a quarantine table

## Roadmap
- [ ] Ingest one league into Bronze
- [ ] Build Silver with incremental `MERGE`
- [ ] Build the Gold star schema
- [ ] Add quality checks and orchestration
- [ ] Add tests and CI
- [ ] Publish the dashboard

## Documentation to add
Setup instructions, source-to-target mapping, data dictionary, design decisions and lessons learned.

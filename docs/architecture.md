
# DataPilot Architecture

## 1. Overview

DataPilot uses a multi-agent architecture to automate
the end-to-end data engineering lifecycle.

AI agents analyze data, make decisions, and coordinate
data engineering tasks, while Python-based tools
execute the actual operations.

## 2. Architecture Workflow

Raw Data → Ingestion → Profiling → Cleaning →
Transformation → Validation → Data Modeling → Analytics

## 3. AI Agent Responsibilities

| Agent | Responsibility |
|---|---|
| Orchestrator Agent | Coordinates agents and manages the workflow. |
| Profiling Agent | Analyzes datasets and identifies data issues. |
| Cleaning Agent | Determines how to handle missing values, duplicates and inconsistencies. |
| Transformation Agent | Determines required transformations based on data and business requirements. |
| Validation Agent | Checks data quality and verifies processing results. |
| Modeling Agent | Identifies facts, dimensions and relationships for star schema generation. |
| Analytics Agent | Generates KPIs, SQL queries and analytical insights. |

### Why AI Agents?

AI agents make the platform intelligent by analyzing
datasets, deciding what operations are required,
and coordinating the data engineering workflow.

Python processing tools execute their decisions
and produce the actual datasets.

## 4. Medallion Architecture

- Bronze: Stores raw ingested data.
- Silver: Stores cleaned, validated and transformed data.
- Gold: Stores analytics-ready fact and dimension tables.

## 5. Overall Architecture

1. User uploads raw datasets.
2. Orchestrator Agent analyzes the task and coordinates specialized agents.
3. Agents determine the required data engineering operations.
4. Python processing tools execute those operations.
5. Data moves through Bronze, Silver and Gold layers.
6. Analytics Agent generates KPIs and SQL queries.
7. User receives analytics-ready datasets and insights.


## 6.Remember this fundamental design principle:
- AI Agents = Intelligence and decision-making.
- Python Tools = Actual data processing and execution.
- Orchestrator = Coordinates the complete workflow.
- Medallion Architecture = Organizes data through processing stages.
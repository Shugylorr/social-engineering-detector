# AI Agent for Detecting Social Engineering

Diploma project, Astana IT University.
Author: Kadyrbek Shugyla (CS-2410). Supervisor: Aliya Kanatova.

## Goal
An AI agent that analyzes messages from social networks, detects signs of
social engineering, estimates the risk level and gives recommendations
for safe behavior.

## Planned architecture
Input (Telegram bot) → Preprocessing → LLM agent → Tools
(classifier, tactic detector, URL checker, advice base) → Risk score → Response

## Stack
Python, FastAPI, XLM-RoBERTa (Hugging Face), LangGraph, ChromaDB, aiogram

## Datasets
- SMS Spam Collection (UCI)
- Nazario Phishing Corpus
- Collected RU/KZ scam messages (in progress)

## Repository structure
- `data/` – datasets
- `src/` – agent source code
- `notebooks/` – experiments
- `docs/` – architecture, taxonomy, presentations

## Status
Pre-defense 1 (December 2026): literature review, architecture design,
dataset selection.

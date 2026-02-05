# AGENTS.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

DRACO (Deep Research Accuracy, Completeness, and Objectivity) is a benchmark dataset from Perplexity AI for evaluating Deep Research systems. The dataset contains 100 complex research tasks across 10 domains with ~40 evaluation criteria each.

## Commands

### Setup
```bash
pip install -r requirements.txt
```

### Download Dataset
```bash
python download_dataset.py
```
Downloads the DRACO dataset from Hugging Face (`perplexity-ai/draco`) and saves it to `data/` as JSON.

### Explore Dataset
```bash
python explore_dataset.py
```
Analyzes downloaded data and prints statistics by domain. Requires running `download_dataset.py` first.

## Architecture

- `download_dataset.py` - Fetches dataset from Hugging Face using `datasets` library, saves to `data/draco_*.json`
- `explore_dataset.py` - Loads local JSON/JSONL files from `data/`, produces domain distribution analysis
- `data/` - Contains downloaded dataset files (not committed to git)
- `examples/` - Example usage scripts

## Dataset Structure

Each task contains:
- `id` - Unique identifier
- `domain` - One of 10 research domains (Academic, Finance, Law, Medicine, Technology, General Knowledge, UX Design, Personalized Assistant, Shopping, Needle in a Haystack)
- `problem` - Research task description
- Evaluation criteria (~40 per task)

# devtool-py-monorepo-dag-runner — Topological Monorepo Task Graph Planner & Cycle Detector

> Computes parallel execution waves (Kahn's topological sort) for monorepo build pipelines, detects circular package dependencies, and hashes inputs for build caching.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Computes parallel execution waves (Kahn's topological sort) for monorepo build pipelines, detects circular package dependencies, and hashes inputs for build caching.

**AR (مخطط مهام المستودعات المتعددة Monorepo وكاشف الحلقات المغلقة):** يرتب مهام البناء في مشاريع الـ Monorepo على دفعات متوازية ويكتشف الاعتماديات الدائرية تلقائياً.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-monorepo-dag-runner.git
cd devtool-py-monorepo-dag-runner
python core.py '{"app":["shared"],"worker":["shared"],"shared":[]}'
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-monorepo-dag-runner)

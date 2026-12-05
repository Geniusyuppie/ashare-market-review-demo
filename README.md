# A-share Market Review Lab

A reproducible demo of a market-review workflow for independent researchers. The sample is entirely synthetic and does not represent real securities, holdings, or market conditions.

## What works now

The underlying project has completed a cloud pilot that ranked constituents of an A-share theme by daily turnover and cross-checked the top ten against a separate query. That live-data pipeline remains private. This standalone fixture demonstrates the ranking and cross-check without network access or API keys. It is not a production alert or a trading system.

```sh
python3 demo.py
python3 demo.py --mismatch  # expected: exit 1; the report is withheld
```

The script sorts the primary extract, checks the ordered IDs and turnover against a distinct reference fixture, and withholds the table when the sources disagree. The reference in this demo is an independently specified fixture, not an independent market-data vendor. The two synthetic extracts are embedded in the script so the example can be run offline.

## What I plan to build with Grok

Use the Grok API to draft Chinese-language market briefs from public exchange and company disclosures, attaching a source URL and publication timestamp to each factual claim and keeping interpretation separate. Use Grok Build to implement the integration and its tests. Compare the prototype with a simple rules-based brief on frozen samples, measuring whether citations actually support the claims and counting unsupported statements. Keep a human review step; never place trades. Grok is not yet integrated.

## 中文说明

这是 A 股复盘项目的可复现小样：用模拟数据演示按成交额排名、对照两份数据，以及对账不一致时暂停输出。原项目已完成一次云端取数验证；这里不公开原代码、真实行情或密钥。Grok 接入和引用准确率评估是下一步计划。

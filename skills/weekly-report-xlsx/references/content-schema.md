# weekly-report-xlsx 内容 JSON 结构

把周任务整理成下面结构，再交给 `scripts/fill_weekly_report.py` 自动填表。

```json
{
  "daily": {
    "mon": "周一工作内容（写到C4）",
    "tue": "周二工作内容（写到C7）",
    "wed": "周三工作内容（写到C10）",
    "thu": "周四工作内容（写到C13）",
    "fri": "周五工作内容（写到C16）",
    "sat": "周六工作内容（写到C19）"
  },
  "plan": "写入D4（整块合并单元格）：本周计划落实+下周重点",
  "problems_and_actions": "写入E4（整块合并单元格）：问题+解决办法",
  "weekly_summary": "写入A22：周总结"
}
```

## 快速建议

- `daily.*` 每天 1-3 条，尽量“动作 + 结果”表达。
- `plan` 建议两段：`本周计划落实情况` + `下周重点`。
- `problems_and_actions` 建议两段：`存在问题` + `解决办法`。
- `weekly_summary` 控制在 1-3 句，突出主线与下周目标。

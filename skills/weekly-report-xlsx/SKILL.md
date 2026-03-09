---
name: weekly-report-xlsx
description: 按固定Excel模板批量生成/润色周报（尤其是“周计划与总结”类合并单元格模板）。当用户说“按这个表写周报”“按图里任务填上周内容”“直接帮我改xlsx周报”时使用。支持：读取模板结构、按周日期回填、把任务清单改写成可汇报文本，并用脚本一键写入Sheet1。
---

# Weekly Report XLSX

把零散任务（截图、任务列表、口述）转成可提交的中文周报，并写入既有 Excel 模板。

## 工作流

1. 找到源文件与模板
- 优先定位用户给出的 `.xlsx` 文件（常在桌面或 OneDrive Desktop）。
- 先识别目标 sheet（默认 `Sheet1`）与关键区域：`A1` 标题日期、`B4/B7/...` 日期列、`C` 每日内容、`D4` 计划、`E4` 问题与解决、`A22` 周总结。

2. 提取任务信息并重写
- 从任务图或清单提取“完成/进行中/待推进”事项。
- 每天内容按“动作 + 结果 + 下一步”改写，不要只抄原任务名。
- 对于计划/问题部分，合并为可汇报版本（条理清晰、语气专业）。

3. 执行自动填表
- 先按 `references/content-schema.md` 组织 JSON。
- 用脚本写入：

```bash
python scripts/fill_weekly_report.py \
  --xlsx "<周报xlsx路径>" \
  --start-date <YYYY-MM-DD> \
  --content-json "<内容json路径>" \
  --inplace
```

4. 质检
- 确认周区间为“周一到周日”。
- 确认只向合并区左上角写值（避免 `MergedCell` 报错）。
- 检查语气：有成果、有问题、有对策、有下周落点。

## 输出标准

- 中文输出，简洁但可执行。
- 每天内容尽量包含可见产出（图、分析、章节、数据处理、推进状态）。
- `plan` 与 `problems_and_actions` 使用分段标题（如“本周计划落实情况/下周重点”“存在问题/解决办法”）。
- 不编造硬性指标；不确定数据用“阶段性”“初步”“待复核”等稳健表述。

## Resources

- `scripts/fill_weekly_report.py`：自动写入模板。
- `references/content-schema.md`：内容 JSON 结构与写作建议。

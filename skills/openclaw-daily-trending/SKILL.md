---
name: openclaw-daily-trending
description: 每日从互联网（X/Twitter、Reddit、YouTube、GitHub）搜集OpenClaw最新有趣玩法和赚钱方法，整理成Top3可执行报告。触发词："今日OpenClaw Top3玩法"、"输出今日OpenClaw赚钱方法"、"更新OpenClaw社区玩法总结"。
---

# OpenClaw 每日趋势与赚钱玩法搜集

自动从社交媒体和社区搜集最新的OpenClaw玩法和赚钱方法，整理成结构化报告。

## 触发条件

当用户要求：
- "请输出今日 OpenClaw Top3 有趣玩法/赚钱方法
- 整理OpenClaw社区最新玩法
- 更新OpenClaw赚钱方法总结

## 工作流程

### 步骤1：搜索（优先级
1. 优先使用 `web_search`，搜索关键词：
   - "OpenClaw interesting uses money making methods Twitter Reddit 2025-2026
   - "OpenClaw 赚钱方法 玩法 中文 2026

2. 如果web_fetch被阻止，尝试使用browser访问（需要浏览器已启动）

### 步骤2：筛选要求
每条必须满足：
1. **至少2个非官方来源链接**（X/Twitter、Reddit、YouTube、GitHub、独立博客）
2. 官方文档链接最多1个，仅作补充
3. 必须标注发布/最近更新时间
3. 给出 **3-6步可复刻步骤**
4. 给出 **>=2个扩展方向**
5. 明确写出 **风险** 与 **验证方式**

### 步骤3：输出格式
中文输出，简洁结构：
```markdown
---
## 🥇 【排名】玩法名称
**最近更新时间: YYYY年MM月

**信息来源**:
1.  [名称](链接)
2.  [名称](链接)
3.  [补充](链接)（可选官方）

**可复刻步骤**:
1. ...
2. ...
3. ...

**扩展方向**:
1. ...
2. ...

**风险**:
- ...

**验证方式**:
- ...
---
```

## 输出要求
1. 优先选最近3个月内的最新信息
2. 必须来自社区用户真实案例，不要只用官方文档
3. 信息源优先级：X(Twitter) > Reddit > YouTube > GitHub Issues/Discussions > 独立博客
4. 明确区分真玩法和炒作，风险提示要清晰

## 定时触发（可选
当cron定时任务触发时，整理完成后可直接输出并推送，不需要额外询问用户。

## 参考案例
参考现有整理好的格式，可以在第一次执行后根据用户反馈迭代。

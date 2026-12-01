![Unfinished Atlas](assets/mark.svg)

# Unfinished Atlas

**The Pursuit of Understanding.**  
An evidence-grounded scientific reasoning framework for AI agents.  
*Question deeply. Conjecture boldly. Verify rigorously.*

[English](README.md) · [跨学科案例](examples/inquiries.md) · [贡献对照](docs/contributions.md)

研究中的地图总有留白。画出证据已经支持的范围，标出仍说得通的竞争解释，再找出足以重画边界的那项观察。智能体可以在证据尚不充分时给出流畅的解释。Unfinished Atlas 要求指出竞争解释之间的分歧，以及什么观察会改变研究决定。适用领域包括数学、统计、计算机、工程、自然科学、社会科学与交叉学科。

## 安装到 Codex 项目

在本仓库目录使用 Python 3 运行下列命令，参数为已有目标项目。随后在该项目中新开 Codex 会话，按名称选用技能。

```sh
python3 install.py /path/to/your/project
```

安装器将技能放入项目的 `.agents/skills/unfinished-atlas`。同名目录已存在时安装会停止。卸载前先检查个人修改，再仅移除该目录。本版从仓库安装。

## 从一个研究决定开始

> $unfinished-atlas 两个河流监测站的营养盐趋势相反，其中一站改变了采样时间。什么观察能区分采样时点偏差与真实变化？

| 路线 | 预期产物 |
| --- | --- |
| A · 构思 | 先记录独立方案，再引入批评，分别按研究问题与具体机制查新 |
| B · 诊断 | 列出竞争解释、相反预测和可行的判别实验 |
| C · 评审 | 核对对照、预算、独立单位和证据允许的结论 |
| D · 提炼 | 对有版本的具体策略记录来源、范围、反例与准入决定 |
| E · 执行 | 按已定协议与执行守则推进，记录事前预测、偏差、后处理隔离与复盘结果 |

[技能入口](skills/unfinished-atlas/SKILL.md)规定何时切换路线，[准入流程](skills/unfinished-atlas/references/admission.md)说明证据要求，[执行与评测守则](skills/unfinished-atlas/references/execution.md)约定算力执行防错与通用评测审计。本版将独立提案、低成本策略 ID 前置锚定、共享证据与后处理隔离检查、可追溯查新和决策校准连接到同一研究决定。选路和批评依靠宿主模型遵循指令。

## 资料与局限

[公开索引](skills/unfinished-atlas/references/strategies.md)有两项阅读起点，已准入学者策略为零。资料不足时继续使用通用方法并标出缺口。署名团队的观察、跨作品归纳和迁移假设分别记录。[环境测量、社会科学与数学案例](examples/inquiries.md)均独立构造。对实际研究决策的效果尚未评估。本版面向 Codex，其他平台尚未测试。

## 隐私、授权与参与

Unfinished Atlas 自身无遥测客户端、后台服务或自动同步。检索和文件读取受宿主平台权限及任务影响，提供机密材料前应查看平台的数据政策。[安全说明](SECURITY.md)

原创部分采用 [PolyForm Noncommercial 1.0.0](LICENSE)（Source Available），并附带[内部科研使用附加许可](COMMERCIAL_LICENSING.md#additional-permission-for-internal-research-use)：允许包括商业研究团队和企业实验室在内的任何组织在**内部研发与实验辅助**中免费使用与修改。禁止将本框架或其衍生包直接用于牟利或对外商业化提供（如付费 skill 商品、收费 SaaS/API、付费课程或商业咨询交付件）；此类用途须[单独授权](COMMERCIAL_LICENSING.md#uses-requiring-separate-authorization)。第三方部分沿用其原始授权。

感谢 Research Taste Distillation、Nuwa、Orchestra AI Research Skills 和 K-Dense Scientific Agent Skills。[来源说明](THIRD_PARTY_NOTICES.md)保留方法来源、其他参考与原始声明。引用请注明[版本及提交](CITATION.cff)。参与方式见[贡献指南](CONTRIBUTING.md)、[变更记录](CHANGELOG.md)和[路线图](ROADMAP.md)。

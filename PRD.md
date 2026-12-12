# hello55aaseclab 产品需求文档

总仓版本 `0.1.0`

| 版本 | 修订人 | 修订说明 |
| --- | --- | --- |
| 0.1.0 | 刘强委托 Agent | 建立入门练习基线 |
| HELLO#2 | 产销-工程执行 Agent | 更新第二轮个人练习及验收 |

## 一、概述

让已加入 55AA SecLab 的成员用一次小改动验证开发环境，并完成一次组织的交付流程。
学员需要练习仓的 Write 权限、55aaseclab 团队成员身份和个人 BitOS Agent Token。
评审人负责在 GitHub 留评审，验收人核对交付与任务记录。两者可由同一成员承担。

本轮由产销-工程执行 Agent 实现并验证，复核 Agent 核对候选变更和验证结果。
主 Agent 负责进展回写、推送、创建 PR 和评审后的合并。刘强（`cyruscyliu`）
负责 GitHub 评审及验收。

## 二、产品描述

### 2.1 范围

`v0.1.0` 用 Python 3 运行，在终端输出一行 `Hello, 55AA SecLab!`。
本轮交付限于更新 `PRD.md` 和新增根目录的 `pelican.svg`，属于个人练习，
无需发行。任务分支为 `onboarding/cyruscyliu/pilot-2-pelican`，合并目标为
`onboarding/cyruscyliu/pilot-2`，起点为 `v0.1.0`。

[GitHub Issue #2][issue] · [BitOS T-019][card]

### 2.2 练习流程

```mermaid
flowchart LR
    A[确认开发环境] --> B[创建个人目标分支]
    B --> C[登记 Issue 和 BitOS 卡]
    C --> D[用 PRD Skill 确认验收项]
    D --> E[在 Paseo worktree 开发和测试]
    E --> F[GitHub PR 评审]
    F --> G[合并到个人目标分支]
    G --> H[验收和清理]
```

1. 运行 `paseo .` 打开项目。在 GUI 新建 Agent 会话，读取 `AGENTS.md` 和章程四
   文件。验证模型能回复，Agent 能加载 `pm-prd-writer` 和其模板，且 BitOS
   `whoami` 返回本人和 `55aaseclab` 团队（`t32f819b3`）。
2. 在项目目录运行 `python3 hello.py` 与 `python3 -m unittest discover -s tests`。
   使用自己的 GitHub 用户名和本轮编号替换 `<github-login>` 和 `<round>`，从标签
   `v0.1.0` 创建并推送 `onboarding/<github-login>/<round>`，作为本轮合并目标。
3. 建立 GitHub Issue 和 BitOS 项目 `hello55aaseclab` 的原卡，互相链接。写明本人、
   评审人、目标分支和基线。用 `pm-prd-writer` 明确 §3 的需求和验收项，按协议开始
   原卡后读回「进行中」，再从个人目标分支创建 Paseo 任务 worktree。
4. 更新 PRD，绘制并验证 SVG，运行基线程序和测试，经复核后向个人目标分支开 PR。
   把评审人、PR 改动链接和完整待审 SHA 写回原卡。评审人在 GitHub 提交 Review。
   核对通过的待审提交后合并。
5. 从远端目标分支检出合并结果，打开 SVG，运行基线程序和测试。写回验收，关闭
   Issue 和 BitOS 卡，归档任务工作区并清理已合并的任务分支。个人目标分支保留
   本轮结果，下一轮另用编号。

## 三、功能需求

作为入门学员，我希望直接在本地浏览器打开根目录的 `pelican.svg`，以便用
可见的插画验证一次从实现到验收的交付流程。

- 插画为原创静态矢量图，展示一只骑自行车的鹈鹕。长喙、喉囊、两个车轮、车架
  和骑乘姿态应清晰可辨，画面完整显示。
- 文件使用 SVG 根命名空间，设置 `viewBox`，包含描述主题的 `title` 和 `desc`。
- `python3 hello.py` 退出码为 `0`，输出一行 `Hello, 55AA SecLab!`，
  并以换行结束。

## 四、非功能需求

程序仅依赖 Python 3 标准库，支持 macOS 和 Linux。API Key 与 Agent Token 保存在
各自客户端的凭据配置中。练习程序不读取这些凭据。
插画由单个 SVG 文件提供，可离线打开，无脚本及外部资源。

## 五、验收

- 在任务分支和合并后的个人目标分支，用 Python 标准库 `xml.etree.ElementTree`
  解析 SVG，确认根元素为 `{http://www.w3.org/2000/svg}svg`。
- 用本地浏览器直接打开 SVG，核对 §3 所列形象、姿态和自行车结构，确认无裁切。
- 运行 `python3 -m unittest discover -s tests`，测试全部通过。
  运行 `python3 hello.py`，核对 §3 所列退出码和输出。
- GitHub Issue 与 BitOS 原卡相互引用，原卡可查到 PR、评审提交、评审链接、合并
  提交和验收。任务工作区已归档。

[协作协议](third_party/constitution/PROTOCOL.md)

[issue]: https://github.com/55aaseclab/hello55aaseclab/issues/2
[card]: https://wanghai.jianxiaoyitech.com/tasks?view=list&open=T-019

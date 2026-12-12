# hello55aaseclab

55AA SecLab 新成员协作练习仓。

通过一个问候程序练习从 GitHub Issue、BitOS 待办和 PRD 到 Paseo 开发、GitHub 评审及结案。

## 子模块

| 子模块路径 | 用途 | 发行分支 |
| --- | --- | --- |
| `third_party/constitution` | [组织章程与协作协议](https://github.com/55aaseclab/constitution) | `main` |

## 快速开始

克隆项目总仓后，在仓库根目录运行以下命令检出固定的子模块版本。

```sh
git submodule update --init --recursive
```

安装 Python 3。在仓库根目录运行程序和测试。

```sh
python3 hello.py
python3 -m unittest discover -s tests
```

用 `paseo .` 打开项目。按 [PRD 的练习步骤](PRD.md#22-练习流程)领取任务。
每位学员从 `v0.1.0` 创建个人练习目标分支。

## 贡献

按组织协作协议登记和交付工作。本仓交付记号为 `HELLO`。
[协作协议](third_party/constitution/PROTOCOL.md) · [项目参数](AGENTS.md)

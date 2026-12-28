# Evidentia

A local desktop tool for pre-submission checks in collaborative biomedical research. This repository contains its **bilingual Hugo website**, illustrated manual, synthetic training files and retraction case library. The desktop application and private audit projects are distributed separately.

Evidentia 帮助生物医学研究团队在本机完成投稿前自查。本仓库包含中英文项目主页、操作手册、模拟练习及正式撤稿案例索引。桌面程序与用户的研究材料另行保存。

## Start here

- [English walkthrough](content/start.md) · [中文入门](content/start.zh.md)
- [Practice ZIP](static/downloads/practice.zip) · [模拟练习答案](content/practice.zh.md)
- [Case library data](data/cases.json) · [双语复核记录空表](static/downloads/worksheet.csv)

[Download Evidentia Desktop](https://github.com/jaspershen-lab/evidentia/releases/tag/v0.69.0) · [Installation guide](https://www.shen-lab.org/evidentia/start/) · [中文安装指南](https://www.shen-lab.org/evidentia/zh/start/)

Choose the Apple silicon or Windows x64 ZIP in the release assets and verify it before extraction. This preview is not notarized on macOS and is unsigned on Windows. Physical Windows validation is pending.

Contact [Shen Lab](https://shen-lab.org/) for help. Please do not post manuscripts, identifiable participant data, credentials, exported reports or project folders in issues.

## Local build

Use Hugo 0.145.0 and Python 3.10 or newer. No theme, remote font, analytics service or external Javascript is required.

```sh
hugo server --disableFastRender
```

Open the address printed by Hugo. English is the default and Chinese is under /zh/. To build, verify both languages and make a standalone offline edition, run the following from the repository root.

```sh
sh tools/build.sh
python3 tools/offline.py docs ../Evidentia-offline.zip
```

Use the generated docs folder as a static site. For a local file preview, extract the offline ZIP and open Evidentia/index.html. External journal sources require internet access. The site has no manuscript upload endpoint.

## Editorial scope

Content lives in content/ with matching English and .zh.md pages. The cases include journal and year, original and notice DOIs, field-specific exercises, publisher file links and hashes of archived copies where available. The teaching labels can overlap. The records are a selected educational collection, not an accuracy study. Journal notices take precedence over discovery leads. Only G01–G03 include observed numeric-module replays. The desktop screenshots show synthetic data. No publisher files are bundled.

Update the case source, linked downloads and tests together. Preserve the difference between a finding, an independently checked data relationship and an editorial conclusion.

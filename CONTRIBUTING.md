[首页](README.md) / 参与维护

# 维护医学 AI 论文索引

发现漏收、误收或链接错误，可直接[提交 Issue](https://github.com/jiangjin1999/awesome-medical-ai-conferences/issues/new)。请附上会议、年份、完整标题和官方论文页或 DOI。修改投稿日历时，请附当届官方征稿通知和时区。

## 修改数据

默认分支为 `main`。从仓库根目录运行以下命令，只需要 Python 3.9 或更高版本的标准库。

| 想修改的内容 | 修改位置 |
| :--- | :--- |
| 论文分类 | [papers.csv](data/papers.csv) 的 `category` 列，取值见 [categorize.py](scripts/categorize.py) 的 `NAMES` |
| 筛选时漏收的论文 | 在 [include_titles.txt](data/include_titles.txt) 添加原始标题，并在 CSV 中添加对应记录 |
| 误收的论文 | 在 [exclude_titles.txt](data/exclude_titles.txt) 添加原始标题，并删除对应 CSV 行 |
| 会议日期、投稿方向 | [投稿日历](docs/DEADLINES.md) |
| 会议来源、主题短名 | [catalog.py](scripts/catalog.py) |
| 首页、检索页与其他页面 | [首页模板](scripts/README.template.md)、[检索页模板](scripts/search.template.html)、[渲染逻辑](scripts/render.py) |

CSV 使用 UTF-8，列顺序为 `year,conference,category,track,title,url`。无专轨时留空 `track`，包含逗号的字段请用双引号包裹。标题名单每行一个完整标题，大小写需与来源一致。

```bash
python3 scripts/build.py --render
python3 scripts/build.py --check
python3 -m unittest discover -s tests
```

`--render` 仅读取 CSV，不抓取网络数据，也不应用标题名单。将数据与重新生成的页面一起提交。直接修改生成页面会在下次构建时被覆盖。双击 [docs/index.html](docs/index.html) 即可在本地测试检索。

## 维护概括与数据

在 [notes.jsonl](data/notes.jsonl) 中按论文的 `url` 查找记录。每行一个 JSON 对象，按 URL 与 CSV 关联。填写一句话 `summary` 和依据 `basis`（`reviewed` 为单独核对过的概括、`abstract` 为自动整理的摘要概括、`title` 为题意概括）。`datasets` 记录来源明确提到的名称，`data` 记录数据类型或样本信息。未查到时用空字符串，避免凭任务类别猜测数据集。

添加新论文后可单独补录信息。更新 URL 时，请同时调整对应记录。自动发布流程读取已有记录，不自动补写概括。运行上面的生成与检查命令后，一起提交改动。

## 发布在线检索

每次推送到 `main`，[发布流程](https://github.com/jiangjin1999/awesome-medical-ai-conferences/actions/workflows/pages.yml) 会从仓库中的 CSV 重新生成检索页。测试通过后，GitHub Pages 会更新[在线检索](https://jiangjin1999.github.io/awesome-medical-ai-conferences/)。发布只包含 `index.html`，不会抓取新论文或回写仓库。也可在 Actions 中选择 `main` 手动运行该流程。

## 从论文集全量更新

仅在更新来源时运行。下载过程需要网络、Bash 和 curl，原始文件缓存在 `.cache/`。

```bash
bash scripts/fetch_open.sh
python3 scripts/fetch_crossref.py
python3 scripts/parse.py
python3 scripts/build.py
git diff --stat
```

- Crossref 默认复用非空缓存，强制刷新可用 `python3 scripts/fetch_crossref.py --force`。
- 完整构建只处理缓存里出现的论文。若原始论文集缺少条目，请同时修正下载或解析规则。手动分类按会议、年份、标题保留，链接来自解析结果。
- 除明确排除的标题外，发现旧记录消失时构建会中止。先排查下载和解析结果，确认需要移除后可用 `python3 scripts/build.py --allow-removals`。缺失整届数据仍会报错。
- 扩展年份或会议时，更新 [会议配置](scripts/catalog.py)、下载脚本和 [解析器](scripts/parse.py)，同步检查未举办的届次和待补数据。

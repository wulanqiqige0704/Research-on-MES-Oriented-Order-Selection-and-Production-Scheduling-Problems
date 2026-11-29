# 上传说明（GitHub 网页版，无需安装 git）

本目录就是新的仓库内容，共 50 余个文件，按 `chapter3_mps_mdp/` 等分章目录组织。

## 一、先处理旧文件

1. 打开 https://github.com/wulanqiqige0704/Research-on-MES-Oriented-Order-Selection-and-Production-Scheduling-Problems
2. 找到根目录的 `Appendix Code.py`：
   - 想留作历史：点文件名 → 右上角铅笔旁的下拉 → Rename → 改为 `legacy/Appendix_Code_legacy.py`；
   - 不想留：点文件名 → 右上角垃圾桶 → Commit changes。
3. 如果根目录还有 `README.md`，可以保留，上传时会被本目录的 README 覆盖。

## 二、上传本目录

1. 在仓库首页点 **Add file → Upload files**。
2. 把本文件夹里的**所有文件和子文件夹**拖进网页（Windows 资源管理器里全选后拖入即可，GitHub 会保留目录结构）。
3. 下方 Commit changes 填：`v1.0-thesis: chapter3-6 code, diagnostics, docs`。
4. 点 **Commit changes**。

## 三、上传后核对

- 首页应能看到 `chapter3_mps_mdp/`、`chapter4_mes_shift/`、`chapter5_rescheduling/`、`chapter6_dt_mocchvql/`、`common/`、`data/`、`docs/`、`scripts/`、`tests/`；
- 打开 `README.md`，确认“状态”表与“与旧版 Appendix Code.py 的关系”两节显示正常；
- 打开 `docs/diagnostics.md`，确认四项检验数字在。

## 四、如果网页上传失败

文件多时网页可能报错，改用 **GitHub Desktop**：

1. 安装 GitHub Desktop，登录你的账号；
2. File → Clone repository → 选该仓库，克隆到本地；
3. 把本目录内容复制进克隆目录，删除旧的 `Appendix Code.py`；
4. 左下角填提交信息 → Commit to main → Push origin。

## 五、注意

- 不要把桌面上的 `ALL_CODE.md` 单独上传：它只是“所有代码合并成一个 Markdown”的清单，不是可运行仓库。
- 企业原始数据不要上传；`data/processed/` 里只有脱敏样例。

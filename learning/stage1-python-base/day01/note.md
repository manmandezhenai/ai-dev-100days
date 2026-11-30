# Day01：Python 开发环境搭建与 GitHub 仓库初始化

## 【核心知识点】

### 1. Python 3.10.x 安装与环境校验

- 从 Python 官方下载对应系统的 3.10.x 版本安装包，安装时勾选「Add Python to PATH」
- 安装完成后打开终端执行校验命令，确认版本与环境变量生效

```bash
python --version
pip --version
```

### 2. PyCharm Community 解释器配置

- 安装 PyCharm Community 版本，新建空目录后进入「Settings → Project → Python Interpreter」
- 选择「Add Interpreter → System Interpreter」，选中已安装的 Python 3.10.x 可执行文件
- 确认项目解释器生效后，验证内置终端可正常执行 python 与 pip 命令

### 3. Git 安装与全局身份配置

- 下载 Git 官方最新版安装包，按默认选项完成安装，重启终端后校验版本

```bash
git --version
```

- 执行全局身份配置，用户名与邮箱需与 GitHub 账号信息保持一致

```bash
git config --global user.name "你的GitHub用户名"
git config --global user.email "你的GitHub密码"
```

- 执行 `git config --list` 确认配置项全部生效

### 4. GitHub 远程空仓库创建步骤

- 登录 GitHub 账号，点击「New repository」创建空白仓库
- 仓库命名为 `ai-dev-100days`，选择「Public」权限，不勾选初始化 README、.gitignore 与 lincense
- 点击「Create repository」完成创建，复制远程仓库的 HTTPS / SSH 地址备用

## 【今日易错点】

1. Python 安装时未勾选环境变量选项，导致终端无法识别 python 命令，需手动添加安装目录到系统 PATH
2. Git 全局身份配置与 GitHub 账号不一致，会导致提交记录头像与账号不匹配，需重新执行 config 命令修正
3. 远程仓库初始化时勾选了 README 等文件，首次推送会出现分支冲突，需删除远程文件或执行 pull 合并
4. PyCharm 默认创建虚拟环境解释器，与系统全局环境混淆，需手动切换到目标 Python 3.10.x 解释器
# 如何上传到你的 GitHub 仓库（手机 / 电脑通用）

## 方式一：网页端零命令行上传（最省心，手机/电脑都能用）
1. 在手机或电脑上解压 `ai-video-skills-suite-v2.1-all-in-one.zip`。
2. 打开浏览器登录你的 GitHub，进入目标仓库（或点右上角 `+` → `New repository` 新建一个仓库）。
3. 点击仓库页面的 **Add file → Upload files**。
4. 将解压后的 `README.md` 和整个 `skills/` 文件夹直接拖入上传区，底部点 **Commit changes** 即可完成。

## 方式二：电脑终端一键 Git 推送（适合开发者）
在解压后的文件夹根目录打开终端，将 `<你的仓库地址>` 替换为你的真实仓库 URL（如 `https://github.com/yourname/ai-video-skills.git`）：

```bash
git init
git add README.md GITHUB_UPLOAD_GUIDE.md skills/
git commit -m "feat: add AI commercial video & digital-human skills suite v2.1"
git branch -M main
git remote add origin <你的仓库地址>
git push -u origin main
```

> 安全提醒：切勿将 GitHub 密码或 Personal Access Token (PAT) 明文发到任何聊天窗口或提交进代码仓库。

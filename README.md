# sol_voyage

SolComic 绘画与漫画资源项目。

## 目录

| 路径 | 说明 |
|------|------|
| `.cursor/skills/SolComic/` | SolComic 风格 skill（`@SolComic`） |
| `assets/comic/` | 分镜图、角色参考、合并脚本 |

## 角色

- **Mooves** — 参考 `assets/comic/solcomic-girl-portrait.png`、`solcomic-girl-fullbody.png`

## 合并四格漫画

```powershell
cd assets/comic
python merge_comic.py images_1.png images_2.png images_3.png images_4.png
```

输出：`comic-4panel.png`

## 在 Cursor 中使用

1. **File → Open Folder** → 选择本目录 `D:\comic\sol_voyage`
2. 对话中 `@SolComic` 或提及 Mooves / 四格漫画

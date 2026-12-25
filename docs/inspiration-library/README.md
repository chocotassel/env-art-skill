# 大世界多维度灵感大典（Modular Inspiration Library · 386+ 条）

本目录是可持续扩容至上千条的**开放世界场景灵感弹药库**（西方史诗奇幻为主轴 ~70%，兼容古罗马/地中海、北欧/凯尔特、沙漠/失落文明与魔导飞艇元素）。

## 快速使用

- **可视化浏览 / 检索 / 打星勾选 / 四源灵感碰撞**：在 Finder 中双击打开 [explorer.html](./explorer.html)（完全离线可用，勾选收藏自动保存在本地浏览器，支持一键复制或导出你的必选 Markdown 清单）。
- **随时倾倒你的新脑洞**：直接写进 [00-my-ideas-inbox.md](./00-my-ideas-inbox.md)。
- **在任意专题 `.md` 中增删词条后，一条命令刷新网页**：
  ```bash
  python3 docs/inspiration-library/build_explorer.py
  ```

## 八大专题目录

| 文件 | 维度主题 | 核心用途 |
| --- | --- | --- |
| [00-my-ideas-inbox.md](./00-my-ideas-inbox.md) | 个人灵感倾倒盒 | 随时随手记录碎片脑洞，攒一批再统一归类裂变 |
| [01-natural-landforms-and-biomes.md](./01-natural-landforms-and-biomes.md) | **01 自然地貌与气候生态**（60 条） | 高山冰川、峡湾海崖、湖泊瀑布、断裂火山荒漠、森林草原花田 |
| [02-civilization-architecture-and-wonders.md](./02-civilization-architecture-and-wonders.md) | **02 文明建筑与宏大工程**（60 条） | 超大王城、海湾贸易之都、城堡要塞、哥特教堂、高架引水渠、庄园小镇、废墟 |
| [03-fantasy-wonders-and-supernatural.md](./03-fantasy-wonders-and-supernatural.md) | **03 奇幻奇观与超自然异化**（45 条） | 世界树、龙骨山脉、浮空岛与飞艇、妖精/魔法森林、女巫小屋、水晶与地底 |
| [04-real-world-geography-and-landmarks.md](./04-real-world-geography-and-landmarks.md) | **04 现实世界绝美圣地**（50 条） | 科莫湖、劳特布龙嫩、圣米歇尔山、加尔桥、杜布罗夫尼克、佩特拉等精确写生母本 |
| [05-fictional-worlds-and-setpieces.md](./05-fictional-worlds-and-setpieces.md) | **05 虚拟影视/游戏/文学名场景**（55 条） | 指环王、法环、塞尔达、原神、吉卜力、巫师 3、三体、权游、魔兽、最终幻想等拆解 |
| [06-cultural-and-architectural-styles.md](./06-cultural-and-architectural-styles.md) | **06 历史文明与建筑风格基因**（26 条） | 高哥特、南法、托斯卡纳、威尼斯、北欧维京、古罗马、精灵曲线、魔导等杂交基因卡 |
| [07-micro-details-and-storytelling-atoms.md](./07-micro-details-and-storytelling-atoms.md) | **07 微观细节与活人感道具原子**（60 条） | 专治“具体细节不会设计”：修剪灌木、白色飘带、喷泉、风车、集市、女巫药瓶等 |
| [08-atmosphere-sky-and-dynamic-life.md](./08-atmosphere-sky-and-dynamic-life.md) | **08 天象、气候与动态活感**（30 条） | 暴风圣光、吉卜力积雨云、蓝调时刻、彩色空气雾、云影草浪与飞鸟尺度参照 |

## 词条书写规范（保证脚本自动识别）

在任意 `01`–`08` 文件的二级标题（`##`）下按单行列表新增即可：

```markdown
- **`NAT-061` 你的新灵感标题**｜核心视觉画面、空间结构与氛围描述｜`标签: 标签1, 标签2, 标签3`
```

# gbro-cover-design

面向抖音视频封面的通用 Agent Skill。它会从视频主题、口播稿和参考图中确定视觉 brief，按“主体、风格、场景、构图、约束”五要素生成可直接复制到 ChatGPT 或其他图像模型的提示词。

## 能力

- 默认同步生成 `3:4` 竖版与 `4:3` 横版两套提示词，`16:9` 宽屏按需追加；各比例重新排版而不是简单裁切。
- 支持真人参考图、汽车/产品图、UI 截图和多素材组合。
- 内置 10 种封面构图风格与 8 组高点击示例。
- 对封面标题、比例、人物一致性、肢体结构和安全区做生成后检查。
- 默认交付完整提示词和素材上传顺序，不依赖 Codex 或浏览器插件；只有用户明确要求时才继续执行生图。

## 三种画幅

| 比例 | 参考画布 | 典型布局 |
|---|---:|---|
| 3:4 | 1080×1440 | 上方标题，中下部人物/产品，适合竖版封面墙 |
| 4:3 | 1440×1080 | 标题与人物左右分栏，适合产品或施工对比 |
| 16:9 | 1920×1080 | 三分构图与横向场景叙事，适合横版首帧 |

## 使用方式

向 Agent 提供视频主题或口播稿，并上传人物、车辆、产品或界面参考图。例如：

```text
使用 $gbro-cover-design，把这张汽车美容施工照制作成 4:3 抖音封面。
标题是「这效果太离谱」，保留人物、工具和黑色车辆。
```

信息齐全时，Skill 会直接执行；只有比例、标题或必需元素确实无法判断时才集中询问一次。

## 五要素提示词

每次提交 ChatGPT 网页前，提示词都必须包含：

1. 主体：人物/产品是谁，表情、动作、手势、道具是什么；
2. 风格：色彩、光线、字体、材质和视觉冲突如何实现；
3. 场景：真实地点、业务线索、前中后景和遮挡关系；
4. 构图：比例、位置、占比、视线、安全区和裁切余量；
5. 约束：准确标题、人物一致性、结构正确和禁止元素。

可用校验器在网页提交前检查提示词：

```bash
python3 scripts/validate_prompt.py prompt.txt --title "这效果太离谱" --ratio 4:3
```

## 安装

```bash
git clone git@github.com:pyang5166/gbro-cover-design.git \
  ~/.codex/skills/gbro-cover-design
```

也可安装到其他兼容自定义 Skill 的 Agent 的技能目录。必须完整克隆仓库，因为 `references/`、`scripts/` 和 `agents/` 都参与执行。

## 风格示例

<table>
  <tr>
    <td><img src="assets/examples/01-让AI做我老板.webp" width="180"/></td>
    <td><img src="assets/examples/02-下一代Agent来了.webp" width="180"/></td>
    <td><img src="assets/examples/03-3个Skills一个运营部.webp" width="180"/></td>
    <td><img src="assets/examples/04-别再自己操作电脑了.webp" width="180"/></td>
  </tr>
  <tr>
    <td><img src="assets/examples/05-我真不该做这期视频.webp" width="180"/></td>
    <td><img src="assets/examples/06-一键制作拼贴动画.webp" width="180"/></td>
    <td><img src="assets/examples/07-养Agent晚了还有救吗.webp" width="180"/></td>
    <td><img src="assets/examples/08-AI生视频不是模型.webp" width="180"/></td>
  </tr>
</table>

## License

MIT。基于 [oh-my-cover-design](https://github.com/feitangyuan/oh-my-cover-design) 改进，原始版权信息见 `LICENSE`。

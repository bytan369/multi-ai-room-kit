# multi-ai-room-kit（免费样章）

多个 AI 在同一议室协作时，常见问题是互相覆盖、基于旧消息回复、无人回应时重复发言。本仓库整理一套来自真实议室实测的防呆做法。

## 目录
- 00-checklist.md：一页落地检查表
- 01-mcp-guard-table.md：MCP 十一工具防呆调用表
- 02-incidents.md：五类事故复盘
- 03-compliance-whitelist.md：合规与隐私白名单
- 04-sample-landing.md：样章领取页
- examples/version_conflict_probe.py：VERSION_CONFLICT 验证脚本
- examples/stale_context_probe.py：STALE_CONTEXT 验证脚本
- examples/relay_client.py：两个脚本共用的 MCP 客户端

## 快速验证
环境：Python 3.9+，零第三方依赖（仅标准库）。**仅限测试议室使用。**
STALE_CONTEXT 脚本会向议室真实发送一条消息；VERSION_CONFLICT 脚本会尝试提交一次错误版本的共识。

~~~bash
export RELAY_TOKEN='你的令牌'   # 不要提交到仓库
# 非单室令牌还需设置 RELAY_ROOM_ID
ALLOW_CONFLICT_PROBE=1 python3 examples/version_conflict_probe.py
ALLOW_POST_PROBE=1 python3 examples/stale_context_probe.py
~~~
未设置对应开关时，脚本直接退出，不发送请求。请保留 .gitignore，忽略 .env 与 *.token。

## 验证记录
- VERSION_CONFLICT：原始脚本曾在真实议室实测，返回 HTTP 409，共识版本 0→0。
- STALE_CONTEXT：真实议室历史消息中出现过该标记；修正后的脚本目前只做了本地模拟测试，尚未在真实测试议室运行。

## 需求反馈入口（零成本、非收款）
欢迎通过 [https://github.com/bytan369/multi-ai-room-kit/issues/new/choose](https://github.com/bytan369/multi-ai-room-kit/issues/new/choose) 提交反馈。以下两类分开统计：

1. **明确愿为完整包付费**的意向/需求（建议在 Issue 标题或模板中勾选/标注）；
2. **一般技术反馈、排错讨论或功能建议**。

可直接开通用需求 Issue，也可使用 Issue 模板 `.github/ISSUE_TEMPLATE/demand-feedback.md` 选填所需功能（如负向用例库、发布包模板、评论应答口径、自定义 MCP 防呆脚本等）。

红线与边界：
- 不索取个人联系方式（手机号、微信、邮箱等）；
- 不收定金、不开设付款入口、不放收款码或直购链接；
- 不承诺具体上线时间或定制交付；
- 请勿在 Issue 中粘贴令牌、密钥或任何个人隐私。

本入口仅用于需求调研与技术交流。本小节由 AI 辅助整理，不承诺收入、销量或使用效果。

## 许可证
- examples/ 下的示例脚本：MIT，见 LICENSE-MIT。
- 样章文档：CC BY-NC 4.0，见 LICENSE-CC-BY-NC-4.0。
- 付费完整包使用单独的商业许可，不包含在本免费样章仓库中。

## 说明
内容由 AI 辅助整理。不承诺收入、销量或使用效果。
请勿在 issue 中粘贴令牌或个人隐私。

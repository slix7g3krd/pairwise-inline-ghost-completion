# pairwise-inline-ghost-completion

## 领域

应用开发

## 主题

行内补全幽灵文本

## 说明

补全按请求锚点校验、接受按差异合并、撤销按分层记录。

## 目录

- `ai/__init__.py`
- `ai/ghosttext.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_ghosttext.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。

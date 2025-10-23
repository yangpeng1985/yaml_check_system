import yaml

def parse_yaml(yaml_text):
    """解析yaml文本"""
    try:
        return yaml.safe_load(yaml_text)
    except yaml.YAMLError as e:
        raise ValueError(f"YAML解析失败: {e}")

def get_all_keys(d, prefix=""):
    """递归获取所有key路径，用于删除检查"""
    keys = []
    if isinstance(d, dict):
        for k, v in d.items():
            new_key = f"{prefix}.{k}" if prefix else k
            keys.append(new_key)
            keys.extend(get_all_keys(v, new_key))
    return keys

def has_nested_key(d, key_path):
    """
    只判断 key 是否存在（不关心值），
    支持 key_path 形如 'a.b.c'。
    返回 True 表示存在，False 表示不存在。
    """
    keys = key_path.split('.')
    current = d
    for k in keys:
        if isinstance(current, dict) and k in current:
            current = current[k]
        else:
            return False
    return True

def check_deleted_keys(delete_keys_text, modified_yaml_text):
    """检查指定key是否已从配置中删除（只判断key存在性）"""

    # ---- 解析删除列表 ----
    delete_keys = []
    # 先尝试解析为yaml
    try:
        parsed = parse_yaml(delete_keys_text)
    except ValueError:
        # 如果解析失败（比如纯文本格式），当作行分割的key列表
        parsed = None

    if isinstance(parsed, dict):
        # delete_keys 格式或普通yaml片段
        if "delete_keys" in parsed and isinstance(parsed["delete_keys"], (list, tuple)):
            delete_keys = parsed["delete_keys"]
        else:
            # 普通yaml片段 -> 提取所有 key 路径
            delete_keys = get_all_keys(parsed)
    elif isinstance(parsed, list):
        delete_keys = parsed
    elif isinstance(parsed, str) and parsed.strip():
        # 当yaml.safe_load返回字符串（极少见），或解析失败后走到这里
        delete_keys = [k.strip() for k in delete_keys_text.splitlines() if k.strip()]
    elif parsed is None:
        # parse失败，退回到按行分割
        delete_keys = [k.strip() for k in delete_keys_text.splitlines() if k.strip()]
    else:
        raise ValueError("方案输入无法识别，请输入key列表或yaml片段。")

    # ---- 解析修改后yaml ----
    modified_yaml = parse_yaml(modified_yaml_text)
    if not isinstance(modified_yaml, dict):
        raise ValueError("修改后的配置必须是字典格式")

    # ---- 检查删除情况（仅判断 key 是否存在）----
    not_deleted = []
    for key in delete_keys:
        # 忽略空的 key 条目（防止空行或空格）
        if not key or not isinstance(key, str):
            continue
        # 只要 key 存在（has_nested_key 返回 True），就算“未删除”
        if has_nested_key(modified_yaml, key):
            not_deleted.append(key)

    if not not_deleted:
        return "✅ 检查通过：所有指定配置均已删除。"
    else:
        return "❌ 以下配置未删除:\n" + "\n".join(not_deleted)

import yaml

def parse_yaml(yaml_text):
    """解析yaml文本"""
    try:
        return yaml.safe_load(yaml_text) or {}
    except yaml.YAMLError as e:
        raise ValueError(f"YAML解析失败: {e}")

def get_all_key_paths(d, prefix=""):
    """递归获取所有key路径"""
    keys = []
    if isinstance(d, dict):
        for k, v in d.items():
            new_key = f"{prefix}.{k}" if prefix else k
            keys.append(new_key)
            keys.extend(get_all_key_paths(v, new_key))
    return keys

def get_value_by_path(d, path):
    """根据路径获取value"""
    keys = path.split('.')
    current = d
    for k in keys:
        if isinstance(current, dict) and k in current:
            current = current[k]
        else:
            return None
    return current

def check_added_yaml(before_text, after_text, added_text, check_value=False):
    """
    检查新增配置是否正确。
    规则：
    1. 新增配置的key不应在before中出现；
    2. 新增配置的key应在after中出现；
    3. 若check_value=True，还要验证value一致。
    """
    before = parse_yaml(before_text)
    after = parse_yaml(after_text)
    added = parse_yaml(added_text)

    added_keys = get_all_key_paths(added)
    before_keys = get_all_key_paths(before)
    after_keys = get_all_key_paths(after)

    problems = []

    # Step 1: 检查新增key是否已在原配置中存在
    existing_keys = [k for k in added_keys if k in before_keys]
    if existing_keys:
        problems.append("❌ 以下配置原本就存在（不应标记为新增）:\n" + "\n".join(existing_keys))

    # Step 2: 检查新增key是否都出现在修改后配置中
    missing_keys = [k for k in added_keys if k not in after_keys]
    if missing_keys:
        problems.append("❌ 以下配置在修改后缺失（新增失败）:\n" + "\n".join(missing_keys))

    # Step 3: 检查 value 一致性（可选）
    if check_value:
        mismatch = []
        for key in added_keys:
            added_val = get_value_by_path(added, key)
            after_val = get_value_by_path(after, key)
            if after_val != added_val:
                mismatch.append(f"{key}（方案值={added_val}, 实际值={after_val}）")
        if mismatch:
            problems.append("❌ 以下配置的值与方案不一致:\n" + "\n".join(mismatch))

    if not problems:
        return "✅ 检查通过：所有新增配置均符合要求。"
    else:
        return "\n\n".join(problems)

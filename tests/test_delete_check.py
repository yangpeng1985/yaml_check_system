import pytest
from utils.yaml_tools import check_deleted_keys

def test_key_exists_value_different():
    """key 存在、value 不同，仍应判定为未删除（只检查 key）"""
    delete_keys = "a"
    modified_yaml = """
    a: 2
    """
    result = check_deleted_keys(delete_keys, modified_yaml)
    assert "a" in result and "未删除" in result

def test_key_deleted():
    delete_keys = "a"
    modified_yaml = """
    b: 1
    """
    result = check_deleted_keys(delete_keys, modified_yaml)
    assert "检查通过" in result

def test_yaml_fragment_extract_keys():
    """方案以yaml片段给出（a: 1），提取到 key 'a' 并判断"""
    delete_keys = """
    a: 1
    nested:
      x: 1
    """
    modified_yaml = """
    a: 100
    nested:
      x: 2
    """
    result = check_deleted_keys(delete_keys, modified_yaml)
    # a 和 nested.x 都存在，应该都列出来
    assert "a" in result
    assert "nested.x" in result

def test_dot_path_key():
    """方案使用点路径形式 key，检查嵌套 key"""
    delete_keys = "nested.x"
    modified_yaml = """
    nested:
      x: value
    """
    result = check_deleted_keys(delete_keys, modified_yaml)
    assert "nested.x" in result

def test_invalid_modified_yaml():
    delete_keys = "a"
    modified_yaml = "not: [valid: yaml"  # 非法
    with pytest.raises(ValueError):
        check_deleted_keys(delete_keys, modified_yaml)

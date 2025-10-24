import pytest
from utils.add_check_tools import check_added_yaml

def test_all_good_key_only():
    """仅检查key，全部新增正确"""
    before = """
    db:
      host: 127.0.0.1
    """
    after = """
    db:
      host: 127.0.0.1
      port: 3306
    """
    added = """
    db:
      port: 3306
    """
    result = check_added_yaml(before, after, added, check_value=False)
    assert "检查通过" in result

def test_before_already_has_key():
    """before中已有key，应报错"""
    before = """
    a: 1
    """
    after = """
    a: 1
    """
    added = """
    a: 2
    """
    result = check_added_yaml(before, after, added)
    assert "原本就存在" in result

def test_missing_after_key():
    """after中缺少key，应报错"""
    before = """
    a: 1
    """
    after = """
    a: 1
    """
    added = """
    new:
      value: 5
    """
    result = check_added_yaml(before, after, added)
    assert "缺失" in result

def test_value_mismatch():
    """检查value时，值不一致应报错"""
    before = ""
    after = """
    api:
      version: 2
    """
    added = """
    api:
      version: 1
    """
    result = check_added_yaml(before, after, added, check_value=True)
    assert "值与方案不一致" in result

def test_multiple_problems():
    """同时存在多个问题"""
    before = "a: 1"
    after = ""
    added = """
    a: 1
    b: 2
    """
    result = check_added_yaml(before, after, added)
    assert "原本就存在" in result
    assert "缺失" in result

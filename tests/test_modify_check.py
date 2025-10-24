import pytest
from utils.yaml_tools import check_modify_config

def test_all_correct():
    original = {"a": 1, "b": {"c": 2}}
    modified = {"a": 10, "b": {"c": 5}}
    plan = {"a": 10, "b": {"c": 5}}
    result = check_modify_config(original, modified, plan)
    assert "✅" in result

def test_missing_in_original():
    original = {"a": 1}
    modified = {"a": 10, "b": 2}
    plan = {"b": 2}
    result = check_modify_config(original, modified, plan)
    assert "修改前配置中不存在" in result

def test_missing_in_modified():
    original = {"a": 1, "b": 2}
    modified = {"a": 10}
    plan = {"b": 20}
    result = check_modify_config(original, modified, plan)
    assert "修改后配置中不存在" in result

def test_value_not_match():
    original = {"a": 1}
    modified = {"a": 9}
    plan = {"a": 10}
    result = check_modify_config(original, modified, plan)
    assert "value与修改方案不一致" in result

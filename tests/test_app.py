import pytest
import sys
import os

# 添加app目录到Python路径
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'app'))

from app import dedupe_header

def test_dedupe_header_no_duplicates():
    """测试没有重复项的情况"""
    input_columns = ["id", "name", "age"]
    expected = ["id", "name", "age"]
    assert dedupe_header(input_columns) == expected

def test_dedupe_header_all_duplicates():
    """测试全部重复的情况"""
    input_columns = ["id", "id", "id"]
    expected = ["id", "id.1", "id.2"]
    assert dedupe_header(input_columns) == expected

def test_dedupe_header_mixed_duplicates():
    """测试混合重复的情况"""
    input_columns = ["id", "name", "id", "name", "name"]
    expected = ["id", "name", "id.1", "name.1", "name.2"]
    assert dedupe_header(input_columns) == expected

def test_dedupe_header_empty_list():
    """测试空列表"""
    assert dedupe_header([]) == []

def test_dedupe_header_single_item():
    """测试单个项目"""
    assert dedupe_header(["id"]) == ["id"]
from collections import defaultdict
from typing import List

def dedupe_header(columns: List[str]) -> List[str]:
    """
    使表头列名唯一，通过为重复项添加数字后缀。
    
    规则:
    - 第一次出现的名称保持原样
    - 第2、3...次出现的相同名称添加".1"、".2"等后缀
    - 完全保留输入顺序
    - 输入是字符串列表(列名); 输出是相同长度的列表
    
    示例:
    ["id", "name", "id", "name", "name"] -> ["id", "name", "id.1", "name.1", "name.2"]
    """
    seen_counts = defaultdict(int)
    result: List[str] = []
    
    for col in columns:
        count = seen_counts[col]
        if count == 0:
            result.append(col)
        else:
            result.append(f"{col}.{count}")
        seen_counts[col] += 1
    
    return result

if __name__ == "__main__":
    # 测试用例
    test_cases = [
        ["id", "name", "age"],
        ["id", "id", "id"],
        ["id", "name", "id", "name", "name"]
    ]
    
    print("数据去重功能测试:")
    for i, test_case in enumerate(test_cases, 1):
        result = dedupe_header(test_case)
        print(f"测试 {i}: {test_case} -> {result}")
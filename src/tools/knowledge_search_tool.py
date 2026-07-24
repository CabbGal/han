"""知识库搜索工具 - 用于检索费用报销制度相关条款"""
from langchain.tools import tool
from coze_coding_dev_sdk import KnowledgeClient, Config
from coze_coding_utils.log.write_log import request_context
from coze_coding_utils.runtime_ctx.context import new_context


@tool
def search_expense_policy(query: str) -> str:
    """搜索费用报销制度知识库，获取相关条款内容。
    
    当需要查询费用报销制度的具体规定时使用此工具，例如：
    - 查询某类费用的报销标准
    - 查询发票要求
    - 查询审批流程
    - 查询不予报销的情形
    
    Args:
        query: 搜索关键词，如"住宿费标准"、"招待费附件要求"、"发票要求"等
    
    Returns:
        相关的制度条款内容
    """
    ctx = request_context.get() or new_context(method="search_expense_policy")
    config = Config()
    client = KnowledgeClient(config=config, ctx=ctx)
    
    response = client.search(
        query=query,
        top_k=3,  # top-k 为 3
    )
    
    if response.code == 0:
        if not response.chunks:
            return "未找到相关的制度条款。"
        
        results = []
        for i, chunk in enumerate(response.chunks, 1):
            results.append(f"【条款{i}】(相关度: {chunk.score:.2f})\n{chunk.content}")
        
        return "\n\n---\n\n".join(results)
    else:
        return f"搜索失败: {response.msg}"

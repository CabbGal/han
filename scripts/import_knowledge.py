"""将费用报销制度文件导入知识库"""
import os
from coze_coding_dev_sdk import KnowledgeClient, Config, KnowledgeDocument, DataSourceType, ChunkConfig
from coze_coding_utils.runtime_ctx.context import new_context

ctx = new_context(method="knowledge_import")
config = Config()
client = KnowledgeClient(config=config, ctx=ctx)

# 读取费用报销制度文件
file_path = os.path.join(os.getenv("COZE_WORKSPACE_PATH", "/workspace/projects"), "assets", "费用报销制度_20260724155841808.md")
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

print(f"文件大小: {len(content)} 字符")

# 配置分段参数
chunk_config = ChunkConfig(
    separator="\n",
    max_tokens=500,  # 分段最大长度 500
    remove_extra_spaces=False
)

# 创建文档对象
documents = [
    KnowledgeDocument(
        source=DataSourceType.TEXT,
        raw_data=content,
    )
]

# 导入到知识库
response = client.add_documents(
    documents=documents,
    table_name="coze_doc_knowledge",
    chunk_config=chunk_config
)

if response.code == 0:
    print(f"✅ 导入成功！文档 ID: {response.doc_ids}")
else:
    print(f"❌ 导入失败: {response.msg}")

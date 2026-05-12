import os

from llama_index.core import VectorStoreIndex, Document, StorageContext, load_index_from_storage, PromptTemplate, \
    get_response_synthesizer
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.query_engine import RetrieverQueryEngine
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from app.common import split_nodes, get_prompt


class StorageService:

    def __init__(self, settings):
        self._settings = settings

    async def create_embedding(self, file_name: str):

        file_path = os.path.join(self._settings.data_path, file_name)

        if not os.path.exists(file_path):
            print(f"File not found: {file_path}")
            content = ""
        else:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

        document_objects = split_nodes(content)#chia document thanh cac đoạn văn bản
        documents = [Document(text=d) for d in document_objects]#conver dữ liệu thành document
        node_parser = SentenceSplitter(chunk_size=1024, chunk_overlap=200)#Chia từng document thành các node dài tối đa 2048 ký tự.
        nodes = node_parser.get_nodes_from_documents(documents)

        embed_model = HuggingFaceEmbedding(model_name=self._settings.embedding_model)# dùng huggingface model để tạo vector
        
        index = VectorStoreIndex(nodes, embed_model=embed_model)# đặt index cho vector đã embedding
        index.set_index_id('products') # đặt id sản phẩm cho index 
        index.storage_context.persist(persist_dir=f"{self._settings.data_path}/embedding")# tạo các file json embedding
        

    async def search_embedding_with_llm(self, llm, query_str: str, top_k: int = 5, is_streaming=True):
        #top_k là ưu tiên kết quả trả về gần embedding nhất
        #  
        try:
            embed_model = HuggingFaceEmbedding(model_name=self._settings.embedding_model)# dùng model embedding để vector hóa câu hỏi
            storage_context = StorageContext.from_defaults(persist_dir=f"{self._settings.data_path}/embedding")
            index = load_index_from_storage(storage_context, embed_model=embed_model)#lưu idex đã truy vấn sau đó load ra để sử dụng

            
            prompt_tmpl_str = get_prompt(query_str)# lấy prompt đã chuẩn bị sẵn 
            qa_prompt_tmpl = PromptTemplate(template=prompt_tmpl_str)# dùng để định hướng câu trl 

            # Configure the retriever để search dữ liệu đã 
            retriever = index.as_retriever(
                similarity_top_k=top_k * 2,# lấy nhiều hơn gấp đôi để dảm bảo chất kượng 
                mode="hybrid",#simetic search ngữ nghĩa + keyword search từ khóa 
                alpha=0.3 #sematic 30% + keyword 70%
            )

            # Create response synthesizer kết hợp context + prompt + LLM để tạo câu trả lời.
            synthesizer = get_response_synthesizer(
                llm=llm,
                text_qa_template=qa_prompt_tmpl,
                streaming=is_streaming
            )

            # Create the query engine Query Engine =lấy câu  từ retriever đưa vào LLM để trả lời
            query_engine = RetrieverQueryEngine(
                retriever=retriever,
                response_synthesizer=synthesizer
            )

            query_engine.streaming = is_streaming
            return await query_engine.aquery(query_str)
        except Exception as e:
            print(f"[ERROR] Search with LLM failed: {str(e)}")
            return None

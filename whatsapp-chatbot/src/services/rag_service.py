"""
RAG (Retrieval-Augmented Generation) Service
Handles document processing, embedding, and retrieval
"""

import os
import logging
from typing import List, Dict, Optional
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings, HuggingFaceEmbeddings
from langchain.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate

logger = logging.getLogger(__name__)


class RAGService:
    def __init__(self):
        self.vector_store = None
        self.retriever = None
        self.qa_chain = None
        
        # Initialize embeddings based on provider
        embeddings_provider = os.getenv('LLM_PROVIDER', 'openai')
        if embeddings_provider == 'openai':
            self.embeddings = OpenAIEmbeddings(
                openai_api_key=os.getenv('OPENAI_API_KEY')
            )
        else:
            self.embeddings = HuggingFaceEmbeddings()
        
        # Load or create vector store
        self._init_vector_store()
        self._init_qa_chain()

    def _init_vector_store(self):
        """Initialize or load existing vector store"""
        vector_store_path = "data/vector_store"
        
        try:
            if os.path.exists(vector_store_path):
                self.vector_store = FAISS.load_local(vector_store_path, self.embeddings)
                logger.info("Loaded existing vector store")
            else:
                logger.info("Creating new vector store")
                # Create empty vector store
                self.vector_store = None
        except Exception as e:
            logger.error(f"Error loading vector store: {str(e)}")
            self.vector_store = None

    def _init_qa_chain(self):
        """Initialize the QA chain for answering questions"""
        if not self.vector_store:
            return
        
        try:
            self.retriever = self.vector_store.as_retriever(
                search_type="similarity",
                search_kwargs={"k": 3}
            )
            
            # Create custom prompt template
            template = """You are a helpful AI assistant. Use the following context to answer the question.
If the answer is not in the context, say you don't know.

Context:
{context}

Question: {question}

Answer:"""
            
            prompt = PromptTemplate(
                template=template,
                input_variables=["context", "question"]
            )
            
            llm = OpenAI(
                openai_api_key=os.getenv('OPENAI_API_KEY'),
                model_name=os.getenv('OPENAI_MODEL', 'gpt-3.5-turbo')
            )
            
            self.qa_chain = RetrievalQA.from_chain_type(
                llm=llm,
                chain_type="stuff",
                retriever=self.retriever,
                return_source_documents=True,
                chain_type_kwargs={"prompt": prompt}
            )
            
            logger.info("QA chain initialized")
        except Exception as e:
            logger.error(f"Error initializing QA chain: {str(e)}")
            self.qa_chain = None

    def add_pdf_document(self, file_path: str) -> bool:
        """
        Add PDF document to the vector store
        
        Args:
            file_path: Path to PDF file
        
        Returns:
            True if successful, False otherwise
        """
        try:
            logger.info(f"Processing PDF: {file_path}")
            
            # Load PDF
            loader = PyPDFLoader(file_path)
            documents = loader.load()
            
            # Split text into chunks
            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=100
            )
            chunks = text_splitter.split_documents(documents)
            
            logger.info(f"PDF split into {len(chunks)} chunks")
            
            # Add to vector store
            if self.vector_store is None:
                self.vector_store = FAISS.from_documents(chunks, self.embeddings)
            else:
                self.vector_store.add_documents(chunks)
            
            # Save vector store
            os.makedirs("data/vector_store", exist_ok=True)
            self.vector_store.save_local("data/vector_store")
            
            # Reinitialize QA chain
            self._init_qa_chain()
            
            logger.info("PDF document added successfully")
            return True
        except Exception as e:
            logger.error(f"Error adding PDF document: {str(e)}")
            return False

    def query(self, question: str) -> Dict[str, any]:
        """
        Query the RAG system
        
        Args:
            question: User question
        
        Returns:
            Dictionary with answer and source documents
        """
        if not self.qa_chain:
            return {
                "answer": "No documents loaded yet. Please upload documents first.",
                "sources": []
            }
        
        try:
            result = self.qa_chain({"query": question})
            
            sources = []
            if "source_documents" in result:
                for doc in result["source_documents"]:
                    sources.append({
                        "content": doc.page_content,
                        "metadata": doc.metadata
                    })
            
            return {
                "answer": result.get("result", ""),
                "sources": sources
            }
        except Exception as e:
            logger.error(f"Error querying RAG system: {str(e)}")
            return {
                "answer": "Sorry, I encountered an error processing your question.",
                "sources": []
            }

    def get_documents_info(self) -> Dict:
        """Get information about loaded documents"""
        if not self.vector_store:
            return {"count": 0, "indexed": False}
        
        try:
            # Try to get document count from vector store
            # This is approximate based on stored vectors
            return {
                "count": self.vector_store.index.ntotal if hasattr(self.vector_store, 'index') else "unknown",
                "indexed": True
            }
        except Exception as e:
            logger.error(f"Error getting documents info: {str(e)}")
            return {"count": 0, "indexed": False}

"""
Local RAG Service - No API keys needed
Uses Hugging Face embeddings (downloaded locally) + FAISS
"""

import os
import logging
from typing import Dict, List
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS

logger = logging.getLogger(__name__)


class LocalRAGService:
    def __init__(self):
        self.vector_store = None
        self.embeddings = None
        self._init_embeddings()
        self._init_vector_store()

    def _init_embeddings(self):
        """Initialize local Hugging Face embeddings"""
        try:
            logger.info("Loading local embeddings model...")
            self.embeddings = HuggingFaceEmbeddings(
                model_name=os.getenv('EMBEDDINGS_MODEL', 'sentence-transformers/all-MiniLM-L6-v2'),
                model_kwargs={'device': 'cpu'}
            )
            logger.info("✓ Embeddings loaded successfully")
        except Exception as e:
            logger.error(f"Error loading embeddings: {str(e)}")
            self.embeddings = None

    def _init_vector_store(self):
        """Initialize or load existing vector store"""
        vector_store_path = os.getenv('VECTOR_STORE_PATH', 'data/vector_store')
        
        try:
            if os.path.exists(vector_store_path) and self.embeddings:
                self.vector_store = FAISS.load_local(vector_store_path, self.embeddings)
                logger.info(f"✓ Loaded vector store from {vector_store_path}")
            else:
                logger.info("No vector store found. Will create on first document upload.")
                self.vector_store = None
        except Exception as e:
            logger.error(f"Error loading vector store: {str(e)}")
            self.vector_store = None

    def add_pdf_document(self, file_path: str) -> bool:
        """
        Add PDF to local vector store
        
        Args:
            file_path: Path to PDF file
        
        Returns:
            True if successful
        """
        if not self.embeddings:
            logger.error("Embeddings not initialized")
            return False

        try:
            logger.info(f"Processing PDF: {file_path}")
            
            # Load PDF
            loader = PyPDFLoader(file_path)
            documents = loader.load()
            logger.info(f"Loaded {len(documents)} pages")
            
            # Split into chunks
            splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=100
            )
            chunks = splitter.split_documents(documents)
            logger.info(f"Split into {len(chunks)} chunks")
            
            # Add to vector store
            if self.vector_store is None:
                logger.info("Creating new vector store...")
                self.vector_store = FAISS.from_documents(chunks, self.embeddings)
            else:
                logger.info("Adding to existing vector store...")
                self.vector_store.add_documents(chunks)
            
            # Save locally
            os.makedirs(os.getenv('VECTOR_STORE_PATH', 'data/vector_store'), exist_ok=True)
            self.vector_store.save_local(os.getenv('VECTOR_STORE_PATH', 'data/vector_store'))
            
            logger.info(f"✓ PDF added successfully")
            return True
        except Exception as e:
            logger.error(f"Error processing PDF: {str(e)}")
            return False

    def query(self, question: str) -> Dict:
        """
        Query the RAG system
        
        Args:
            question: User's question
        
        Returns:
            Dictionary with answer and sources
        """
        if not self.vector_store:
            return {
                "answer": "",
                "sources": []
            }
        
        try:
            # Search similar documents
            docs = self.vector_store.similarity_search(question, k=3)
            
            context = ""
            sources = []
            for doc in docs:
                context += doc.page_content + "\n\n"
                sources.append({
                    "content": doc.page_content[:200],
                    "metadata": doc.metadata
                })
            
            return {
                "answer": context,
                "sources": sources
            }
        except Exception as e:
            logger.error(f"Error querying: {str(e)}")
            return {
                "answer": "",
                "sources": []
            }

    def get_documents_info(self) -> Dict:
        """Get info about loaded documents"""
        if not self.vector_store:
            return {"count": 0, "indexed": False}
        
        try:
            count = self.vector_store.index.ntotal if hasattr(self.vector_store, 'index') else 0
            return {"count": count, "indexed": True}
        except:
            return {"count": 0, "indexed": False}

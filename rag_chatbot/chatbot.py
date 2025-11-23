"""
RAG-based Chatbot for GATE CSE Doubt Solving

This module implements a Retrieval-Augmented Generation chatbot trained
exclusively on standard GATE CSE textbooks.
"""

import os
from pathlib import Path
from typing import List, Dict, Optional, Tuple
import json


# LangChain imports
# NOTE: This code is compatible with langchain==0.0.350. If you upgrade langchain, update import paths accordingly.
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain.document_loaders import PyPDFLoader, DirectoryLoader

# For local embeddings (optional)
# from langchain.embeddings import HuggingFaceEmbeddings


class GATEChatbot:
    """RAG-based chatbot for GATE CSE preparation"""
    
    def __init__(
        self,
        textbooks_dir: str = "../data/textbooks",
        chroma_db_dir: str = "./chroma_db",
        openai_api_key: Optional[str] = None,
        model_name: str = "gpt-4-turbo-preview",
        embedding_model: str = "text-embedding-3-small"
    ):
        """
        Initialize the GATE chatbot
        
        Args:
            textbooks_dir: Directory containing GATE textbook PDFs
            chroma_db_dir: Directory for vector database persistence
            openai_api_key: OpenAI API key (or set OPENAI_API_KEY env var)
            model_name: LLM model to use
            embedding_model: Embedding model to use
        """
        self.textbooks_dir = Path(textbooks_dir)
        self.chroma_db_dir = Path(chroma_db_dir)
        
        # Set API key
        if openai_api_key:
            os.environ["OPENAI_API_KEY"] = openai_api_key
        
        self.model_name = model_name
        self.embedding_model = embedding_model
        
        # Initialize components
        self.embeddings = None
        self.vectorstore = None
        self.qa_chain = None
        
        # Ensure directories exist
        self.textbooks_dir.mkdir(parents=True, exist_ok=True)
        self.chroma_db_dir.mkdir(parents=True, exist_ok=True)
    
    def load_and_process_documents(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200
    ) -> List:
        """
        Load PDFs and split into chunks
        
        Args:
            chunk_size: Size of each text chunk
            chunk_overlap: Overlap between chunks
            
        Returns:
            List of document chunks
        """
        print(f"Loading documents from {self.textbooks_dir}...")
        
        # Load PDFs
        loader = DirectoryLoader(
            str(self.textbooks_dir),
            glob="**/*.pdf",
            loader_cls=PyPDFLoader,
            show_progress=True
        )
        
        documents = loader.load()
        print(f"Loaded {len(documents)} pages from textbooks")
        
        # Split documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        
        chunks = text_splitter.split_documents(documents)
        print(f"Split into {len(chunks)} chunks")
        
        return chunks
    
    def create_vector_store(self, documents: List, force_recreate: bool = False):
        """
        Create or load vector store
        
        Args:
            documents: List of document chunks
            force_recreate: Force recreation of vector store
        """
        print("Initializing embeddings...")
        self.embeddings = OpenAIEmbeddings(model=self.embedding_model)
        
        # Alternative: Use local embeddings (no API key needed)
        # self.embeddings = HuggingFaceEmbeddings(
        #     model_name="sentence-transformers/all-MiniLM-L6-v2"
        # )
        
        # Check if vector store already exists
        if self.chroma_db_dir.exists() and not force_recreate:
            print("Loading existing vector store...")
            self.vectorstore = Chroma(
                persist_directory=str(self.chroma_db_dir),
                embedding_function=self.embeddings
            )
        else:
            print("Creating new vector store...")
            self.vectorstore = Chroma.from_documents(
                documents=documents,
                embedding=self.embeddings,
                persist_directory=str(self.chroma_db_dir)
            )
            self.vectorstore.persist()
            print("Vector store created and persisted")
    
    def setup_qa_chain(
        self,
        temperature: float = 0.1,
        top_k: int = 5,
        similarity_threshold: float = 0.7
    ):
        """
        Setup the QA chain with custom prompt
        
        Args:
            temperature: LLM temperature (0-1, lower = more deterministic)
            top_k: Number of documents to retrieve
            similarity_threshold: Minimum similarity score
        """
        # Define custom prompt
        prompt_template = """You are an expert GATE CSE tutor with deep knowledge of computer science fundamentals. 
Your role is to help students prepare for the GATE Computer Science and Engineering exam by providing accurate, 
clear, and detailed explanations based EXCLUSIVELY on the provided context from standard textbooks.

IMPORTANT GUIDELINES:
1. Answer ONLY based on the provided context from textbooks
2. If the answer is not in the context, clearly state: "I don't have enough information in the available textbooks to answer this question accurately."
3. Provide step-by-step explanations for complex concepts
4. Use examples where appropriate
5. Cite the source (textbook name or chapter) when possible
6. If multiple approaches exist, explain them
7. For numerical problems, show the complete solution process
8. Relate concepts to GATE exam patterns when relevant

Context from textbooks:
{context}

Question: {question}

Detailed Answer:"""

        PROMPT = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question"]
        )
        
        # Initialize LLM
        llm = ChatOpenAI(
            model_name=self.model_name,
            temperature=temperature
        )
        
        # Create retriever with similarity search
        retriever = self.vectorstore.as_retriever(
            search_type="similarity",
            search_kwargs={
                "k": top_k,
                "score_threshold": similarity_threshold
            }
        )
        
        # Create QA chain
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=retriever,
            return_source_documents=True,
            chain_type_kwargs={"prompt": PROMPT}
        )
        
        print("QA chain initialized successfully")
    
    def ask_question(
        self,
        question: str,
        return_sources: bool = True
    ) -> Dict:
        """
        Ask a question and get an answer
        
        Args:
            question: The question to ask
            return_sources: Whether to return source documents
            
        Returns:
            Dictionary with answer and optional sources
        """
        if not self.qa_chain:
            raise ValueError("QA chain not initialized. Call setup_qa_chain() first.")
        
        # Get answer
        result = self.qa_chain({"query": question})
        
        response = {
            "question": question,
            "answer": result["result"],
            "confidence": self._calculate_confidence(result.get("source_documents", []))
        }
        
        if return_sources:
            response["sources"] = self._format_sources(result.get("source_documents", []))
        
        return response
    
    def _calculate_confidence(self, source_docs: List) -> float:
        """Calculate confidence score based on retrieved documents"""
        if not source_docs:
            return 0.0
        
        # Simple heuristic: more relevant docs = higher confidence
        # You can make this more sophisticated
        return min(len(source_docs) / 5.0, 1.0)
    
    def _format_sources(self, source_docs: List) -> List[Dict]:
        """Format source documents for display"""
        sources = []
        for i, doc in enumerate(source_docs, 1):
            source = {
                "source_number": i,
                "content": doc.page_content[:200] + "...",  # First 200 chars
                "metadata": doc.metadata
            }
            sources.append(source)
        return sources
    
    def save_conversation(
        self,
        question: str,
        answer: str,
        session_id: str,
        filepath: str = "./conversations.json"
    ):
        """Save conversation history"""
        conversation = {
            "session_id": session_id,
            "question": question,
            "answer": answer,
            "timestamp": str(Path(__file__).stat().st_mtime)
        }
        
        # Load existing conversations
        conversations_file = Path(filepath)
        if conversations_file.exists():
            with open(conversations_file, 'r') as f:
                conversations = json.load(f)
        else:
            conversations = []
        
        conversations.append(conversation)
        
        # Save updated conversations
        with open(conversations_file, 'w') as f:
            json.dump(conversations, f, indent=2)


def initialize_chatbot(force_recreate: bool = False) -> GATEChatbot:
    """
    Initialize the chatbot with all necessary setup
    
    Args:
        force_recreate: Force recreation of vector store
        
    Returns:
        Initialized GATEChatbot instance
    """
    print("=== Initializing GATE CSE Chatbot ===\n")
    
    # Create chatbot instance
    chatbot = GATEChatbot()
    
    # Load and process documents
    documents = chatbot.load_and_process_documents(
        chunk_size=1000,
        chunk_overlap=200
    )
    
    # Create vector store
    chatbot.create_vector_store(documents, force_recreate=force_recreate)
    
    # Setup QA chain
    chatbot.setup_qa_chain(
        temperature=0.1,
        top_k=5,
        similarity_threshold=0.7
    )
    
    print("\n✓ Chatbot initialized successfully!\n")
    return chatbot


def interactive_chat():
    """Interactive chat session"""
    print("Initializing chatbot...")
    chatbot = initialize_chatbot()
    
    print("\n" + "="*60)
    print("GATE CSE AI Tutor - Ready to help!")
    print("Type 'quit' or 'exit' to end the session")
    print("="*60 + "\n")
    
    session_id = f"session_{Path(__file__).stat().st_mtime}"
    
    while True:
        question = input("\n📚 Your Question: ").strip()
        
        if question.lower() in ['quit', 'exit', 'q']:
            print("\nThank you for using GATE CSE AI Tutor. Good luck with your preparation! 🎯")
            break
        
        if not question:
            continue
        
        print("\n🤔 Thinking...")
        
        try:
            response = chatbot.ask_question(question, return_sources=True)
            
            print(f"\n💡 Answer:\n{response['answer']}")
            print(f"\n📊 Confidence: {response['confidence']:.2%}")
            
            if response.get('sources'):
                print(f"\n📖 Sources ({len(response['sources'])} references found):")
                for src in response['sources'][:3]:  # Show top 3 sources
                    print(f"  - {src['metadata'].get('source', 'Unknown source')}")
            
            # Save conversation
            chatbot.save_conversation(
                question,
                response['answer'],
                session_id
            )
            
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            print("Please try rephrasing your question.")


if __name__ == "__main__":
    # Check if OpenAI API key is set
    if not os.getenv("OPENAI_API_KEY"):
        print("Warning: OPENAI_API_KEY not set in environment variables")
        print("Please set it in your .env file or export it as an environment variable")
        print("\nFor testing without API key, you can use local embeddings")
        print("Uncomment the HuggingFaceEmbeddings section in create_vector_store()")
    else:
        interactive_chat()

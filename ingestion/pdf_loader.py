from llama_index.core import SimpleDirectoryReader
from llama_index.readers.file import PDFReader

def load_pdfs(folder_path):
    """
    Load all PDFs from a folder and extract raw text.
    """
    # Step 1 - load all PDFs from folder
    #documents = SimpleDirectoryReader(folder_path).load_data()
    documents = SimpleDirectoryReader(folder_path,file_extractor={".pdf": PDFReader()}).load_data()
    
    # Step 2 - print how many documents loaded
    print(f"loaded {len(documents)} docs")
    
    # Step 3 - return documents
    return documents

if __name__ == "__main__":
    import os
    base_dir = os.path.dirname(os.path.abspath(__file__))
    transcripts_path = os.path.join(base_dir, "..", "data", "transcripts")
    
    docs = load_pdfs(transcripts_path)
    print(f"First document preview:")
    print(docs[0].text[:500])
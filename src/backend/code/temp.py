from gitingest import ingest
from .logger import get_logger


logger = get_logger(__name__)

def gitingest_folder(path:str):
    """
    use git ingest to get summary , tree , content from the folder 
    """
    logger.info(f"Started extracting using git ingest for path {path}")

    summary,tree,content =ingest(path)

    return summary, tree, content





    

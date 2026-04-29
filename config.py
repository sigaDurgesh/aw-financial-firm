import os
from dotenv import load_dotenv
load_dotenv()

DATABASE_PATH  = os.getenv('DATABASE_PATH', 'portal.db')
SECRET_KEY     = os.getenv('SECRET_KEY', 'dev-secret')
PDF_OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'generated_pdfs')
os.makedirs(PDF_OUTPUT_DIR, exist_ok=True)

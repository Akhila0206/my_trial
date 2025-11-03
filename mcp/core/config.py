import os
from dotenv import load_dotenv

load_dotenv()

ADO_ORGANIZATION_URL = os.getenv("ADO_ORGANIZATION_URL")
ADO_PROJECT = os.getenv("ADO_PROJECT")
ADO_PAT = os.getenv("ADO_PAT")

if not all([ADO_ORGANIZATION_URL, ADO_PROJECT, ADO_PAT]):
    raise RuntimeError("Azure DevOps configuration is missing. Please check your .env file.")
